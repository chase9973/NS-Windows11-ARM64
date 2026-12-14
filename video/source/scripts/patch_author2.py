p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\build_video.py'
s=open(p,encoding='utf-8').read()
s=s.replace("EXTRA = {'outro': 2.0, 'gpu_stack': 1.5, 'cpu_verify': 1.5, 'contrib': 1.0, 'thanks': 1.5, 'roadmap': 1.0, 'cta': 4.0}",
            "EXTRA = {'outro': 2.0, 'gpu_stack': 1.5, 'cpu_verify': 1.5, 'contrib': 2.0, 'thanks': 3.0, 'tools': 1.0, 'author': 3.0, 'roadmap': 2.0, 'cta': 8.0}")
start=s.index('def split_cues(text):')
end=s.index('def ts_ass(t):')
new='''def split_cues(text):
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

'''
s=s[:start]+new+s[end:]
open(p,'w',encoding='utf-8').write(s)
print('build patched')
