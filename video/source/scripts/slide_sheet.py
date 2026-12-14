from PIL import Image
import os
base=r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video\slides'
order=['cold_open','title_hook','gpu_results','sys_results','cpu_results','fan_results','joycon_results','before','section1_outro','boot_chain','why_black','gpu_stack','permit','gpio_fix','joycon_fix','fan_fix','cpu_verify','contrib','thanks_upstream','thanks_tools','disclaimer','roadmap','end']
tw,th=480,270
for part,names in [('a',order[:12]),('b',order[12:])]:
    cols=3; rows=(len(names)+cols-1)//cols
    sheet=Image.new('RGB',(cols*tw,rows*th),(10,10,10))
    for i,n in enumerate(names):
        im=Image.open(os.path.join(base,n+'.png')).convert('RGB').resize((tw,th),Image.LANCZOS)
        sheet.paste(im,((i%cols)*tw,(i//cols)*th))
    sheet.save(r'C:\b\refvid\slides_'+part+'.jpg',quality=88)
print('ok')
