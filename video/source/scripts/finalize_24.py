import os, shutil, hashlib
V=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
old=os.path.join(V,'Windows11_SwitchV2_6min_秋实chasE_最终版.mp4')
olddst=r'C:\b\video-old\Windows11_SwitchV2_6min_OLD_2.6_2116.mp4'
os.makedirs(os.path.dirname(olddst),exist_ok=True)
if os.path.exists(old):
    shutil.move(old,olddst); print('moved old')
new=os.path.join(V,'Windows11_SwitchV2_6min.mp4')
final=os.path.join(V,'Windows11_SwitchV2_6min_秋实chasE_最终版_2.4GHz.mp4')
if os.path.exists(new):
    shutil.move(new,final)
h=hashlib.sha256(open(final,'rb').read()).hexdigest()
print('FINAL',os.path.getsize(final),h)
# docs
for name in ['发布文案.md','README.md']:
    p=os.path.join(V,name); s=open(p,encoding='utf-8').read()
    s=s.replace('2.6GHz','2.4GHz').replace('2592MHz','2400MHz').replace('2592','2400')
    s=s.replace('2.4GHz 参数与三层验证','2.4GHz 参数与三层验证')
    s=s.replace('Windows11_SwitchV2_6min_秋实chasE_最终版.mp4','Windows11_SwitchV2_6min_秋实chasE_最终版_2.4GHz.mp4')
    s=s.replace('47911e1baeffc45979dced30ab3e4d9d2b7b44569b1359127c41b0d5195e3e5c',h)
    if name=='README.md' and '2.4GHz 为稳定档' not in s:
        s=s.replace('2.4GHz 是在 1.78 / 2.4 / 2.6 三个 loader 都验证过的基础上保留的最终档位；散热和稳定性因机器而异。若遇到蓝屏/不稳定，可以先退回 2.4GHz 或排查 GPU/驱动。','最终档位为 2.4GHz：1.78 / 2.4 / 2.6 三个 loader 都验证过；2.6GHz 在 GPU 同时开启时高负载不稳定，2.4GHz + GPU 经压力和日常验证稳定。')
    open(p,'w',encoding='utf-8').write(s)
    print('updated',name)
# storyboard quick replace
p=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\视频脚本与分镜.md'
s=open(p,encoding='utf-8').read().replace('2.6GHz','2.4GHz').replace('2592','2400')
open(p,'w',encoding='utf-8').write(s)
print('updated storyboard')
