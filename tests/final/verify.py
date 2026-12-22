import imageio_ffmpeg as m,subprocess
f=m.get_ffmpeg_exe()
for name,filter in [('review','fps=2,scale=320:180,tile=4x5'),('fast',"select='between(n,193,208)',scale=320:180,tile=4x4")]:
 subprocess.run([f,'-y','-loglevel','error','-i','video.mp4','-vf',filter,'-frames:v','1',name+'.png'],check=True)
subprocess.run([f,'-i','video.mp4','-vf','blackdetect=d=0.01','-f','null','-'])
