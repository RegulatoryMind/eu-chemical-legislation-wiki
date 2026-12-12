"""Build the wiki as ONE self-contained, offline HTML file (sidebar, search, backlinks).

Usage (from the repository root):
    python tools/build_html.py
    python tools/build_html.py --out build/wiki.html --previous build/wiki.html
    python tools/build_html.py --raw-base https://github.com/<user>/<repo>/blob/main/legal-texts/

Options
    --wiki      folder with the wiki pages            (default: wiki)
    --raw       folder with the Markdown legal texts  (default: legal-texts)
    --out       output HTML file                      (default: build/EU Chemical Legislations Wiki.html)
    --previous  an earlier build; keeps its page order so #pN page addresses stay stable
    --raw-base  URL prefix for links to the legal texts (default: a relative path from the
                output file to --raw, so links work when the HTML is opened from the repository)
"""
import argparse, json, os, pathlib, re, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--wiki', default=ROOT / 'wiki')
ap.add_argument('--raw', default=ROOT / 'legal-texts')
ap.add_argument('--out', default=ROOT / 'build' / 'EU Chemical Legislations Wiki.html')
ap.add_argument('--previous', default=None)
ap.add_argument('--raw-base', default=None)
a = ap.parse_args()
WIKI, RAWDIR, OUT = pathlib.Path(a.wiki), pathlib.Path(a.raw), pathlib.Path(a.out)
OUT.parent.mkdir(parents=True, exist_ok=True)
if a.raw_base:
    RAWBASE = a.raw_base.rstrip('/') + '/'
else:
    RAWBASE = urllib.parse.quote(os.path.relpath(RAWDIR.resolve(), OUT.parent.resolve()).replace(os.sep, '/')) + '/'

RAWMAP = {}
for p in sorted(RAWDIR.rglob('*.md')):
    if p.name.lower() == 'readme.md': continue
    rel = p.relative_to(RAWDIR)
    RAWMAP[p.stem.lower()] = RAWBASE + '/'.join(urllib.parse.quote(x) for x in rel.parts)

def parse(path):
    s = path.read_text(encoding='utf-8')
    fm = {}
    if s.startswith('---'):
        e = s.find('\n---', 3)
        if e > 0:
            for line in s[3:e].strip().splitlines():
                if ':' in line and not line.startswith(' '):
                    k, v = line.split(':', 1); fm[k.strip()] = v.strip().strip('"')
            s = s[e + 4:].lstrip('\n')
    return fm, s

# Sidebar order of the core analysis group (see workflows/01-workflows-and-rules.md, section 4)
CORE_NAV = ['Core horizontal legislation - start here', 'Core horizontal legislation - overview of decision-making bodies and timeline',
            'EU Ecolabel - start here', 'EU Ecolabel - overview of decision-making bodies and timeline',
            'Core horizontal legislation - how the core laws fit together', 'Core horizontal legislation - deadlines and action checklist']
ECO_ORDER = ['EU Ecolabel - integration with industry and core horizontal legislation', 'EU Ecolabel - common criteria architecture and hazard restrictions',
             'EU Ecolabel - product groups and criteria validity', 'EU Ecolabel - comparison across industries']

pages = []
for p in sorted(WIKI.rglob('*.md')):
    rel = p.relative_to(WIKI)
    if any(x.startswith('.') for x in rel.parts): continue
    f = '' if len(rel.parts) == 1 else '/'.join(rel.parts[:-1])
    fm, b = parse(p)
    n = p.stem
    pin = None
    if n.endswith(' - start here') or n == 'Acronyms and glossary': pin = 1
    elif ' - overview of decision-making bodies' in n or n == 'Industries - alignment matrix with core horizontal legislation': pin = 2
    elif n.endswith(' - alignment with core horizontal legislation') or n in ('Core horizontal legislation - how the core laws fit together', 'EU Ecolabel - integration with industry and core horizontal legislation'): pin = 3
    elif n.endswith(' - deadlines and action checklist') or n == 'EU Ecolabel - common criteria architecture and hazard restrictions': pin = 4
    elif n == 'EU Ecolabel - product groups and criteria validity': pin = 5
    if f == 'analyses/Core horizontal legislation':
        if n in CORE_NAV: pin = CORE_NAV.index(n) + 1
        elif n.startswith('EU Ecolabel - '): pin = 8 + (ECO_ORDER.index(n) + 1) / 100 if n in ECO_ORDER else 8.5
        else: pin = 7
    d = {'n': n, 'f': f, 'fm': fm, 'b': b}
    if pin: d['pin'] = pin
    pages.append(d)
topic = sorted([d for d in pages if d['f'] == 'analyses/Core horizontal legislation' and d.get('pin') == 7], key=lambda d: d['n'].lower())
for i, d in enumerate(topic): d['pin'] = 7 + i / 100

order = []
if a.previous and os.path.exists(a.previous):
    m = re.search(r'const P=(\[.*?\]);\n', open(a.previous, encoding='utf-8').read(), re.S)
    if m: order = [x['n'] for x in json.loads(m.group(1))]
pos = {k: i for i, k in enumerate(order)}
pages.sort(key=lambda d: (0 if d['n'] == 'index' and d['f'] == '' else 1, pos.get(d['n'], 10**6)))

tpl = (pathlib.Path(__file__).resolve().parent / 'template.html').read_text(encoding='utf-8')
data = json.dumps(pages, ensure_ascii=False).replace('</', '<\\/')
html = tpl.replace('/*__PAGES__*/[]', data).replace('/*__RAW__*/{}', json.dumps(RAWMAP, ensure_ascii=False))
OUT.write_text(html, encoding='utf-8')

names = [d['n'].lower() for d in pages]
dups = sorted({x for x in names if names.count(x) > 1})
links = set()
for d in pages:
    for l in re.findall(r'\[\[([^\]|#]+)', d['b'] + ' ' + json.dumps(d['fm'], ensure_ascii=False)):
        links.add(l.strip().rstrip('\\').split('/')[-1].replace('.md', '').lower())
unres = sorted(l for l in links if l not in set(names) and l not in RAWMAP)
print(f'{OUT}\npages {len(pages)} | bytes {len(html.encode("utf-8")):,} | legal texts linked {len(RAWMAP)} | duplicate names {dups or 0} | unresolved links {len(unres)}')
if unres: print('UNRESOLVED:', unres[:200])
