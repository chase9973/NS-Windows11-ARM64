import os, json, re, subprocess, wave, math, sys
import numpy as np

BASE = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
FF = r'C:\b\iff\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
LOCAL = r'C:\Users\Administrator\Downloads\studio_video_1797250189647.mp4'
SLIDES = os.path.join(BASE, 'slides')
AUDIO = os.path.join(BASE, 'audio')
VIDEOS = os.path.join(BASE, 'videos')
os.makedirs(VIDEOS, exist_ok=True)

nar = json.load(open(os.path.join(BASE, 'scripts', 'narration.json'), encoding='utf-8'))
segs = nar['segments']
durs = json.load(open(os.path.join(AUDIO, 'durations.json')))

PRE = 6.0
GAP = 0.9
EXTRA = {'outro': 2.0, 'gpu_stack': 1.5, 'cpu_verify': 1.5, 'contrib': 2.0, 'thanks': 3.0, 'tools': 1.0, 'author': 3.0, 'roadmap': 2.0, 'cta': 8.0}
FOOT = {'cold_open': 40.0, 'hook': 36.0, 'gpu': 78.0, 'desktop': 42.0, 'cpu': 82.0}

timeline = []
cursor = 0.0
# cold open
timeline.append({'id': 'cold_open', 'slide': 'cold_open', 'start': 0.0, 'dur': PRE + GAP, 'audio_start': None, 'audio_dur': 0.0, 'footage': FOOT['cold_open']})
cursor = PRE + GAP
for seg in segs:
    sid = seg['id']; ad = durs[sid]; ex = EXTRA.get(sid, 0.0); dur = ad + ex + GAP
    item = {'id': sid, 'slide': seg['slide'], 'start': round(cursor, 3), 'dur': round(dur, 3),
            'audio_start': round(cursor, 3), 'audio_dur': round(ad, 3), 'text': seg['text'],
            'footage': (FOOT.get(sid) if seg.get('footage') else None)}
    timeline.append(item)
    cursor += dur
TOTAL = round(cursor, 3)
json.dump({'total': TOTAL, 'segments': timeline}, open(os.path.join(BASE, 'timeline.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('TOTAL', TOTAL, 'segments', len(timeline))

# ---------- subtitles ----------
TOKEN_RE = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_.+\-/%]*|.')

def units(t):
    return sum(0.55 if ord(c) < 128 else 1.0 for c in t)

def wrap_tokens(toks, maxw=24):
    lines = []; cur = ''; cw = 0.0
    for t in toks:
        tw = units(t)
        if cur and cw + tw > maxw and t not in '，。；！？、：':
            lines.append(cur); cur = ''; cw = 0.0
        cur += t; cw += tw
    if cur: lines.append(cur)
    return lines

def clause_tokens(text):
    tokens = TOKEN_RE.findall(text)
    clauses = []; cur = []
    for t in tokens:
        cur.append(t)
        if t in '，。；！？、：':
            clauses.append(cur); cur = []
    if cur: clauses.append(cur)
    return clauses

def split_cues(text):
    clauses = clause_tokens(text); lines = []; cur = ''; cw = 0.0
    for cl in clauses:
        ct = ''.join(cl); cw2 = units(ct); cl_lines = wrap_tokens(cl, 24)
        if len(cl_lines) > 1:
            if cur: lines.append(cur); cur = ''; cw = 0.0
            lines.extend(cl_lines)
        else:
            if cur and cw + cw2 > 24:
                lines.append(cur); cur = ''; cw = 0.0
            cur += ct; cw += cw2
    if cur: lines.append(cur)
    return [lines[i:i+2] for i in range(0, len(lines), 2)]

def ts_ass(t):
    h = int(t // 3600); m = int((t % 3600) // 60); sec = t % 60
    return f'{h}:{m:02d}:{sec:05.2f}'

def ts_srt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); sec = int(t % 60); ms = int(round((t - int(t)) * 1000))
    if ms == 1000: sec += 1; ms = 0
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
ass_lines = []; srt_lines = []; idx = 1
for item in timeline:
    if not item.get('text'): continue
    cues = split_cues(item['text'])
    weights = [sum(units(l) for l in cue) for cue in cues]
    total_w = sum(weights) or 1.0
    t = item['audio_start']
    for ci, cue in enumerate(cues):
        d = item['audio_dur'] * (weights[ci] / total_w)
        st = t; en = min(t + d - 0.05, item['audio_start'] + item['audio_dur'] - 0.04)
        if en <= st: en = st + 0.2
        txt = '\\N'.join(cue)
        ass_lines.append(f'Dialogue: 0,{ts_ass(st)},{ts_ass(en)},Default,,0,0,0,,{txt}')
        srt_lines.append(f'{idx}\n{ts_srt(st)} --> {ts_srt(en)}\n' + '\n'.join(cue) + '\n')
        idx += 1
        t += d
open(os.path.join(BASE, 'subs.ass'), 'w', encoding='utf-8').write(ass_head + '\n'.join(ass_lines) + '\n')
open(os.path.join(BASE, 'subs.srt'), 'w', encoding='utf-8').write('\n'.join(srt_lines))
print('subtitle cues', len(ass_lines))

# ---------- audio ----------
SR = 48000
N = int(TOTAL * SR)
narr = np.zeros((N, 2), dtype=np.float32)
for item in timeline:
    if not item.get('audio_start'): continue
    wav = os.path.join(AUDIO, item['id'] + '.wav')
    with wave.open(wav, 'rb') as w:
        assert w.getframerate() == SR and w.getnchannels() == 2
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    data = data.reshape(-1, 2)
    # per-segment loudness normalize to RMS 0.095
    rms = float(np.sqrt(np.mean(data ** 2))) + 1e-9
    data = data * (0.095 / rms)
    pk = float(np.max(np.abs(data)))
    if pk > 0.98: data *= 0.98 / pk
    s = int(item['audio_start'] * SR); e = min(N, s + len(data))
    narr[s:e] += data[:e - s]

def make_bgm(n=N):
    sr = SR; t = np.arange(n, dtype=np.float32) / sr
    out = np.zeros((n, 2), dtype=np.float32)
    chords = [(110.00, 261.63, 329.63), (87.31, 220.00, 261.63), (130.81, 329.63, 392.00), (98.00, 246.94, 293.66)]
    # pad: 4s chords
    for k in range(int(np.ceil(n / (4 * sr))) + 1):
        s = k * 4 * sr; e = min(n, s + 4 * sr)
        if s >= n: break
        tt = t[s:e] - k * 4
        env = np.minimum(tt / 1.5, 1.0) * np.clip((4 - tt) / 1.5, 0, 1)
        root, third, fifth = chords[k % 4]
        sig = 0.50 * np.sin(2 * np.pi * root * t[s:e]) + 0.22 * np.sin(2 * np.pi * third * t[s:e] + 0.4) + 0.18 * np.sin(2 * np.pi * fifth * t[s:e] + 0.9)
        sig *= (0.82 + 0.18 * np.sin(2 * np.pi * 0.11 * t[s:e]))
        out[s:e, 0] += sig * env * 0.50
        out[s:e, 1] += sig * env * 0.50
    # soft pulse every 0.5s
    for k in range(int(TOTAL / 0.5) + 1):
        s = int(k * 0.5 * sr); e = min(n, s + int(0.22 * sr))
        if s >= n: break
        tt = np.arange(e - s, dtype=np.float32) / sr
        env = np.exp(-tt * 16)
        f = 52 + 38 * np.exp(-tt * 32)
        ph = 2 * np.pi * np.cumsum(f) / sr
        pk = np.sin(ph) * env * 0.22
        out[s:e, 0] += pk; out[s:e, 1] += pk
    # high sparkle every 2s
    for k in range(int(TOTAL / 2.0) + 1):
        s = int(k * 2.0 * sr); e = min(n, s + int(0.6 * sr))
        if s >= n: break
        tt = np.arange(e - s, dtype=np.float32) / sr
        env = np.exp(-tt * 7) * (1 - np.exp(-tt * 120))
        freq = (660, 880, 990, 784)[k % 4]
        sig = np.sin(2 * np.pi * freq * tt) * env * 0.04
        out[s:e, 0] += sig; out[s:e, 1] += sig
    # fades
    fi = int(1.0 * sr); fo = int(3.0 * sr)
    out[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)[:, None]
    out[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)[:, None]
    rms = float(np.sqrt(np.mean(out ** 2))) + 1e-9
    out *= 0.045 / rms
    return out

bgm = make_bgm()
# narration fade in/out
fi = int(0.6 * SR); fo = int(2.2 * SR)
narr[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)[:, None]
narr[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)[:, None]
mix = narr + bgm
pk = float(np.max(np.abs(mix)))
if pk > 0.97: mix *= 0.97 / pk
print('audio peak', round(pk, 3), 'narration rms', round(float(np.sqrt(np.mean(narr ** 2))), 4), 'mix rms', round(float(np.sqrt(np.mean(mix ** 2))), 4))
def write_wav(path, arr):
    d = (np.clip(arr, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
write_wav(os.path.join(AUDIO, 'mix.wav'), mix)
write_wav(os.path.join(AUDIO, 'bgm.wav'), bgm)

# ---------- video segments ----------
def run(args):
    p = subprocess.run(args, cwd=BASE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
    if p.returncode != 0:
        print('FFMPEG FAIL', p.returncode, ' '.join(args)[:200]); print(p.stdout[-1500:]); raise SystemExit(1)

concat = []
for i, item in enumerate(timeline):
    slide = os.path.join(SLIDES, item['slide'] + '.png')
    out = os.path.join(VIDEOS, 'seg%02d.mp4' % i)
    dur = item['dur']
    if item.get('footage') is not None:
        fs = item['footage']
        fc = f"[0:v]scale=1920:1080,setsar=1[bg];[1:v]scale=506:900,tpad=stop_mode=clone:stop_duration=30,trim=duration={dur:.3f},setpts=PTS-STARTPTS[fg];[bg][fg]overlay=1338:96:shortest=1,format=yuv420p[v]"
        args = [FF, '-hide_banner', '-loglevel', 'error', '-y', '-loop', '1', '-i', slide, '-ss', str(fs), '-i', LOCAL,
                '-filter_complex', fc, '-map', '[v]', '-t', f'{dur:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-an', out]
    else:
        args = [FF, '-hide_banner', '-loglevel', 'error', '-y', '-loop', '1', '-i', slide, '-t', f'{dur:.3f}', '-r', '30', '-vf', 'scale=1920:1080,setsar=1,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-an', out]
    run(args)
    concat.append("file 'seg%02d.mp4'" % i)
    print('seg', i, item['id'], round(dur, 2), 'done', flush=True)
open(os.path.join(BASE, 'videos', 'list.txt'), 'w', encoding='utf-8').write('\n'.join(concat) + '\n')
run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'videos/list.txt', '-c', 'copy', 'videos/all.mp4'])
print('concat done', flush=True)

# final encode with subtitles + audio
fade_st = max(0.0, TOTAL - 2.6)
vf = f"ass=subs.ass,fade=t=in:st=0:d=0.7,fade=t=out:st={fade_st:.2f}:d=2.6"
out_final = os.path.join(BASE, 'Windows11_SwitchV2_6min.mp4')
run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', 'videos/all.mp4', '-i', 'audio/mix.wav', '-vf', vf, '-map', '0:v', '-map', '1:a',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out_final])
print('FINAL', out_final, os.path.getsize(out_final), flush=True)
