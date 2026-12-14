import os, json, re, subprocess
BASE = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
FF = r'C:\b\iff\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
tl = json.load(open(os.path.join(BASE, 'timeline.json'), encoding='utf-8'))
TOTAL = tl['total']; timeline = tl['segments']
TOKEN_RE = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_.+\-/%]*|.')
def units(t): return sum(0.55 if ord(c) < 128 else 1.0 for c in t)
def wrap_tokens(toks, maxw=24):
    lines=[]; cur=''; cw=0.0
    for t in toks:
        tw=units(t)
        if cur and cw+tw>maxw and t not in '，。；！？、：':
            lines.append(cur); cur=''; cw=0.0
        cur+=t; cw+=tw
    if cur: lines.append(cur)
    return lines
def clause_tokens(text):
    tokens=TOKEN_RE.findall(text); clauses=[]; cur=[]
    for t in tokens:
        cur.append(t)
        if t in '，。；！？、：': clauses.append(cur); cur=[]
    if cur: clauses.append(cur)
    return clauses
def split_cues(text):
    clauses=clause_tokens(text); lines=[]; cur=''; cw=0.0
    for cl in clauses:
        ct=''.join(cl); cw2=units(ct); cl_lines=wrap_tokens(cl,24)
        if len(cl_lines)>1:
            if cur: lines.append(cur); cur=''; cw=0.0
            lines.extend(cl_lines)
        else:
            if cur and cw+cw2>24:
                lines.append(cur); cur=''; cw=0.0
            cur+=ct; cw+=cw2
    if cur: lines.append(cur)
    return [lines[i:i+2] for i in range(0,len(lines),2)]
def ts_ass(t):
    h=int(t//3600); m=int((t%3600)//60); sec=t%60; return f'{h}:{m:02d}:{sec:05.2f}'
def ts_srt(t):
    h=int(t//3600); m=int((t%3600)//60); sec=int(t%60); ms=int(round((t-int(t))*1000))
    if ms==1000: sec+=1; ms=0
    return f'{h:02d}:{m:02d}:{sec:02d},{ms:03d}'
ass_head = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Microsoft YaHei,40,&H00FFFFFF,&H000000FF,&H00101828,&H99000000,-1,0,0,0,100,100,0,0,1,2.5,0,2,70,70,26,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
ass=[]; srt=[]; idx=1
for item in timeline:
    if not item.get('text'): continue
    cues=split_cues(item['text'])
    weights=[sum(units(l) for l in cue) for cue in cues]; tw=sum(weights) or 1.0
    t=item['audio_start']
    for ci,cue in enumerate(cues):
        d=item['audio_dur']*(weights[ci]/tw)
        st=t; en=min(t+d-0.05, item['audio_start']+item['audio_dur']-0.04)
        if en<=st: en=st+0.2
        ass.append(f'Dialogue: 0,{ts_ass(st)},{ts_ass(en)},Default,,0,0,0,,' + '\\N'.join(cue))
        srt.append(f'{idx}\n{ts_srt(st)} --> {ts_srt(en)}\n' + '\n'.join(cue) + '\n')
        idx+=1; t+=d
open(os.path.join(BASE,'subs.ass'),'w',encoding='utf-8').write(ass_head+'\n'.join(ass)+'\n')
open(os.path.join(BASE,'subs.srt'),'w',encoding='utf-8').write('\n'.join(srt))
print('cues', len(ass))
subprocess.run([FF,'-hide_banner','-loglevel','error','-y','-i','videos/all.mp4','-i','audio/mix.wav','-vf',f'ass=subs.ass,fade=t=in:st=0:d=0.7,fade=t=out:st={TOTAL-2.6:.2f}:d=2.6','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart','Windows11_SwitchV2_6min.mp4'], cwd=BASE, check=True)
subprocess.run([FF,'-hide_banner','-loglevel','error','-y','-ss','4','-i','Windows11_SwitchV2_6min.mp4','-frames:v','1','-q:v','2','cover.jpg'], cwd=BASE, check=True)
print('done')
