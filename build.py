#!/usr/bin/env python3
"""README.md is the source of truth. Writes programs.json and index.html; --check validates only."""
import json, re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent
items, section, errors, seen = [], None, [], set()
for n, line in enumerate((root/'README.md').read_text(encoding='utf-8').splitlines(), 1):
    if line.startswith('#'):
        section = line.lstrip('#').strip(); continue
    m = re.match(r'- \[(.+?)\]\((\S+?)\)', line)
    if not m or section in ('Table of Contents', None): continue
    name, url = m.groups()
    key = (section, name.lower(), url.lower().rstrip('/'))
    if key in seen: errors.append(f'line {n}: duplicate {name}')
    seen.add(key)
    if not url.startswith(('https://','http://','mailto:')): errors.append(f'line {n}: bad URL {url}')
    kind = 'email' if url.startswith('mailto:') else next((p for p in ('hackerone','bugcrowd','intigriti','cobalt','yeswehack') if p+'.' in url), 'own site')
    items.append(dict(name=name, url=url, section=section, type=kind))
st = root/'linkstatus.json'
if st.exists():
    status = json.loads(st.read_text(encoding='utf-8'))
    for d in items: d['link'] = status.get(d['url'], '')
if errors: print('\n'.join(errors))
if '--check' in sys.argv: sys.exit(1 if errors else 0)
(root/'programs.json').write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding='utf-8')
tpl = (root/'template.html').read_text(encoding='utf-8')
(root/'index.html').write_text(tpl.replace('__DATA__', json.dumps(items).replace('<','\\u003c')), encoding='utf-8')
print(len(items), 'entries written')
