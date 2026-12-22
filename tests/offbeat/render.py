import subprocess,sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
from imageio_ffmpeg import get_ffmpeg_exe
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page()
 p.set_content('<canvas width="1920" height="1080"></canvas>')
 p.add_script_tag(path='film.js')
 def frame(i):return base64.b64decode(p.evaluate('render',i))
 if len(sys.argv)>1:
  im=Image.new('RGB',(960,1080))
  for n,i in enumerate([0,28,90,128,177,219,251,299]):
   im.paste(Image.open(io.BytesIO(frame(i))).resize((480,270)),(480*(n%2),270*(n//2)))
  im.save('keys.jpg',quality=95)
 else:
  q=subprocess.Popen([get_ffmpeg_exe(),'-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-movflags','+faststart','video.mp4'],stdin=subprocess.PIPE)
  for i in range(300):q.stdin.write(frame(i))
  q.stdin.close()
  assert q.wait()==0
 b.close()
