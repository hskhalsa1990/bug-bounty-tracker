#!/usr/bin/env python3
"""Checks every web link in programs.json and writes linkstatus.json. Then run build.py."""
import json, pathlib, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
root = pathlib.Path(__file__).resolve().parent
def check(url):
    try:
        urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0 link-check'}), timeout=15).close()
        return url, 'ok'
    except urllib.error.HTTPError as e:
        return url, 'broken' if e.code in (404, 410) else 'unknown'
    except Exception:
        return url, 'unknown'
if __name__ == '__main__':
    urls = sorted({d['url'] for d in json.loads((root/'programs.json').read_text(encoding='utf-8')) if d['url'].startswith('http')})
    with ThreadPoolExecutor(8) as pool: result = dict(pool.map(check, urls))
    (root/'linkstatus.json').write_text(json.dumps(result, indent=1), encoding='utf-8')
    for s in ('ok','broken','unknown'): print(s, list(result.values()).count(s))
