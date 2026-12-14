p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\build_video.py'
s=open(p,encoding='utf-8').read()
if 'def ts_ass(t):' not in s:
    fn = '''def ts_ass(t):
    h = int(t // 3600); m = int((t % 3600) // 60); sec = t % 60
    return f'{h}:{m:02d}:{sec:05.2f}'

def ts_srt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); sec = int(t % 60); ms = int(round((t - int(t)) * 1000))
    if ms == 1000: sec += 1; ms = 0
    return f'{h:02d}:{m:02d}:{sec:02d},{ms:03d}'

'''
    s = s.replace("ass_head = '''", fn + "ass_head = '''", 1)
open(p,'w',encoding='utf-8').write(s)
print('helpers restored')
