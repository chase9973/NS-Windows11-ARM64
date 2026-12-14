import sys, os, json, asyncio, subprocess, wave
sys.path.insert(0, r'C:\b\pylibs')
import edge_tts
BASE = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
FF = r'C:\b\iff\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
data = json.load(open(os.path.join(BASE, 'scripts', 'narration.json'), encoding='utf-8'))
voice = data['voice']; rate = data['rate']
os.makedirs(os.path.join(BASE, 'audio'), exist_ok=True)
async def synth(seg):
    mp3 = os.path.join(BASE, 'audio', seg['id'] + '.mp3')
    wav = os.path.join(BASE, 'audio', seg['id'] + '.wav')
    for attempt in range(3):
        try:
            c = edge_tts.Communicate(seg['text'], voice, rate=rate)
            await c.save(mp3)
            break
        except Exception as e:
            if attempt == 2: raise
            await asyncio.sleep(1.5)
    subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', mp3, '-ar', '48000', '-ac', '2', wav], check=True)
    with wave.open(wav, 'rb') as w:
        dur = w.getnframes() / w.getframerate()
    print(seg['id'], round(dur, 2))
    return dur
async def main():
    durs = {}
    for seg in data['segments']:
        durs[seg['id']] = await synth(seg)
    json.dump(durs, open(os.path.join(BASE, 'audio', 'durations.json'), 'w'), indent=2)
    print('TOTAL_AUDIO', round(sum(durs.values()), 2), 'count', len(durs))
asyncio.run(main())
