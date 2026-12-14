import json, subprocess, os
BASE=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
tl=json.load(open(os.path.join(BASE,'timeline.json'),encoding='utf-8'))
for s in tl['segments']:
    if s['id'] in ('cold_open','hook','cpu','cpu_verify','author','cta'):
        print(s['id'], round(s['start'],1), round(s['dur'],1), s.get('text','')[:50])
