#!/bin/bash
set -e
export PATH=/usr/bin:/c/msys64/usr/bin:$PATH
FF=/c/b/iff/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe
cd /c/Users/Administrator/Documents/deepseek-harness/default-workspace/switch-win/video
"$FF" -hide_banner -loglevel error -y -i videos/all.mp4 -i audio/mix.wav -vf "ass=subs.ass,fade=t=in:st=0:d=0.7,fade=t=out:st=358.35:d=2.6" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart Windows11_SwitchV2_6min_new.mp4
echo ENCODE_OK
ls -lh Windows11_SwitchV2_6min_new.mp4
