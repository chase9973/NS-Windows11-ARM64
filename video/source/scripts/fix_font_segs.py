import os, json, subprocess, re
BASE=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
FF=r'C:\b\iff\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
tl=json.load(open(os.path.join(BASE,'timeline.json'),encoding='utf-8')); segs=tl['segments']; TOTAL=tl['total']
FOOT={'cold_open':40.0,'hook':36.0,'gpu':78.0,'desktop':42.0,'cpu':82.0}
def run(args):
    p=subprocess.run(args,cwd=BASE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
    if p.returncode!=0: print('FAIL',' '.join(args)[:200]); print(p.stdout[-1200:]); raise SystemExit(1)
for i in [0,7]:
    item=segs[i]; slide=os.path.join(BASE,'slides',item['slide']+'.png'); out=os.path.join(BASE,'videos','seg%02d.mp4'%i); dur=item['dur']
    if item.get('footage') is not None:
        fs=item['footage']
        fc=f"[0:v]scale=1920:1080,setsar=1[bg];[1:v]scale=506:900,tpad=stop_mode=clone:stop_duration=30,trim=duration={dur:.3f},setpts=PTS-STARTPTS[fg];[bg][fg]overlay=1338:96:shortest=1,format=yuv420p[v]"
        args=[FF,'-hide_banner','-loglevel','error','-y','-loop','1','-i',slide,'-ss',str(fs),'-i',r'C:\Users\Administrator\Downloads\studio_video_1797250189647.mp4','-filter_complex',fc,'-map','[v]','-t',f'{dur:.3f}','-r','30','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-an',out]
    else:
        args=[FF,'-hide_banner','-loglevel','error','-y','-loop','1','-i',slide,'-t',f'{dur:.3f}','-r','30','-vf','scale=1920:1080,setsar=1,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-an',out]
    run(args); print('rebuilt seg',i,flush=True)
vdir=os.path.join(BASE,'videos')
files=sorted([f for f in os.listdir(vdir) if re.match(r'seg\d+\.mp4$',f)])
open(os.path.join(vdir,'list.txt'),'w').write('\n'.join("file '%s'"%f for f in files)+'\n')
run([FF,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i','videos/list.txt','-c','copy','videos/all.mp4'])
run([FF,'-hide_banner','-loglevel','error','-y','-i','videos/all.mp4','-i','audio/mix.wav','-vf',f'ass=subs.ass,fade=t=in:st=0:d=0.7,fade=t=out:st={TOTAL-2.6:.2f}:d=2.6','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart','Windows11_SwitchV2_6min_new2.mp4'])
run([FF,'-hide_banner','-loglevel','error','-y','-ss','4','-i','Windows11_SwitchV2_6min_new2.mp4','-frames:v','1','-q:v','2','cover.jpg'])
print('DONE2',flush=True)
