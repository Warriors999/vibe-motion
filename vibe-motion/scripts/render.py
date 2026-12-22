import subprocess as sp, tempfile,base64,argparse
from pathlib import Path
import numpy as np,imageio_ffmpeg as ff
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
modes=['bauhaus','liquid','collage','glass','pixel','hud']
def sound(k):
 t=np.arange(480000)/48000
 beat=[.5,1,.5,1,.25,.5][k];u=t%beat;n=(t/beat).astype(int)
 hz=np.array([220,330,440,277.18,329.63,493.88,415.3,329.63])[n%8]*[1,.5,1,2,2,1][k]
 phase=np.pi*2*hz*u
 hit=np.sin(2*np.pi*(49*u+1.9*(1-np.exp(-35*u))))*np.exp(-11*u)
 note=np.sin(phase+.6*np.sin(2*phase))
 noise=np.random.default_rng(88).normal(size=len(t))
 if k==4:note=np.sign(np.sin(phase))*.48
 if k==5:note=np.sin(phase*3+200*u*u)
 if k in [1,3]:note=np.sin(phase)+.45*np.sin(phase*1.5)+.3*np.sin(phase*2.01)
 y=note*np.exp(-[18,3,9,2,12,24][k]*u)*np.minimum(1,u*250)
 y+=hit*[.85,.42,.9,.16,.55,.6][k]+noise*np.exp(-80*u)*[.18,.02,.35,.01,.1,.12][k]
 if k in [1,3,5]:y+=.25*np.sin(2*np.pi*55*t+2*np.sin(4*t))*(1-np.cos(np.pi*t))
 y*=np.clip((10-t)*1.5,0,1)
 return (np.stack([y,y*.82+.18*np.roll(y,810)],1)*(.78/max(abs(y)))).astype('<f4').tobytes()
def run():
 a=argparse.ArgumentParser();a.add_argument('mode',choices=modes);a.add_argument('output',type=Path);a.add_argument('--still',type=int);a.add_argument('--width',type=int,default=1920);a.add_argument('--mute',action='store_true');o=a.parse_args()
 if o.output.exists():a.error('Choose an unused output path')
 with sync_playwright() as api,tempfile.TemporaryDirectory() as tmp:
  try:b=api.chromium.launch(channel='chrome')
  except Exception:b=api.chromium.launch()
  page=b.new_page();page.set_content(f'<canvas width="{o.width}" height="{o.width*9//16}"></canvas>')
  for js in ['stage',o.mode]:page.add_script_tag(path=str(root/'assets'/f'{js}.js'))
  def grab(i):return base64.b64decode(page.evaluate("i=>{frame(i);return canvas.toDataURL('image/jpeg',.96).split(',')[1]}",i))
  if o.still is not None:o.output.write_bytes(grab(o.still));return
  raw=Path(tmp)/'audio.raw';raw.write_bytes(sound(modes.index(o.mode)))
  audio=[] if o.mute else ['-f','f32le','-ar','48000','-ac','2','-i',str(raw),'-c:a','aac','-b:a','192k']
  proc=sp.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-n','-f','image2pipe','-framerate','30','-i','-',*audio,'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(o.output)],stdin=sp.PIPE)
  try:
   for i in range(300):proc.stdin.write(grab(i))
  finally:proc.stdin.close();status=proc.wait()
  if status:raise RuntimeError(status)
if __name__=='__main__':run()
