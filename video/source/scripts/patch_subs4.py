# fix WinX tile line
p1=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\make_slides.py'
s1=open(p1,encoding='utf-8').read()
s1=s1.replace("('WinX', ['ACPI / Windows 驱动基础', 'SwitchFan / JoyCon / SwitchExtensions'], C['cyan'])", "('WinX', ['ACPI / Windows 驱动基础', 'SwitchFan / JoyCon', 'SwitchExtensions'], C['cyan'])")
open(p1,'w',encoding='utf-8').write(s1)

p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\build_video.py'
s=open(p,encoding='utf-8').read()
start=s.index('TOKEN_RE = re.compile')
end=s.index('def ts_ass(t):')
new = '''TOKEN_RE = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_.+\\-/%]*|.')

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
    clauses = clause_tokens(text)
    pieces = []
    for cl in clauses:
        lines = wrap_tokens(cl, 24)
        if len(lines) <= 2:
            pieces.append(lines)
        else:
            chunk = []
            for tok in cl:
                trial = chunk + [tok]
                if len(wrap_tokens(trial, 24)) > 2 and chunk:
                    pieces.append(wrap_tokens(chunk, 24)); chunk = [tok]
                else:
                    chunk = trial
            if chunk: pieces.append(wrap_tokens(chunk, 24))
    cues = []; cur_lines = []
    for pl in pieces:
        if cur_lines and len(cur_lines) + len(pl) > 2:
            cues.append(cur_lines); cur_lines = []
        cur_lines += pl
    if cur_lines: cues.append(cur_lines)
    return cues

'''
s = s[:start] + new + s[end:]
ls = s.index("ass_lines = []; srt_lines = []; idx = 1")
le = s.index("open(os.path.join(BASE, 'subs.ass')")
new_loop = '''ass_lines = []; srt_lines = []; idx = 1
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
        txt = '\\\\N'.join(cue)
        ass_lines.append(f'Dialogue: 0,{ts_ass(st)},{ts_ass(en)},Default,,0,0,0,,{txt}')
        srt_lines.append(f'{idx}\\n{ts_srt(st)} --> {ts_srt(en)}\\n' + '\\n'.join(cue) + '\\n')
        idx += 1
        t += d
'''
s = s[:ls] + new_loop + s[le:]
open(p,'w',encoding='utf-8').write(s)
print('clause subtitles patched')
