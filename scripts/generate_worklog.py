#!/usr/bin/env python3
"""Write data/worklog.json: a year of GitHub activity for the /work/ page.

Uses only what GitHub already shows on the public profile. The calendar counts
every contribution, private repositories included, as bare numbers; the project
list names public repositories only. Needs a token in GITHUB_TOKEN (CI passes
the workflow's own token) or `gh auth token`; the token is never printed or
written anywhere.
"""

import datetime as dt
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

USER = "unbalancedparentheses"
OUT = Path(__file__).resolve().parent.parent / "data" / "worklog.json"
TOP = 20
# Shade steps, as in `worklog`: past the last step a day or week gets no darker,
# since agents commit in bursts.
DAY_STEPS = (1, 3, 6, 10)
WEEK_STEPS = (1, 5, 20, 50)


def level(count, steps):
    return sum(1 for s in steps if count >= s)

CALENDAR = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
      commitContributionsByRepository(maxRepositories: 100) {
        repository { nameWithOwner url isPrivate isFork }
        contributions { totalCount }
      }
    }
  }
}"""

REPO_DAYS = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      commitContributionsByRepository(maxRepositories: 100) {
        repository { nameWithOwner }
        contributions(first: 100) { nodes { occurredAt commitCount } }
      }
    }
  }
}"""


def token():
    t = os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()


def graphql(tok, query, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {tok}", "User-Agent": "federicocarrone.com-worklog"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(f"GitHub API error: {body['errors'][0].get('message')}")
    return body["data"]["user"]["contributionsCollection"]


def repo_days(tok, start, end, names):
    """Per public repository, its commit count on each day of the window.

    Each repository lists one entry per day it had commits, at most 100 per
    query, so the year is read in windows of 90 days or less and no paging is
    needed.
    """
    days = {n: {} for n in names}
    lo = start
    while lo <= end:
        hi = min(lo + dt.timedelta(days=89), end)
        data = graphql(tok, REPO_DAYS, {
            "login": USER,
            "from": f"{lo.isoformat()}T00:00:00Z",
            "to": f"{hi.isoformat()}T23:59:59Z",
        })
        for entry in data["commitContributionsByRepository"]:
            n = entry["repository"]["nameWithOwner"]
            if n in days:
                for node in entry["contributions"]["nodes"]:
                    d = node["occurredAt"][:10]
                    days[n][d] = days[n].get(d, 0) + node["commitCount"]
        lo = hi + dt.timedelta(days=1)
    return days


def main():
    today = dt.date.today()
    start = today - dt.timedelta(days=364)
    variables = {
        "login": USER,
        "from": f"{start.isoformat()}T00:00:00Z",
        "to": f"{today.isoformat()}T23:59:59Z",
    }
    tok = token()
    cal = graphql(tok, CALENDAR, variables)

    days = [
        [d["date"], d["contributionCount"]]
        for w in cal["contributionCalendar"]["weeks"]
        for d in w["contributionDays"]
    ]
    public = [
        e for e in cal["commitContributionsByRepository"]
        if not e["repository"]["isPrivate"] and not e["repository"]["isFork"]
        # The profile README repository is not a project.
        and e["repository"]["nameWithOwner"] != f"{USER}/{USER}"
    ]
    public.sort(key=lambda e: -e["contributions"]["totalCount"])
    public = public[:TOP]
    per_day = repo_days(tok, start, today, [e["repository"]["nameWithOwner"] for e in public])

    first_monday = start - dt.timedelta(days=start.weekday())
    weeks = (today - first_monday).days // 7 + 1
    repos = []
    for e in public:
        name = e["repository"]["nameWithOwner"]
        counts = per_day[name]
        weekly = [0] * weeks
        for d, c in counts.items():
            i = (dt.date.fromisoformat(d) - first_monday).days // 7
            if 0 <= i < weeks:
                weekly[i] += c
        repos.append({
            "name": name.split("/", 1)[1],
            "owner": name.split("/", 1)[0],
            "url": e["repository"]["url"],
            "commits": e["contributions"]["totalCount"],
            "days": sum(1 for c in counts.values() if c),
            "last": max(counts) if counts else None,
            "weeks": [level(c, WEEK_STEPS) for c in weekly],
        })

    # Monday-first grid like `worklog year`: blank cells before the first day,
    # then one cell per day, filled column by column.
    offset = dt.date.fromisoformat(days[0][0]).weekday()
    months, seen = [], set()
    for i, (d, _) in enumerate(days):
        day = dt.date.fromisoformat(d)
        col = (offset + i) // 7
        if day.day <= 7 and (day.year, day.month) not in seen and col > 0:
            seen.add((day.year, day.month))
            months.append({"col": col + 1, "month": day.month - 1})

    data = {
        "user": USER,
        "from": start.isoformat(),
        "to": today.isoformat(),
        "total": cal["contributionCalendar"]["totalContributions"],
        "active_days": sum(1 for _, c in days if c),
        "offset": offset,
        "weeks": (offset + len(days) + 6) // 7,
        "months": months,
        "days": [[d, c, level(c, DAY_STEPS)] for d, c in days],
        "repos": repos,
    }
    OUT.write_text(json.dumps(data, indent=1) + "\n")
    print(f"wrote {OUT.relative_to(OUT.parent.parent)}: {data['total']} contributions, "
          f"{data['active_days']} active days, {len(repos)} public projects")


if __name__ == "__main__":
    sys.exit(main())
