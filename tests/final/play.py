from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome')
 p=b.new_page()
 p.goto(Path('video.mp4').resolve().as_uri())
 print(p.evaluate('''async()=>{const v=document.querySelector("video");v.muted=true;v.currentTime=0;await v.play();await new Promise(r=>v.onended=r);let q=v.getVideoPlaybackQuality();return [v.duration,v.videoWidth,v.videoHeight,q.totalVideoFrames,q.droppedVideoFrames]}'''))
 b.close()
