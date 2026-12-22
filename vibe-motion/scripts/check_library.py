"""Check the pinned source files and prompt routes, without accessing the network."""
from direct import ROOT,V,rows,pick,prompt
from pathlib import Path
import hashlib,subprocess as sp,sys,json
files=json.loads((ROOT/'references/upstream.json').read_text())['sha256']
for k,v in files.items():
    if hashlib.sha256((V/k).read_bytes()).hexdigest()!=v:raise ValueError(k)
if len(rows)!=15 or len(set(r[0] for r in rows))!=15:raise ValueError('catalog count')
for i,r in enumerate(rows,1):
    key=f'MG{i:02}'
    if any(pick(q)!=r for q in [key,r[0],r[1],*r[2].split('|')]):raise ValueError(key)
    for f in ['audio.py','cues.json','index.html']:
        if not (V/'demos'/r[0]/f).is_file():raise FileNotFoundError(f)
    def run(*args):
        return sp.check_output([sys.executable,str(ROOT/'scripts/direct.py'),key,*args]).decode()
    raw=run('--raw').strip()
    if raw!=prompt(r[0]).strip():raise ValueError('raw drift')
    muted=run('--mute')
    if any(x in muted for x in ('audio present','loudness','true peak','Sound:', 'sound & sync')):raise ValueError(key+' mute')
    if raw.split('# Signature features')[1].split('# How to work')[0] not in muted:raise ValueError(key+' signature')
print(len(files),'upstream files verified;',len(rows),'routes, prompt and mute checks passed')
