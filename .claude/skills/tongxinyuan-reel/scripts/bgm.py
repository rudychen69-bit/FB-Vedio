# 原創輕音樂：溫暖的鋼琴分解和弦＋柔和鋪底，C 大調，90 BPM
import numpy as np, wave, sys
SR = 44100
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 50.0
out = sys.argv[1]
bpm = 90; beat = 60 / bpm
N = int(SR * DUR); mix = np.zeros(N)

def midi(m): return 440 * 2 ** ((m - 69) / 12)

def piano(f, t0, dur, vel):
    n = int(SR * dur); t = np.arange(n) / SR
    env = np.exp(-t * 3.2) * (1 - np.exp(-t * 200))
    tone = (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*2) + 0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t*4))
    s = int(SR * t0); e = min(N, s + n)
    if s < N: mix[s:e] += vel * (env * tone)[: e - s]

def pad(freqs, t0, dur, vel):
    n = int(SR * dur); t = np.arange(n) / SR
    env = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)
    tone = sum(np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*f*1.003*t) for f in freqs) / len(freqs)
    s = int(SR * t0); e = min(N, s + n)
    if s < N: mix[s:e] += vel * (env * tone)[: e - s]

# C - Am - F - G（每個和弦 2 小節）
chords = [[48, 60, 64, 67, 72], [45, 57, 60, 64, 69], [41, 53, 57, 60, 65], [43, 55, 59, 62, 67]]
melody_pat = [0, 2, 3, 4, 3, 2, 1, 2]   # 分解和弦的順序
bar = 4 * beat; t = 0.0; ci = 0
while t < DUR:
    ch = chords[ci % 4]
    pad([midi(m) for m in ch[1:4]], t, 2 * bar, 0.05)
    piano(midi(ch[0]), t, 2 * bar, 0.16)
    for b in range(2):
        for k, idx in enumerate(melody_pat):
            piano(midi(ch[1 + idx % 4] + (12 if idx == 4 else 0)), t + b * bar + k * beat / 2, 1.6, 0.10)
    t += 2 * bar; ci += 1

# 輕微殘響
d = int(SR * 0.23); rev = mix.copy()
for k in range(1, 5): rev[d*k:] += mix[:-d*k] * (0.35 ** k)
mix = rev
fade = int(SR * 1.5); mix[:fade] *= np.linspace(0, 1, fade); mix[-int(SR*2.5):] *= np.linspace(1, 0, int(SR*2.5))
mix = mix / np.max(np.abs(mix)) * 0.8
pcm = (mix * 32767).astype(np.int16)
st = np.repeat(pcm[:, None], 2, axis=1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print("ok", out, DUR)
