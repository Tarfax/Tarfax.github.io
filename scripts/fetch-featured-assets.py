"""Download artwork from official project pages; record its origin locally."""
from pathlib import Path
from urllib.request import urlopen
from html.parser import HTMLParser
import json
import base64

ROOT = Path(__file__).resolve().parents[1]
class Images(HTMLParser):
    def __init__(self):
        super().__init__(); self.image=None; self.screenshot=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='meta' and a.get('property')=='og:image': self.image=a.get('content')
        if tag=='img' and a.get('alt')=='Platforms and a glowing portal in a torchlit stone chamber': self.screenshot=a.get('src')

sources={
 'undead-inc': 'https://store.steampowered.com/app/2104880/',
 'trollheim-gnomes': 'https://store.steampowered.com/app/4139890/TROLLHEIM_GNOMES/?l=english',
 'yolings': 'https://www-yolings-com.filesusr.com/html/7b6aff_ad0f277a53eeb2c22cc13ff48b2b4f55.html'
}
records=[]
for slug,url in sources.items():
    raw=urlopen(url).read()
    (ROOT/'source-archive'/f'{slug}.html').write_bytes(raw)
    parser=Images();parser.feed(raw.decode('utf-8'))
    image=parser.screenshot if slug=='yolings' else parser.image
    if not image: raise RuntimeError(f'No artwork found: {slug}')
    if image.startswith('data:'):
        extension='avif'; content=base64.b64decode(image.split(',',1)[1])
    else:
        extension='jpg';content=urlopen(image).read()
    target=ROOT/'assets'/f'{slug}.{extension}'
    target.write_bytes(content)
    records.append({'file':target.name,'page':url,'image':image if not image.startswith('data:') else 'Embedded screenshot, alt: Platforms and a glowing portal in a torchlit stone chamber'})
    print(target.name,len(content))
(ROOT/'source-archive'/'featured-media-sources.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
