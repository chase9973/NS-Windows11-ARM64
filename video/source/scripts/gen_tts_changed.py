import sys, os, json, asyncio, subprocess, wave
sys.path.insert(0, r'C:\b\pylibs')
import edge_tts
BASE = r'C:\Users\Administrator\Documents\deepseek-harness\default-workspace\switch-win\video'
FF = r'C:\b\iff\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe'
data = json.load(open(os.path.join(BASE, 'scripts', 'narration.json'), encoding='utf-8'))
durs = json.load(open(os.path.join(BASE, 'audio', 'durations.json')))
changed = ['hook', 'cpu', 'cpu_verify']
voice = data['voice']; rate = data['rate']
async def synth(seg):
    mp3 = os.path.join(BASE, 'audio', seg['id'] + '.mp3')
    wav = os.path.join(BASE, 'audio', seg['id'] + '.wav')
    c = edge_tts.Communicate(seg['text'], voice, rate=rate)
    await c.save(mp3)
    subprocess.run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', mp3, '-ar', '48000', '-ac', '2', wav], check=True)
    with wave.open(wav, 'rb') as w:
        return w.getnframes() / w.getframerate()
async def main():
    for seg in data['segments']:
        if seg['id'] in changed:
            d = await synth(seg); durs[seg['id']] = d; print('changed', seg['id'], round(d, 2), flush=True)
    json.dump(durs, open(os.path.join(BASE, 'audio', 'durations.json'), 'w'), indent=2)
    print('TOTAL_AUDIO', round(sum(durs.values()), 2))
asyncio.run(main())
