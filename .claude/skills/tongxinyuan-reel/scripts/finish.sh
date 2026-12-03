#!/usr/bin/env bash
# 成品後製：渲染原速 → 加速 → 人聲標準化 → 混背景輕音樂 → output/<專案名>.mp4
# 用法：bash .claude/skills/tongxinyuan-reel/scripts/finish.sh projects/<專案名> [速度，預設 1.3] [音樂音量，預設 0.11]
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$1"
NAME="$(basename "$PWD")"
SPEED="${2:-1.3}"
MUSIC_VOL="${3:-0.11}"
export HYPERFRAMES_SKIP_SKILLS=1
[ -n "${HYPERFRAMES_BROWSER_PATH:-}" ] || { [ -x /opt/pw-browsers/chromium ] && export HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium || true; }
mkdir -p output
(cd composition && npx -y hyperframes@0.9.19 render --output ../output/render-1x.mp4 --fps 30 --quality high)
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 output/render-1x.mp4)
FINAL_V=$(python3 -c "print(round($DUR/$SPEED, 2))")
# 背景音樂：inputs/bgm.wav（使用者有授權的音樂也放這個檔名）；沒有就用原創合成的
[ -f inputs/bgm.wav ] || python3 "$HERE/bgm.py" inputs/bgm.wav "$(python3 -c "print($FINAL_V + 0.5)")"
# 1) 人聲單獨處理：loudnorm 會吃掉最後約 3 秒，所以先補 4 秒靜音再標準化
ffmpeg -v error -y -i output/render-1x.mp4 -vn -af "atempo=$SPEED,apad=pad_dur=4,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -ar 48000 output/voice-fast.wav
# 2) 畫面加速、混音、裁成影片長度
ffmpeg -v error -y -i output/render-1x.mp4 -i output/voice-fast.wav -i inputs/bgm.wav -filter_complex \
  "[0:v]setpts=PTS/$SPEED,fps=30[v];[2:a]aresample=48000,volume=$MUSIC_VOL[m];[1:a][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89,atrim=0:$FINAL_V[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$FINAL_V" \
  "output/$NAME.mp4"
rm -f output/voice-fast.wav output/render-1x.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 "output/$NAME.mp4"
echo "完成：$1/output/$NAME.mp4（影片與聲音長度要一樣）"
