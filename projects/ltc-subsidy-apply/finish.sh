#!/usr/bin/env bash
# 成品後製：渲染原速 → 加速 1.3 倍 → 加背景輕音樂
# 用法：bash projects/ltc-subsidy-apply/finish.sh
set -euo pipefail
cd "$(dirname "$0")"
SPEED=1.3
MUSIC_VOL=0.11   # 背景音樂音量（人聲會先標準化）
export HYPERFRAMES_SKIP_SKILLS=1
(cd composition && npx -y hyperframes@0.9.19 render --output ../output/render-1x.mp4 --fps 30 --quality high)
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 output/render-1x.mp4)
FINAL=$(python3 -c "print(round($DUR/$SPEED + 0.2, 2))")
[ -f inputs/bgm.wav ] || python3 bgm.py inputs/bgm.wav "$FINAL"   # 原創合成音樂；換成自己有授權的音樂就放 inputs/bgm.wav
ffmpeg -v error -y -i output/render-1x.mp4 -i inputs/bgm.wav -filter_complex \
  "[0:v]setpts=PTS/$SPEED,fps=30[v];[0:a]atempo=$SPEED,loudnorm=I=-16:TP=-1.5:LRA=11[voice];[1:a]volume=$MUSIC_VOL[m];[voice][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart \
  output/ltc-subsidy-apply.mp4
rm -f output/render-1x.mp4
echo "完成：output/ltc-subsidy-apply.mp4"
