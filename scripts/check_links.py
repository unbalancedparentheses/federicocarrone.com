#!/usr/bin/env python3
"""Check external links, ignoring hosts that block bots.

`make check` runs `zola check --skip-external-links`, because checking every
outbound link on every build is slow and fails on whatever is briefly down.
That means link rot accumulates silently: two citations in the series had been
dead for a while before anyone ran the full check by hand.

So this is the deliberate version. It runs the full `zola check` and filters
the result, because the failures come in two kinds that deserve different
treatment:

  - Real rot. A 404, or a host that no longer resolves. Fix the link.
  - Publishers that 403 anything without a browser's fingerprint. The link is
    fine for a reader and there is nothing to fix, so failing the build on it
    only teaches people to ignore the check.

IGNORED_HOSTS is the second kind. Keep it short, and only add a host after
opening the URL in a browser and confirming the link actually works.

    make check-links
"""

import re
import subprocess
import sys

# Verified by hand as working in a browser and 403/429-ing programmatic
# requests. Anything added here is a claim that a human checked it.
IGNORED_HOSTS = {
    'www.nejm.org',  # 403 to non-browser user agents
}

BROKEN = re.compile(r'^\s*\d+\.\s+Broken link in (?P<file>\S+) to (?P<url>\S+)\s*:\s*(?P<why>.*)$')


def host_of(url):
    m = re.match(r'https?://([^/]+)', url)
    return m.group(1) if m else ''


def main():
    proc = subprocess.run(
        ['zola', 'check'],
        capture_output=True,
        text=True,
    )
    output = proc.stdout + proc.stderr

    real, ignored = [], []
    for line in output.splitlines():
        m = BROKEN.match(line)
        if not m:
            continue
        (ignored if host_of(m['url']) in IGNORED_HOSTS else real).append(m)

    # zola reports the same URL once per occurrence; the interesting number is
    # how many distinct links need fixing, with every place to edit listed.
    by_url = {}
    for m in real:
        by_url.setdefault(m['url'], []).append((m['file'], m['why']))

    for url, hits in by_url.items():
        print(f'\nBROKEN  {url}')
        print(f'        {hits[0][1]}')
        for file, _ in hits:
            print(f'        in {file}')

    if ignored:
        print(f'\nIgnored {len(ignored)} known bot-blocked link(s): '
              + ', '.join(sorted({host_of(m["url"]) for m in ignored})))

    if by_url:
        print(f'\n{len(by_url)} link(s) need fixing.')
        return 1

    # A non-zero zola exit with nothing parsed means it failed for some reason
    # other than a broken link, and silently passing would defeat the point.
    if proc.returncode != 0 and not ignored:
        print(output.strip())
        print('\nzola check failed for a reason other than a broken link.')
        return proc.returncode

    print('\nNo broken external links.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
