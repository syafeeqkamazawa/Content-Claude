#!/bin/bash
# Per clip: contact sheet, 16 kHz wav, VAD, word list. Waits for dl.sh to finish each file.
cd "$(dirname "$0")/.."
for n in 20261212_112101 20261212_112132 tikdl 20261211_111145 20261211_110737 20261210_170205 20261212_181902 20261211_112215 20261211_110237; do
  while ! grep -q "^$n.mp4 " dl.log; do sleep 20; done
  [ -s .media/wl-$n.txt ] && continue
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 src/$n.mp4 < /dev/null); st=$(python3 -c "print(max(1.5,$d/40))")
  echo "$n $d" >> .media/dur.txt
  ffmpeg -nostdin -v error -y -i src/$n.mp4 -vf "fps=1/$st,scale=-2:240,drawtext=text='%{pts\:flt}':x=3:y=3:fontsize=16:fontcolor=yellow:box=1:boxcolor=black,tile=10x4" -frames:v 1 .media/cs-$n.jpg
  ffmpeg -nostdin -v error -y -i src/$n.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le .media/$n.wav
  python3 tools/vad.py .media/$n.wav 350 > .media/vad-$n.txt < /dev/null
  python3 tools/wl.py .media/$n.wav "Roborock F25 RT Gen 2, unboxing, vacuum, mop, beg kuning." > .media/wl-$n.txt 2> .media/wl-$n.err < /dev/null
  [ -s .media/wl-$n.txt ] || echo "#empty" > .media/wl-$n.txt
  echo "$n" >> .media/proc.log
done
echo PROC-DONE >> .media/proc.log
