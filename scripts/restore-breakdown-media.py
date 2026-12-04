"""Recover selected original demonstrations from the archived portfolio HTML."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import urlopen
import json

ROOT=Path(__file__).resolve().parents[1]
SELECTION={
 'pretty-shore-2021':{
  'comp-ksm0qjd3':'shore-lifeguard','comp-ksm2eme1':'shore-needs',
  'comp-ksly5rm7':'shore-grid-valid','comp-ksly5rmq':'shore-grid-invalid',
  'comp-ksnaco823':'shore-selection','comp-ksnboa51':'shore-hiring',
  'comp-ksnc1y7e':'shore-build-over-visitor','comp-ksnic0vg':'shore-lighting',
  'comp-ksnhnetm':'shore-building-animation',
  'PrettyShore_AIVisitorBehaviour_Flowchart.png':'shore-ai-flowchart',
  'PrettyShore_AnimationTree.png':'shore-animation-tree',
  'PrettyShore_Rendering_Tool.png':'shore-lighting-tool'},
 'gummy-factory-2021':{'comp-ksrp2jvr':'gummy-elevator','comp-ksrp2jx8':'gummy-chest','comp-ksrqkllk':'gummy-inventory-door','comp-ksrsl8ee':'gummy-crafting'},
 'core-control-2020':{'comp-kslucuww':'core-projectile-1','comp-kslue12q':'core-projectile-2','comp-ksluehev':'core-projectile-3','CoreControl_AIPattern.png':'core-ai-pattern','CoreControl_AITool.png':'core-ai-tool'}
}
class Media(HTMLParser):
 def __init__(self,selection):
  super().__init__();self.selection=selection;self.items=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'data-video-info' in a:
   info=json.loads(a['data-video-info']); key=info['containerId']
   if key in self.selection:
    name=self.selection[key]; quality=info['qualities'][-1]
    self.items.extend([(name+'.mp4','https://video.wixstatic.com/'+quality['url']),(name+'.jpg','https://static.wixstatic.com/media/'+info['videoId']+'f000.jpg')])
  elif tag=='img' and a.get('alt') in self.selection:
   name=self.selection[a['alt']];url=a['src'].split('/v1/')[0]
   self.items.append((name+'.png',url))

target=ROOT/'assets'/'breakdowns';target.mkdir(exist_ok=True)
records=[]
for page,selection in SELECTION.items():
 parser=Media(selection);parser.feed((ROOT/'source-archive'/f'home-{page}.html').read_text(encoding='utf-8'))
 for name,url in parser.items:
  dest=target/name
  if not dest.exists(): dest.write_bytes(urlopen(url).read())
  records.append({'file':name,'source':url,'originalPage':page})
 print(page,len(parser.items),'assets')
(ROOT/'source-archive'/'breakdown-media.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
