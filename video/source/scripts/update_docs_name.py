import re
base=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
for fn in ['README.md','发布文案.md']:
    p=base+'\\'+fn
    s=open(p,encoding='utf-8').read()
    s=s.replace('Windows11_SwitchV2_6min.mp4','Windows11_SwitchV2_6min_final.mp4')
    open(p,'w',encoding='utf-8').write(s)
print('docs updated')
