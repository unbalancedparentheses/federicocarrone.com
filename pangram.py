#!/usr/bin/env python3
"""Check content files for AI-sounding text with the Pangram detection API.

Usage:
    python3 pangram.py content/articles/<article>/index.md [more files...]
    python3 pangram.py --threshold 0.3 content/articles/<article>/index.md
    python3 pangram.py --dry-run content/articles/<article>/index.md

The API key is read from the PANGRAM_API_KEY environment variable, or from
a .pangram-api-key file next to this script (one line, the key).

Prints the overall verdict plus every text window Pangram scores at or above
the threshold (0.0 = human, 1.0 = AI). Exits non-zero if anything is flagged,
so it can be used in a fix-and-recheck loop.

API docs: https://docs.pangram.com/api-reference/ai-detection
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

API_URL = 'https://text.external-api.pangram.com/task'
BULK_URL = 'https://text.external-api.pangram.com/bulk'
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KEY_FILE = os.path.join(SCRIPT_DIR, '.pangram-api-key')


def read_api_key():
    key = os.environ.get('PANGRAM_API_KEY', '').strip()
    if key:
        return key
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE) as f:
            key = f.read().strip()
        if key:
            return key
    sys.exit('No API key. Set PANGRAM_API_KEY or put the key in .pangram-api-key')


def strip_markup(source):
    """Reduce a Zola markdown file to the prose Pangram should judge."""
    text = re.sub(r'\A\+\+\+.*?\+\+\+', '', source, flags=re.DOTALL)
    text = text.replace('<!-- more -->', '')
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'^#+\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'[*_]{1,2}([^*_]+)[*_]{1,2}', r'\1', text)
    return text.strip()


def api_request(url, key, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, headers={
        'Content-Type': 'application/json',
        'x-api-key': key,
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        sys.exit(f'Pangram API error {e.code}: {e.read().decode(errors="replace")}')


def predict(text, key, timeout=300, poll_interval=1.0):
    task = api_request(API_URL, key, {'text': text})
    task_id = task['task_id']
    deadline = time.time() + timeout
    while time.time() < deadline:
        result = api_request(f'{API_URL}/{task_id}', key)
        stage = result.get('stage')
        if stage == 'STAGE_SUCCESS':
            return result
        if stage == 'STAGE_FAILED':
            sys.exit(f'Pangram task failed: {json.dumps(result)[:500]}')
        time.sleep(poll_interval)
    sys.exit('Timed out waiting for Pangram result')


def predict_bulk(texts, key, timeout=600, poll_interval=2.0):
    """Detect many texts in one job (20% cheaper than per-task calls).

    texts is a list of (path, text) pairs; returns {path: result}.
    """
    job = api_request(BULK_URL, key,
                      {'items': [{'id': path, 'text': text} for path, text in texts]})
    bulk_id = job['bulk_id']
    deadline = time.time() + timeout
    while time.time() < deadline:
        status = api_request(f'{BULK_URL}/{bulk_id}', key)
        state = status.get('status') or status.get('stage')
        if state in ('succeeded', 'failed', 'partial'):
            break
        time.sleep(poll_interval)
    else:
        sys.exit('Timed out waiting for Pangram bulk results')

    results = {}
    offset = 0
    while True:
        page = api_request(f'{BULK_URL}/{bulk_id}/results?offset={offset}&limit=100', key)
        for item in page.get('items', []):
            if item.get('result'):
                results[item.get('id')] = item['result']
            else:
                print(f'== {item.get("id")}: failed'
                      f' ({item.get("error", "unknown error")})', file=sys.stderr)
        for item in page.get('failed_items') or []:
            print(f'== {item.get("id")}: failed'
                  f' ({item.get("error", "unknown error")})', file=sys.stderr)
        offset += page.get('limit', 100)
        if offset >= page.get('total_items', 0):
            break
    return results


def report(path, result, threshold):
    print(f'\n== {path}')
    print(f'   verdict: {result.get("prediction_short", "?")}'
          f'  (ai {result.get("fraction_ai", 0):.0%},'
          f' ai-assisted {result.get("fraction_ai_assisted", 0):.0%},'
          f' human {result.get("fraction_human", 0):.0%})')
    flagged = 0
    for window in result.get('windows', []):
        score = window.get('ai_assistance_score', 0)
        if score < threshold:
            continue
        flagged += 1
        excerpt = ' '.join(window.get('text', '').split())
        if len(excerpt) > 160:
            excerpt = excerpt[:157] + '...'
        print(f'   [{score:.2f} {window.get("confidence", "?").lower()}] {excerpt}')
    if flagged == 0:
        print(f'   no windows at or above {threshold}')
    return flagged


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('files', nargs='+', help='markdown files to check')
    parser.add_argument('--threshold', type=float, default=0.5,
                        help='flag windows scoring at or above this (default 0.5)')
    parser.add_argument('--dry-run', action='store_true',
                        help='print the cleaned prose instead of calling the API')
    parser.add_argument('--json', action='store_true',
                        help='print raw results as JSON keyed by path')
    args = parser.parse_args()

    if not args.dry_run:
        key = read_api_key()

    texts = []
    for path in args.files:
        with open(path) as f:
            text = strip_markup(f.read())
        if not text:
            print(f'== {path}: no prose found', file=sys.stderr)
            continue
        if args.dry_run:
            print(f'== {path}\n{text}\n')
            continue
        texts.append((path, text))

    if len(texts) == 1:
        path, text = texts[0]
        results = {path: predict(text, key)}
    elif texts:
        results = predict_bulk(texts, key)
    else:
        results = {}

    if args.json:
        print(json.dumps(results, indent=2))
        sys.exit(0)

    flagged = 0
    for path, _ in texts:
        if path in results:
            flagged += report(path, results[path], args.threshold)

    sys.exit(1 if flagged else 0)


if __name__ == '__main__':
    main()
