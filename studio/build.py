from pathlib import Path
import json,sys
base=Path(__file__).resolve().parent
root=base.parent/'vibe-motion'
sys.path.insert(0,str(root/'scripts'))
from direct import rows,prompt,V
data=[]
for i,(slug,name,aliases,action,test,link) in enumerate(rows,1):
    demo=V/'demos'/slug
    line=(V/'prompts'/(slug+'.md')).read_text().splitlines()[2].split('：',1)[1]
    src={str(f.relative_to(demo)):f.read_text() for f in sorted(demo.rglob('*')) if f.is_file() and f.suffix in ['.js','.mjs','.html','.py','.md'] or f.name=='cues.json'}
    data.append(dict(id=f'MG{i:02}',slug=slug,name=name,line=line.split(' · AI')[0],action=action,test=test,link=link,src=src,prompt=prompt(slug),local=(base/'videos'/(slug+'.mp4')).exists()))
(base/'data.js').write_text('const films='+json.dumps(data,ensure_ascii=False)+';const licenseText='+json.dumps((V/'LICENSE').read_text()))
