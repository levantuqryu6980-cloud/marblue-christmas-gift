"""Generate a short original Christmas/birthday instrumental for the gift page."""
import math
import os
import subprocess
import wave

import numpy as np

SR = 44100
BPM = 96
BEAT = 60.0 / BPM
BARS = 16
DURATION = BARS * 4 * BEAT
N = int(SR * DURATION)
left = np.zeros(N, dtype=np.float64)
right = np.zeros(N, dtype=np.float64)


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12.0)


def add(buf, start, samples, gain=1.0):
    i = int(start * SR)
    j = min(N, i + len(samples))
    if i >= N or j <= i:
        return
    buf[i:j] += samples[: j - i] * gain


def bell(midi, dur, amp=0.22):
    f = hz(midi)
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 3.1) * (1 - np.exp(-t * 90))
    s = (
        np.sin(2 * np.pi * f * t)
        + 0.42 * np.sin(2 * np.pi * 2 * f * t)
        + 0.18 * np.sin(2 * np.pi * 3.01 * f * t)
    )
    return s * env * amp


def pad(chord, dur, amp=0.045):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(1, t / 0.45) * np.minimum(1, (dur - t) / 0.6)
    env = np.clip(env, 0, 1)
    s = np.zeros_like(t)
    for m in chord:
        f = hz(m - 12)
        s += np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 1.004 * t)
    return s * env * amp / len(chord)


def bass(midi, dur, amp=0.12):
    f = hz(midi - 24)
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 6.5) * (1 - np.exp(-t * 120))
    return (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(2 * np.pi * 2 * f * t)) * env * amp


def shaker(dur, amp=0.012):
    t = np.arange(int(SR * dur)) / SR
    rng = np.random.default_rng(int(t[0] * SR * 13) if len(t) else 0)
    noise = rng.standard_normal(len(t))
    env = np.exp(-t * 55)
    return noise * env * amp


CHORDS = [
    [60, 64, 67], [59, 62, 67], [57, 60, 64], [53, 57, 60],
    [60, 64, 67], [59, 62, 67], [53, 57, 60], [59, 62, 67],
    [60, 64, 67], [59, 62, 67], [57, 60, 64], [53, 57, 60],
    [50, 53, 57], [59, 62, 67], [60, 64, 67], [60, 64, 67],
]

# Eight eighth-note slots per bar; None = rest. An original, simple singable tune.
MELODY = [
    [72, None, 76, 79, None, 76, 72, None],
    [74, None, 71, 74, 76, None, 71, None],
    [76, None, 72, 76, 79, None, 76, None],
    [77, None, 72, 77, 76, None, 72, None],
    [72, 76, 79, None, 84, None, 79, None],
    [83, None, 79, 76, 74, None, 71, None],
    [77, None, 76, 72, 69, None, 72, None],
    [74, None, 79, 74, 71, None, 67, None],
    [72, None, 76, 79, None, 76, 72, None],
    [74, None, 71, 74, 76, None, 79, None],
    [81, None, 79, 76, 72, None, 76, None],
    [77, None, 76, 72, 77, None, 72, None],
    [74, None, 77, 81, None, 77, 74, None],
    [79, None, 74, 71, 74, None, 79, None],
    [72, None, 76, 79, None, 84, None, 79],
    [76, None, 72, None, 60, None, None, None],
]

step = BEAT / 2
for bar, chord in enumerate(CHORDS):
    start = bar * 4 * BEAT
    add(left, start, pad(chord, 4 * BEAT), 1.0)
    add(right, start + 0.012, pad(chord, 4 * BEAT), 0.9)
    for b in range(4):
        add(left, start + b * BEAT, bass(chord[0], 0.34), 1.0)
        add(right, start + b * BEAT + 0.01, bass(chord[0], 0.34), 0.9)
        add(left, start + b * BEAT + step, shaker(0.07), 1.0)
        add(right, start + b * BEAT + step + 0.008, shaker(0.07), 0.8)
    for s, note in enumerate(MELODY[bar]):
        if note is None:
            continue
        t0 = start + s * step
        b = bell(note, min(0.62, step * 1.9), 0.26)
        add(left, t0, b, 1.0)
        add(right, t0 + 0.009, b, 0.86)

# Light stereo echo tails.
def delay(buf, seconds, amount):
    d = np.zeros_like(buf)
    k = int(seconds * SR)
    d[k:] = buf[:-k] * amount
    return d

left = left + delay(left, 0.13, 0.16) + delay(left, 0.29, 0.09)
right = right + delay(right, 0.11, 0.16) + delay(right, 0.31, 0.09)

peak = max(np.max(np.abs(left)), np.max(np.abs(right)))
left = left / peak * 0.86
right = right / peak * 0.86

stereo = np.stack([left, right], axis=1)
pcm = np.clip(stereo * 32767, -32768, 32767).astype(np.int16)

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
wav_path = os.path.join(base, "assets", "marblue_gift.wav")
mp3_path = os.path.join(base, "assets", "marblue_gift.mp3")
with wave.open(wav_path, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())

subprocess.run(
    ["ffmpeg", "-y", "-loglevel", "error", "-i", wav_path, "-codec:a", "libmp3lame", "-q:a", "4", mp3_path],
    check=True,
)
os.remove(wav_path)
print(f"generated {mp3_path} ({os.path.getsize(mp3_path) / 1024:.0f} KB, {DURATION:.1f}s)")
