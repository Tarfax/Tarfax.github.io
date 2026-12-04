"""Preserve the original public portfolio and download its homepage media."""
from pathlib import Path
from urllib.request import urlopen
import json

root = Path(__file__).resolve().parents[1]
archive = root / 'source-archive'
assets = root / 'assets'
archive.mkdir(exist_ok=True)
assets.mkdir(exist_ok=True)
pages = ['home', 'home/about-me', 'home/pretty-shore-2021', 'home/beppus-2021', 'home/gummy-factory-2021', 'home/core-control-2020']
for page in pages:
    with urlopen('https://tarfax.wixsite.com/' + page) as response:
        (archive / (page.replace('/', '-') + '.html')).write_bytes(response.read())
media = {'beppus': 'a75aa817087a43c98c5373c04c01dc14', 'pretty-shore': '041b4028800a4e7ea7e03afd6e0cf31f', 'core-control': 'b446deba5f284d8b95c9bad8b450d25e', 'gummy-factory': '78269a6b30064ea4b1280253b5859558'}
manifest = []
for name, identifier in media.items():
    for extension, url in [('jpg', f'https://static.wixstatic.com/media/7b6aff_{identifier}f000.jpg'), ('mp4', f'https://video.wixstatic.com/video/7b6aff_{identifier}/480p/mp4/file.mp4')]:
        with urlopen(url) as response:
            target = assets / f'{name}.{extension}'
            target.write_bytes(response.read())
            manifest.append({'file': str(target.relative_to(root)), 'source': url})
            print(target.name, target.stat().st_size)
cv = 'https://f1f55f12-5114-4124-b785-9fd78df3a64f.filesusr.com/ugd/7b6aff_985822d033ff42159a8e2e62e34f7792.pdf'
with urlopen(cv) as response:
    (assets / 'mikael-cedergren-cv.pdf').write_bytes(response.read())
(archive / 'media-sources.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
