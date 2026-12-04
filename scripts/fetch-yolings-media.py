"""Download selected showcase media from the original MegaGrant page."""
from pathlib import Path
from urllib.request import urlopen
import json
ROOT=Path(__file__).resolve().parents[1]
clips={
'explode':'4f359a40e5eb4465a89f884158fff38b',
'petrify':'84a8c40872704aa3a5932a76cf83489b',
'portal':'15d4dff17b0c4395aca775339951752d',
'supercharge':'1da6368624e94a6997e0d040ccb7c725',
'mind-control':'b6e81486091e4153a4b0214ea0ee0196',
'possession':'458590daa7d14b179a6cd007d0054086',
'restart':'e33d997085ac41fead68eff153eeb658',
'transition':'a4873a33a7304444b9d87ffa9df277ce',
'sound':'df94a1702dd14664a3a10e6a9f1fef90'}
dest=ROOT/'assets'/'yolings';dest.mkdir(exist_ok=True)
records=[]
for name,identifier in clips.items():
 for ext,url in [('mp4',f'https://video.wixstatic.com/video/7b6aff_{identifier}/1080p/mp4/file.mp4'),('jpg',f'https://static.wixstatic.com/media/7b6aff_{identifier}f000.jpg')]:
  target=dest/f'{name}.{ext}'
  if not target.exists():target.write_bytes(urlopen(url).read())
  records.append({'file':str(target.relative_to(ROOT)),'source':url})
 print(name,round((dest/f'{name}.mp4').stat().st_size/1048576,1),'MiB',flush=True)
url='https://static.wixstatic.com/media/7b6aff_82c0936030104ed79286810302084fd4~mv2.png'
(dest/'blueprint-composition.png').write_bytes(urlopen(url).read())
url='https://www-yolings-com.filesusr.com/html/7b6aff_f16bd544bd6baa32ad07819b626e5da8.html'
(ROOT/'source-archive'/'yolings-megagrant.html').write_bytes(urlopen(url).read())
(ROOT/'source-archive'/'yolings-media.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
