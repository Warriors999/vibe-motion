"""Refresh gallery text from the six standalone prompts after editing."""
import json
from pathlib import Path
base=Path(__file__).resolve().parent
rows=[]
for key in ['bauhaus','liquid','collage','glass','pixel','hud']:
    text=(base.parent/'vibe-motion'/'references'/(key+'.md')).read_text(encoding='utf-8')
    name,title=text.splitlines()[0].removeprefix('# ').split(' · ')
    rows.append([key,name,title,text])
(base/'catalog.js').write_text('const works='+json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
