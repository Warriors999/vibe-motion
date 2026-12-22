from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import subprocess,os,sys
from imageio_ffmpeg import get_ffmpeg_exe
out=Path("studio/proofs").resolve()
os.chdir(sys.argv[1])
import threading, json, sys
class H(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as a:
 b=a.chromium.launch(channel='chrome',args=['--use-angle=metal'])
 for d in sorted(Path('demos').glob('*')):
  if d.name.startswith('04-') or len(sys.argv)>2 and d.name not in sys.argv:continue
  err=[];vert=d.name.startswith('18')
  p=b.new_page(device_scale_factor=0.5,viewport=dict(width=1080 if vert else 1920,height=1920 if vert else 1080))
  p.on('pageerror',lambda exc:err.append(str(exc)[:110]))
  p.on('response',lambda r:err.append(r.url.split('/')[-1]) if r.status>=400 else None)
  p.route("**/fonts.css",lambda r:r.fulfill(status=200,content_type="text/css",body=""))
  p.route("**/*.ttf",lambda r:r.fulfill(path="/System/Library/Fonts/Supplemental/Arial Unicode.ttf" if "LXGW" in r.request.url else "/System/Library/Fonts/Supplemental/Arial Bold.ttf"))
  try:
   p.goto(f'http://127.0.0.1:{server.server_port}/{d}/index.html',timeout=18000)
   p.wait_for_function('window.__ready===true',timeout=35000)
   proc=subprocess.Popen([get_ffmpeg_exe(),'-loglevel','error','-y','-f','image2pipe','-framerate','12','-i','-','-i',str(d/'out/audio.wav'),'-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-movflags','+faststart',str(out/(d.name+'.mp4'))],stdin=subprocess.PIPE)
   for i in range(120):
    p.evaluate('t=>window.renderAt(t)',i/12);proc.stdin.write(p.screenshot(type='jpeg',quality=95))
   proc.stdin.close()
   assert proc.wait()==0
   print(d.name,'ok',err[:10],flush=True)
  except Exception as ex:print(d.name,str(ex)[:120],err[:12],flush=True)
  p.close()
