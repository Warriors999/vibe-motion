"""python inspect_film.py movie.mp4 new-folder --at 6.7"""
import argparse,subprocess as sp,json
from pathlib import Path
import imageio_ffmpeg as ff
a=argparse.ArgumentParser(description=__doc__);a.add_argument('video',type=Path);a.add_argument('out',type=Path);a.add_argument('--at',type=float)
o=a.parse_args();o.out.mkdir(parents=True,exist_ok=False)
def run(*args):
    cmd=[ff.get_ffmpeg_exe(),'-hide_banner','-nostats','-i',str(o.video),*args]
    return sp.run(cmd,stderr=sp.PIPE,text=True,check=True).stderr
stats=run('-vf','blackdetect=d=0.2,freezedetect=d=1.0','-af','ebur128=peak=true:framelog=verbose','-f','null','-')
(o.out/'decode.log').write_text(stats)
reader=ff.read_frames(str(o.video));meta=next(reader);reader.close()
w,h=meta['size'];fps=meta['fps'];duration=meta['duration']
if duration<=0:raise ValueError('Duration unavailable')
n=max(1,round(duration*2));cols=5 if w>h else 8
scale='scale=300:-2' if w>h else 'scale=-2:270'
run('-vf',f'fps=2:start_time=0,{scale},tile={cols}x{(n+cols-1)//cols}','-frames:v','1',str(o.out/'overview.jpg'))
run('-vf',f'fps={6/duration:.8f}','-frames:v','6',str(o.out/'key-%02d.png'))
if o.at is not None:
    start=max(0,min(duration-12/fps,o.at-6/fps))
    run('-vf',f'trim=start={start},setpts=PTS-STARTPTS,{scale},tile=4x3','-frames:v','1',str(o.out/'strip.jpg'))
summary=dict(meta,frames=ff.count_frames_and_secs(str(o.video))[0],warnings=[l for l in stats.splitlines() if 'black_start' in l or 'freeze_start' in l])
if 'Audio:' in stats:summary['meter']=stats.split('Summary:')[-1][-600:]
(o.out/'summary.json').write_text(json.dumps(summary,indent=2))
print(summary)
