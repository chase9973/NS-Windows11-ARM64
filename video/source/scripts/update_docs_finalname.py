base=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
for fn in ['README.md','发布文案.md']:
    p=base+'\\'+fn
    s=open(p,encoding='utf-8').read()
    s=s.replace('Windows11_SwitchV2_6min_final.mp4','Windows11_SwitchV2_6min_秋实chasE_最终版.mp4')
    s=s.replace('Windows11_SwitchV2_6min.mp4','Windows11_SwitchV2_6min_秋实chasE_最终版.mp4')
    open(p,'w',encoding='utf-8').write(s)
# 发布文案 add file note
p=base+r'\发布文案.md'
s=open(p,encoding='utf-8').read()
if '成片文件' not in s:
    s=s.replace('项目作者：秋实chasE','项目作者：秋实chasE\n成片文件：Windows11_SwitchV2_6min_秋实chasE_最终版.mp4（6:01，1080p）')
    open(p,'w',encoding='utf-8').write(s)
print('docs updated')
