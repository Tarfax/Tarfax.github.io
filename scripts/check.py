"""Check local href/src/poster paths, fragment targets and HTML page metadata."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs=[]; self.ids=set(); self.h1=0; self.title=False; self.lang=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag=='h1': self.h1+=1
        if tag=='title': self.title=True
        if tag=='html': self.lang=a.get('lang')=='en'
        for key in ('href','src','poster'):
            if a.get(key): self.refs.append(a[key])

files=[root/'index.html',root/'404.html',*sorted((root/'projects').glob('*.html'))]
pages={}
for file in files:
    p=Page(); p.feed(file.read_text(encoding='utf-8')); pages[file.resolve()]=p
errors=[]
for file,p in pages.items():
    if p.h1!=1 or not p.title or not p.lang: errors.append(f'{file.name}: invalid page metadata or H1 count')
    for ref in p.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc: continue
        target=(file.parent/unquote(u.path)).resolve() if u.path else file
        if not target.is_file(): errors.append(f'{file.name}: missing {ref}')
        elif u.fragment and target in pages and u.fragment not in pages[target].ids: errors.append(f'{file.name}: missing fragment {ref}')
if errors: raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} pages; local links, fragments, assets, titles, language and H1s verified.')
