import sys, asyncio
sys.path.insert(0, r'C:\b\pylibs')
import edge_tts
async def main():
    for voice in ['zh-CN-YunxiNeural','zh-CN-YunjianNeural','zh-CN-XiaoxiaoNeural']:
        try:
            out = r'C:\b\refvid\tts_test_' + voice + '.mp3'
            c = edge_tts.Communicate('这是一台 Switch V2。现在它跑的是完整版 Windows 11 ARM64，GPU 硬件加速、CPU 2.6GHz、风扇可控、Joy-Con 插上就能用。', voice, rate='+8%')
            await c.save(out)
            import os
            print(voice, 'OK', os.path.getsize(out))
        except Exception as e:
            print(voice, 'FAIL', type(e).__name__, str(e)[:160])
asyncio.run(main())
