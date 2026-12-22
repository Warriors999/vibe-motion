from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,imageio_ffmpeg as ff
from PIL import Image,ImageDraw,ImageOps
from urllib.parse import unquote,urlparse
import io
base=Path('studio/index.html').resolve()
sheet=Image.new("RGB",(1100,2250),"#121315")
with sync_playwright() as a:
 b=a.chromium.launch(channel='chrome')
 p=b.new_page(viewport=dict(width=1280,height=840))
 p.add_init_script("Object.defineProperty(navigator,'clipboard',{value:{writeText:async s=>window.copied=s}})")
 p.goto(base.as_uri())
 for i in range(15):
  p.locator("aside button").nth(i).click()
  p.click('#copy')
  assert p.evaluate("window.copied===films["+str(i)+"].prompt")
  p.click('#code');p.select_option('select','audio.py')
  assert p.locator('pre').inner_text().strip()==p.evaluate('f.src["audio.py"]').strip()
  p.click('#brief')
  v=Path(unquote(urlparse(p.locator('video').evaluate('v=>v.src')).path))
  p.evaluate("v=>v.load()",p.query_selector('video'))
  p.wait_for_function('document.querySelector("video").readyState>=1',timeout=5000)
  assert abs(p.evaluate('document.querySelector("video").duration')-10)<.2
  print(i+1,v.name,flush=True)
  raw=subprocess.check_output([ff.get_ffmpeg_exe(),'-v','error','-xerror','-i',str(v),'-map','0:a','-f','null','-','-map','0:v','-vf','fps=1/2,scale=240:135:force_original_aspect_ratio=decrease,pad=240:135:(ow-iw)/2:(oh-ih)/2,tile=5x1','-frames:v','1','-c:v','png','-f','image2pipe','-'])
  im=Image.open(io.BytesIO(raw))
  for j,idx in enumerate((0,2,3,4)):
   sheet.paste(im.crop((240*idx,0,240*idx+240,135)),(126+j*242,150*i+6))
  ImageDraw.Draw(sheet).text((8,i*150+54),f'MG{i+1:02}\n'+v.stem,fill='white')
 p.locator("aside button").first.click()
 for w,h in [(1280,840),(390,844)]:
  p.set_viewport_size(dict(width=w,height=h))
  p.evaluate("window.scrollTo(0,0)")
  p.screenshot(path=f'/tmp/studio{w}.png')
  print(w,p.evaluate('document.documentElement.scrollWidth'))
 b.close()
sheet.save('tests/rendered.jpg',quality=93)
sheet.resize((550,1125)).save('/tmp/all15.png')
