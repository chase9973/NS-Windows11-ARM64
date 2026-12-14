p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\build_video.py'
s=open(p,encoding='utf-8').read()
start=s.index('def split_cues(text, max_len=38):')
end=s.index("ass_head = '''")
new_block = '''TOKEN_RE = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_.+\\-/%]*|.')

def units(t):
    return sum(0.55 if ord(c) < 128 else 1.0 for c in t)

def tok_units(toks):
    return sum(units(t) for t in toks)

def wrap_tokens(toks, maxw=20):
    lines = []; cur = ''; cw = 0.0
    for t in toks:
        tw = units(t)
        if cur and cw + tw > maxw and t not in '，。；！？、：':
            lines.append(cur); cur = ''; cw = 0.0
        cur += t; cw += tw
    if cur: lines.append(cur)
    return lines

def split_cues(text):
    tokens = TOKEN_RE.findall(text)
    clauses = []; cur = []; cw = 0.0
    for t in tokens:
        cur.append(t); cw += units(t)
        if t in '，。；！？、：':
            clauses.append(cur); cur = []; cw = 0.0
    if cur: clauses.append(cur)
    pieces = []
    for cl in clauses:
        if tok_units(cl) <= 34:
            pieces.append(cl)
        else:
            p = []; w = 0.0
            for t in cl:
                if p and w + units(t) > 34:
                    pieces.append(p); p = []; w = 0.0
                p.append(t); w += units(t)
            if p: pieces.append(p)
    cues = []; cur = []; cw = 0.0
    for p in pieces:
        pw = tok_units(p)
        if cur and cw + pw > 36:
            cues.append(cur); cur = []; cw = 0.0
        cur += p; cw += pw
    if cur: cues.append(cur)
    finals = []
    for c in cues:
        lines = wrap_tokens(c, 20)
        if len(lines) <= 2:
            finals.append(c)
        else:
            half = tok_units(c) / 2.0; acc = 0.0; a = []; b = []
            for t in c:
                if acc < half:
                    a.append(t); acc += units(t)
                else:
                    b.append(t)
            if a: finals.append(a)
            if b: finals.append(b)
    return finals

'''
s = s[:start] + new_block + s[end:]
ls = s.index("ass_lines = []; srt_lines = []; idx = 1")
le = s.index("open(os.path.join(BASE, 'subs.ass')")
new_loop = '''ass_lines = []; srt_lines = []; idx = 1
for item in timeline:
    if not item.get('text'): continue
    cues = split_cues(item['text'])
    weights = [tok_units(c) for c in cues]
    total_w = sum(weights) or 1.0
    t = item['audio_start']
    for ci, c in enumerate(cues):
        d = item['audio_dur'] * (weights[ci] / total_w)
        st = t; en = min(t + d - 0.05, item['audio_start'] + item['audio_dur'] - 0.04)
        if en <= st: en = st + 0.2
        lines = wrap_tokens(c, 20)
        txt = '\\\\N'.join(lines)
        ass_lines.append(f'Dialogue: 0,{ts_ass(st)},{ts_ass(en)},Default,,0,0,0,,{txt}')
        srt_lines.append(f'{idx}\\n{ts_srt(st)} --> {ts_srt(en)}\\n' + ''.join(c) + '\\n')
        idx += 1
        t += d
'''
s = s[:ls] + new_loop + s[le:]
open(p,'w',encoding='utf-8').write(s)
print('patched build_video subtitles')
