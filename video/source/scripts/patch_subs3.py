p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\scripts\build_video.py'
s=open(p,encoding='utf-8').read()
s=s.replace("if tok_units(cl) <= 34:", "if tok_units(cl) <= 42:")
s=s.replace("if p and w + units(t) > 34:", "if p and w + units(t) > 42:")
s=s.replace("if cur and cw + pw > 36:", "if cur and cw + pw > 44:")
s=s.replace("lines = wrap_tokens(c, 20)", "lines = wrap_tokens(c, 24)")
s=s.replace("lines = wrap_tokens(c, 20)", "lines = wrap_tokens(c, 24)")
open(p,'w',encoding='utf-8').write(s)
print('subtitle width patched')
