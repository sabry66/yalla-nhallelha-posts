import numpy as np, json, subprocess, sys
SR = 44100
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
EP = sys.argv[1]; VF = sys.argv[2]
tl = json.load(open(D + f'tl{EP}.json')); DUR = tl['DUR']
N = int(DUR * SR)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', VF, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
voice = np.zeros(N, np.float32); v = np.frombuffer(raw, np.float32)[:N]; voice[:len(v)] = v
t = np.arange(N) / SR
rng = np.random.default_rng(7)

def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.
    # vectorized one-pole via lfilter-like scan
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x).astype(np.float32)

def note(f): return 440 * 2 ** ((f - 69) / 12)
# --- pad ---
chords = [[45, 57, 60, 64], [41, 53, 57, 60], [38, 50, 53, 57], [40, 52, 56, 59]]  # Am F Dm E
pad = np.zeros(N, np.float32); L = 4.0
for ci in range(int(DUR / L) + 1):
    ch = chords[ci % 4]; a0 = int(ci * L * SR); a1 = min(N, int((ci + 1) * L * SR + 0.6 * SR))
    if a0 >= N: break
    tt = np.arange(a1 - a0) / SR
    env = np.minimum(1, tt / 0.8) * np.minimum(1, np.maximum(0, (a1 - a0) / SR - tt) / 0.8)
    seg = np.zeros(a1 - a0, np.float32)
    for m in ch:
        for det in (-0.12, 0.12):
            f = note(m) * 2 ** (det / 12)
            seg += (2 * ((tt * f) % 1) - 1) * 0.5
    pad[a0:a1] += seg * env / 8
pad = lp(lp(pad, 900), 1400)
# low pulse (heartbeat-ish) during mystery
pulse = np.zeros(N, np.float32)
bt = 60 / 92
for k in range(int(DUR / bt)):
    s = k * bt
    if s > tl['sol']: break  # until solution
    for off, amp in ((0, 1), (0.16, 0.6)):
        a0 = int((s + off) * SR); n = int(0.25 * SR)
        if a0 + n >= N: continue
        tt = np.arange(n) / SR
        pulse[a0:a0 + n] += amp * np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 18)
# tick (clock) during suspects
tick = np.zeros(N, np.float32)
for k in range(int(tl['tick'][0] / 0.5), int(tl['tick'][1] / 0.5)):
    a0 = int(k * 0.5 * SR); n = int(0.03 * SR)
    tick[a0:a0 + n] += rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 160) * (0.5 if k % 2 else 0.3)
tick = tick - lp(tick, 2500)
music = pad * 0.55 + pulse * 0.35 + tick * 0.18
# fade out music at very end, slight lift in outro
music *= np.clip((DUR - t) / 1.2, 0, 1)
# ducking
env = np.abs(voice); env = lp(env, 6); env = env / (env.max() + 1e-9)
duck = 1 - 0.55 * np.clip(env * 6, 0, 1)
music = music * duck * 0.24

# --- sfx ---
sfx = np.zeros(N, np.float32)
def add(x, at, g):
    a0 = int(at * SR); n = min(len(x), N - a0)
    if n > 0 and a0 >= 0: sfx[a0:a0 + n] += x[:n] * g
def whoosh(d=0.45):
    n = int(d * SR); x = rng.normal(0, 1, n).astype(np.float32)
    tt = np.arange(n) / n
    y = lp(x, 600) * 0.6 + (x - lp(x, 3000)) * 0.25
    return y * np.sin(np.pi * tt) ** 2
def thump():
    n = int(0.5 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * (70 + 40 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 9) + rng.normal(0, .3, n) * np.exp(-tt * 60)).astype(np.float32)
def ding(f=880):
    n = int(0.9 * SR); tt = np.arange(n) / SR
    return ((np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.5 * tt)) * np.exp(-tt * 5) * np.minimum(1, tt / 0.005)).astype(np.float32)
def riser(d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR
    f = 200 + 900 * (tt / d) ** 2
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * (tt / d) ** 2 * 0.6).astype(np.float32)
add(thump(), 0.0, 0.9)
for s in tl['SC'][1:-1]: add(whoosh(), s - 0.2, 0.5)
for b in tl['bt']: add(thump(), b, 0.7); add(ding(1320), b + 0.05, 0.12)
add(riser(1.0), tl['clue'] - 1.0, 0.25)
add(thump(), tl['tag'], 0.6)
for k, x in enumerate(tl['res']): add(ding([880, 1175, 990, 660][k % 4]), x, 0.27)
mix = voice + music + sfx * 0.55
mix /= max(1.0, np.abs(mix).max() / 0.93)
st = np.stack([mix, mix], 1).astype(np.float32)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', D + f'mix{EP}.wav'], input=st.tobytes())
print('ok', DUR)
