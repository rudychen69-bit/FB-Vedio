#!/usr/bin/env python3
"""剪掉錄音頭尾的空白（使用者同意剪才用）。

用法：python3 trim-silence.py <專案資料夾>
  讀 inputs/voice.m4a → 原檔改名 inputs/old/voice-raw.m4a → 輸出剪好的 inputs/voice.m4a
  開頭留 0.5 秒、結尾留 0.6 秒，並加極短的淡入淡出避免爆音。
剪完要重跑 transcribe.py（時間點會變）。
"""
import re, subprocess, sys
from pathlib import Path

proj = Path(sys.argv[1])
src = proj / "inputs" / "voice.m4a"
old = proj / "inputs" / "old"; old.mkdir(parents=True, exist_ok=True)
raw = old / "voice-raw.m4a"
if not raw.exists():
    src.rename(raw)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(raw)]).decode())
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "silencedetect=noise=-42dB:d=0.4", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
a, b = 0.0, dur
if starts and starts[0] < 0.4 and ends:
    a = max(0.0, ends[0] - 0.5)
if starts and (len(ends) < len(starts) or ends[-1] >= dur - 0.05):
    b = min(dur, starts[-1] + 0.6)
length = b - a
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-to", f"{b:.2f}", "-i", str(raw),
                       "-af", f"afade=t=in:st=0:d=0.05,afade=t=out:st={length-0.3:.2f}:d=0.3",
                       "-c:a", "aac", "-b:a", "192k", str(src)])
print(f"原長 {dur:.2f} 秒 → 剪掉開頭 {a:.2f} 秒、結尾 {dur-b:.2f} 秒 → 新長 {length:.2f} 秒：{src}")
