#!/usr/bin/env python3
"""Write data/worklog.json: a year of GitHub activity for the /work/ page.

Uses only what GitHub already shows on the public profile. The calendar counts
every contribution, private repositories included, as bare numbers; the project
list names public repositories only. Needs a token in GITHUB_TOKEN (CI passes
the workflow's own token) or `gh auth token`; the token is never printed or
written anywhere.

GitHub's contribution data leaves out some public repositories even when their
commits are credited to the account, so the list is completed from each
owner's public repositories pushed to during the year, counting the user's
commits on their default branch.

data/worklog_projects.toml gives each repository an area and a short
description in English and Spanish; one missing from it goes under "Other"
with its GitHub description. `merge_into` folds one repository into another
(concrete2 began as a copy of concrete): the merged line counts each commit
once, by SHA, since the same commits live in both.
"""

import datetime as dt
import json
import os
import subprocess
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

USER = "unbalancedparentheses"
OUT = Path(__file__).resolve().parent.parent / "data" / "worklog.json"
PROJECTS = OUT.parent / "worklog_projects.toml"
# The "Lately" block: the busiest public projects over this many days.
LATELY_DAYS = 30
LATELY_COUNT = 5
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
      restrictedContributionsCount
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
      commitContributionsByRepository(maxRepositories: 100) {
        repository { nameWithOwner url description isPrivate isFork }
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


def rest(tok, url):
    """GET a REST endpoint; returns the JSON and the next page's URL, if any."""
    if not url.startswith("https://"):
        url = "https://api.github.com/" + url
    req = urllib.request.Request(url, headers={
        "Authorization": f"bearer {tok}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "federicocarrone.com-worklog",
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.load(r)
        nxt = None
        for part in (r.headers.get("Link") or "").split(","):
            if 'rel="next"' in part:
                nxt = part[part.index("<") + 1:part.index(">")]
    return body, nxt


def commit_dates(tok, name, since, until):
    """The user's commits on a repository's default branch: {sha: day}."""
    out = {}
    url = f"repos/{name}/commits?author={USER}&since={since}&until={until}&per_page=100"
    while url:
        commits, url = rest(tok, url)
        for c in commits:
            out[c["sha"]] = c["commit"]["author"]["date"][:10]
    return out


def missing_repos(tok, owners, known, start, end):
    """Public repositories GitHub's contribution data skipped, with the user's
    commits per day on their default branch."""
    since, until = f"{start.isoformat()}T00:00:00Z", f"{end.isoformat()}T23:59:59Z"
    found = {}
    for owner in sorted(owners):
        kind = "users" if owner == USER else "orgs"
        url = f"{kind}/{owner}/repos?type={'owner' if owner == USER else 'public'}&sort=pushed&per_page=100"
        while url:
            try:
                repos, url = rest(tok, url)
            except urllib.error.HTTPError as exc:
                if exc.code != 404 or owner == USER:
                    raise
                print(f"Skipping unavailable organization {owner} (404)", file=sys.stderr)
                break
            for r in repos:
                if (r.get("pushed_at") or "") < since:
                    url = None  # sorted by push date: the rest are older
                    break
                name = r["full_name"]
                if r["private"] or r["fork"] or name in known or name == f"{USER}/{USER}":
                    continue
                counts = {}
                try:
                    for d in commit_dates(tok, name, since, until).values():
                        counts[d] = counts.get(d, 0) + 1
                except urllib.error.HTTPError:
                    continue  # empty repository
                if counts:
                    found[name] = {"url": r["html_url"], "description": r.get("description") or "", "days": counts}
    return found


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
    per_day = repo_days(tok, start, today, [e["repository"]["nameWithOwner"] for e in public])
    projects = [
        (e["repository"]["nameWithOwner"], e["repository"]["url"], e["contributions"]["totalCount"],
         e["repository"]["description"] or "")
        for e in public
    ]
    owners = {USER} | {p[0].split("/", 1)[0] for p in projects}
    for name, extra in missing_repos(tok, owners, {p[0] for p in projects}, start, today).items():
        per_day[name] = extra["days"]
        projects.append((name, extra["url"], sum(extra["days"].values()), extra["description"]))
    projects.sort(key=lambda p: -p[2])

    meta = tomllib.loads(PROJECTS.read_text())
    known = meta.get("projects", {})
    # Fold merged repositories into their target, counting each commit once.
    merges = {}
    for name, info in known.items():
        if info.get("merge_into"):
            merges.setdefault(info["merge_into"], []).append(name)
    since, until = f"{start.isoformat()}T00:00:00Z", f"{today.isoformat()}T23:59:59Z"
    for target, sources in merges.items():
        names = [target] + sources
        present = [p for p in projects if p[0] in names]
        if not present:
            continue
        shas = {}
        for n in names:
            try:
                shas.update(commit_dates(tok, n, since, until))
            except urllib.error.HTTPError:
                pass
        counts = {}
        for d in shas.values():
            counts[d] = counts.get(d, 0) + 1
        url = next((p[1] for p in present if p[0] == target), f"https://github.com/{target}")
        desc = next((p[3] for p in present if p[0] == target), present[0][3])
        projects = [p for p in projects if p[0] not in names]
        projects.append((target, url, len(shas), desc))
        per_day[target] = counts
        for n in sources:
            per_day.pop(n, None)
    projects.sort(key=lambda p: -p[2])

    recent_from = (today - dt.timedelta(days=LATELY_DAYS - 1)).isoformat()

    first_monday = start - dt.timedelta(days=start.weekday())
    weeks = (today - first_monday).days // 7 + 1
    repos = []
    for name, url, commits, description in projects:
        info = known.get(name, {})
        if info.get("hide"):
            continue
        counts = per_day[name]
        weekly = [0] * weeks
        for d, c in counts.items():
            i = (dt.date.fromisoformat(d) - first_monday).days // 7
            if 0 <= i < weeks:
                weekly[i] += c
        repos.append({
            "name": name.split("/", 1)[1],
            "owner": name.split("/", 1)[0],
            "url": url,
            "area": info.get("area", "other"),
            "en": info.get("en", description),
            "es": info.get("es", description),
            "commits": commits,
            "recent": sum(c for d, c in counts.items() if d >= recent_from),
            "days": sum(1 for c in counts.values() if c),
            "last": max(counts) if counts else None,
            "weeks": [level(c, WEEK_STEPS) for c in weekly],
        })

    # Private work as one unnamed line: GitHub's count of private
    # contributions, and per day whatever the calendar has beyond the public
    # projects' commits.
    public_by_day = {}
    for counts in per_day.values():
        for d, c in counts.items():
            public_by_day[d] = public_by_day.get(d, 0) + c
    private_days = {d: c - public_by_day.get(d, 0) for d, c in days if c > public_by_day.get(d, 0)}
    private_weeks = [0] * weeks
    for d, c in private_days.items():
        i = (dt.date.fromisoformat(d) - first_monday).days // 7
        if 0 <= i < weeks:
            private_weeks[i] += c
    private = {
        "commits": cal["restrictedContributionsCount"],
        "days": len(private_days),
        "last": max(private_days) if private_days else None,
        "weeks": [level(c, WEEK_STEPS) for c in private_weeks],
    }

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

    groups = []
    for area in meta["areas"]:
        members = [r for r in repos if r["area"] == area["id"]]
        if members:
            groups.append({"en": area["en"], "es": area["es"], "repos": members})
    lately = sorted((r for r in repos if r["recent"]), key=lambda r: -r["recent"])[:LATELY_COUNT]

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
        "projects": len(repos),
        "lately_days": LATELY_DAYS,
        "lately": lately,
        "groups": groups,
        "private": private,
    }
    OUT.write_text(json.dumps(data, indent=1) + "\n")
    print(f"wrote {OUT.relative_to(OUT.parent.parent)}: {data['total']} contributions, "
          f"{data['active_days']} active days, {len(repos)} public projects")


if __name__ == "__main__":
    sys.exit(main())
