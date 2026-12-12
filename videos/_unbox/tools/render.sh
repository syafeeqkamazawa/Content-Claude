#!/bin/bash
# Final render of a Roborock project: HyperFrames 1080x1920@60 -> lanczos 1440x2560, light sharpen (cas 0.2),
# saturation +6 %, H.264 ~20 Mbps, silent stereo AAC track (owner adds his own music). Usage: render.sh <project dir> [draft]
set -e
P=$(cd "$1" && pwd); N=$(basename "$P"); mkdir -p "$P/renders"
cd "$P"
if [ "$2" = draft ]; then
  npx --yes hyperframes@0.8.149 render -q draft --fps 30 -o renders/$N-draft.mp4 2>&1 | grep -E "rendered|rror" ; exit 0
fi
npx --yes hyperframes@0.8.149 render -q delivery --fps 60 -o renders/$N-master.mp4 2>&1 | grep -E "rendered|rror"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 renders/$N-master.mp4)
ffmpeg -nostdin -v error -y -i renders/$N-master.mp4 -f lavfi -t "$D" -i anullsrc=r=48000:cl=stereo \
  -map 0:v -map 1:a -vf "scale=1440:2560:flags=lanczos,cas=0.2,eq=saturation=1.06,format=yuv420p" -r 60 \
  -c:v libx264 -preset slow -b:v 20M -maxrate 24M -bufsize 40M -profile:v high -c:a aac -b:a 128k -shortest -movflags +faststart renders/$N.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of compact renders/$N.mp4
