#!/usr/bin/env python3
"""
Procedural Documentary SFX Generator (NO background music) for BSNL Documentary.
Generates 48 kHz 16-bit stereo WAV stems synced to exact animation timecodes
and muxes them cleanly into the 1920x1080 H.264 MP4 files.
"""
import math
import random
import struct
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
DURATION = 10.0
N_SAMPLES = int(SR * DURATION)


class StereoBuffer:
    def __init__(self, n_samples: int):
        self.L = [0.0] * n_samples
        self.R = [0.0] * n_samples
        self.n = n_samples

    def add_mono(self, start_sec: float, samples, gain: float = 1.0, pan: float = 0.0):
        """pan in [-1.0 (left), +1.0 (right)]"""
        idx0 = int(round(start_sec * SR))
        gL = gain * math.cos((pan + 1.0) * math.pi / 4.0)
        gR = gain * math.sin((pan + 1.0) * math.pi / 4.0)
        for i, v in enumerate(samples):
            k = idx0 + i
            if 0 <= k < self.n:
                self.L[k] += v * gL
                self.R[k] += v * gR

    def save_wav(self, path: Path, target_peak: float = 0.82):
        path.parent.mkdir(parents=True, exist_ok=True)
        peak = max(max(abs(x) for x in self.L), max(abs(x) for x in self.R), 1e-6)
        scale = min(1.0, target_peak / peak) if peak > target_peak else 1.0
        raw = bytearray()
        for i in range(self.n):
            # Soft saturation limiter to preserve warmth and prevent digital clipping
            sL = math.tanh(self.L[i] * scale)
            sR = math.tanh(self.R[i] * scale)
            raw += struct.pack("<hh", int(sL * 32767), int(sR * 32767))
        with wave.open(str(path), "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(bytes(raw))


# --- Procedural Sound Primitives (Pure Documentary SFX, Zero Music) ---

def make_hum(dur: float, f0: float = 58.0, fade_in: float = 0.8, fade_out: float = 1.0):
    n = int(dur * SR)
    out = [0.0] * n
    for i in range(n):
        t = i / SR
        env = 1.0
        if t < fade_in:
            env *= t / fade_in
        if t > dur - fade_out:
            env *= max(0.0, (dur - t) / fade_out)
        # Subtle breathing LFO + warm electronic transformer hum
        lfo = 0.82 + 0.18 * math.sin(2 * math.pi * 0.35 * t)
        sig = (
            0.60 * math.sin(2 * math.pi * f0 * t)
            + 0.28 * math.sin(2 * math.pi * f0 * 2.0 * t + 0.4)
            + 0.10 * math.sin(2 * math.pi * f0 * 3.0 * t + 1.1)
        )
        out[i] = sig * env * lfo
    return out


def make_tick(freq: float = 1550.0, dur: float = 0.028):
    n = int(dur * SR)
    out = [0.0] * n
    rng = random.Random(42)
    for i in range(n):
        t = i / SR
        env = math.exp(-t * 165.0)
        click = math.sin(2 * math.pi * freq * t) + 0.45 * math.sin(2 * math.pi * freq * 2.1 * t)
        noise = (rng.random() * 2 - 1) * math.exp(-t * 380.0) * 0.35
        out[i] = (click * 0.7 + noise) * env
    return out


def make_digital_pulse(f_start: float = 740.0, f_end: float = 1180.0, dur: float = 0.24):
    n = int(dur * SR)
    out = [0.0] * n
    phase = 0.0
    for i in range(n):
        t = i / SR
        u = t / dur
        f = f_start + (f_end - f_start) * (1 - math.pow(1 - u, 3))
        phase += 2 * math.pi * f / SR
        env = math.sin(math.pi * min(1.0, t / 0.015)) if t < 0.015 else math.exp(-(t - 0.015) * 14.0)
        sig = 0.75 * math.sin(phase) + 0.25 * math.sin(phase * 2.0)
        out[i] = sig * env
    return out


def make_whoosh(dur: float = 0.85, f_low: float = 180.0, f_peak: float = 820.0, seed: int = 7):
    """Smooth filtered pink-noise air/3D transition whoosh."""
    n = int(dur * SR)
    out = [0.0] * n
    rng = random.Random(seed)
    b0 = b1 = b2 = 0.0
    lp = 0.0
    lp_prev = 0.0
    for i in range(n):
        t = i / SR
        u = t / dur
        # Pink-ish noise
        w = rng.random() * 2 - 1
        b0 = 0.99765 * b0 + w * 0.0990460
        b1 = 0.96300 * b1 + w * 0.2965164
        b2 = 0.57000 * b2 + w * 1.0526913
        pink = (b0 + b1 + b2 + w * 0.1848) * 0.22

        # Sweeping resonant low-pass + high-pass -> smooth band sweep
        sweep = math.sin(math.pi * u)
        fc = f_low + (f_peak - f_low) * (sweep ** 1.3)
        alpha = min(0.95, (2 * math.pi * fc) / (2 * math.pi * fc + SR))
        lp = lp + alpha * (pink - lp)
        # Mild high-pass to keep sub clean
        hp = lp - 0.92 * lp_prev
        lp_prev = lp

        env = math.sin(math.pi * u) ** 1.4
        out[i] = hp * env * 1.8
    return out


def make_cinematic_impact(dur: float = 1.45, f_start: float = 96.0, f_end: float = 34.0):
    """Deep documentary sub-bass impact + crisp low-mid transient."""
    n = int(dur * SR)
    out = [0.0] * n
    rng = random.Random(99)
    phase = 0.0
    lp = 0.0
    for i in range(n):
        t = i / SR
        f = f_end + (f_start - f_end) * math.exp(-t * 10.5)
        phase += 2 * math.pi * f / SR
        sub_env = min(1.0, t / 0.008) * math.exp(-t * 2.55)
        sub = math.sin(phase) * sub_env

        # Low-mid punch transient
        punch = math.sin(2 * math.pi * 140.0 * t) * math.exp(-t * 28.0) * 0.45

        # Filtered air thud
        w = rng.random() * 2 - 1
        lp = lp + 0.06 * (w - lp)
        air = lp * math.exp(-t * 11.0) * 0.55

        out[i] = sub * 0.95 + punch + air
    return out


def make_bass_swell(dur: float = 1.8, f0: float = 48.0):
    n = int(dur * SR)
    out = [0.0] * n
    for i in range(n):
        t = i / SR
        u = t / dur
        env = math.sin(math.pi * u) ** 1.25
        sig = 0.72 * math.sin(2 * math.pi * f0 * t) + 0.28 * math.sin(2 * math.pi * f0 * 1.5 * t)
        out[i] = sig * env
    return out


def make_freq_sweep(dur: float = 1.2, f_start: float = 320.0, f_end: float = 1240.0):
    n = int(dur * SR)
    out = [0.0] * n
    phase = 0.0
    for i in range(n):
        t = i / SR
        u = t / dur
        f = f_start + (f_end - f_start) * (u ** 1.4)
        phase += 2 * math.pi * f / SR
        env = (math.sin(math.pi * u) ** 1.3) * 0.5
        out[i] = (0.75 * math.sin(phase) + 0.25 * math.sin(phase * 1.5)) * env
    return out


def build_scene01_sfx(wav_path: Path):
    buf = StereoBuffer(N_SAMPLES)

    # 1. Telecom Tower low electronic hum (background texture, no music)
    buf.add_mono(0.0, make_hum(10.0, f0=58.0, fade_in=0.7, fade_out=1.1), gain=0.14, pan=0.0)

    # 2. Title & Status Pill UI reveals
    buf.add_mono(0.22, make_whoosh(0.65, 220, 720, seed=11), gain=0.20, pan=-0.25)
    buf.add_mono(0.65, make_digital_pulse(680, 980, 0.20), gain=0.10, pan=0.45)

    # 3. Left Metric Cards + Mechanical Counter Ticks (67,340 / 6.8+ / 15,500)
    tick = make_tick(1580.0, 0.024)
    for start, end, pan in [(1.45, 3.10, -0.45), (2.35, 3.90, -0.45), (3.25, 4.70, -0.45)]:
        buf.add_mono(start - 0.05, make_whoosh(0.45, 240, 680, seed=int(start * 10)), gain=0.16, pan=pan)
        buf.add_mono(start, make_digital_pulse(640, 920, 0.18), gain=0.12, pan=pan)
        t_cur = start + 0.08
        while t_cur < end:
            buf.add_mono(t_cur, tick, gain=0.09, pan=pan)
            t_cur += 0.075

    # 4. Optical Fiber Network Connection Pulses & Data Transmission
    for idx, t_net in enumerate([2.20, 2.52, 2.84, 3.16]):
        buf.add_mono(t_net, make_digital_pulse(820 + idx * 65, 1320 + idx * 70, 0.24), gain=0.14, pan=(-0.2 + idx * 0.15))

    # 5. Act I -> Act II 3D Camera Orbit Whoosh
    buf.add_mono(3.65, make_whoosh(1.05, 160, 780, seed=21), gain=0.34, pan=0.0)

    # 6. Swadeshi 4G Rollout Card + Installed vs ON-Air Final Reveal Bass
    buf.add_mono(5.20, make_whoosh(0.60, 220, 820, seed=33), gain=0.22, pan=0.45)
    buf.add_mono(5.55, make_freq_sweep(1.5, 360, 1080), gain=0.12, pan=0.45)
    t_cur = 5.75
    while t_cur < 8.10:
        buf.add_mono(t_cur, tick, gain=0.08, pan=0.45)
        t_cur += 0.085
    buf.add_mono(7.25, make_whoosh(0.95, 170, 640, seed=44), gain=0.22, pan=0.0)
    buf.add_mono(7.80, make_bass_swell(1.85, f0=46.0), gain=0.36, pan=0.0)
    buf.add_mono(8.20, make_digital_pulse(880, 1320, 0.28), gain=0.14, pan=0.45)

    buf.save_wav(wav_path)


def build_scene02_sfx(wav_path: Path):
    buf = StereoBuffer(N_SAMPLES)

    # 1. Subtle studio room tone (ultra-clean low bed, no music)
    buf.add_mono(0.0, make_hum(10.0, f0=52.0, fade_in=0.6, fade_out=1.0), gain=0.07, pan=0.0)

    # 2. Header & Chart Panel Reveal + Gridline Precision Ticks
    buf.add_mono(0.15, make_whoosh(0.65, 210, 740, seed=51), gain=0.20, pan=-0.2)
    tick = make_tick(1480.0, 0.024)
    for gt in [0.60, 0.78, 0.96, 1.14, 1.32]:
        buf.add_mono(gt, tick, gain=0.08, pan=-0.2)
    buf.add_mono(1.22, make_digital_pulse(600, 820, 0.18), gain=0.11, pan=-0.35)

    # 3. Bar 1 (FY 2018-19: ₹14,904 Cr) Rise + Mechanical Counter
    buf.add_mono(1.78, make_whoosh(0.75, 180, 640, seed=61), gain=0.24, pan=-0.30)
    t_cur = 1.88
    while t_cur < 3.45:
        buf.add_mono(t_cur, tick, gain=0.11, pan=-0.30)
        t_cur += 0.068
    buf.add_mono(3.52, make_cinematic_impact(0.65, f_start=82.0, f_end=42.0), gain=0.26, pan=-0.30)

    # 4. Bar 2 (FY 2019-20: ₹15,500 Cr PEAK LOSS) Rise + Deep Cinematic Impact
    buf.add_mono(2.88, make_freq_sweep(1.55, 240, 760), gain=0.14, pan=0.05)
    t_cur = 2.98
    while t_cur < 4.45:
        buf.add_mono(t_cur, tick, gain=0.12, pan=0.05)
        t_cur += 0.062
    # Deep Cinematic Impact right as Peak Annual Loss badge pops at 4.5s!
    buf.add_mono(4.46, make_cinematic_impact(1.45, f_start=98.0, f_end=34.0), gain=0.68, pan=0.0)
    buf.add_mono(4.48, make_digital_pulse(520, 390, 0.28), gain=0.14, pan=0.05)

    # 5. Threshold Comparison & +₹596 Cr Delta Lock-in (4.95s)
    buf.add_mono(4.95, make_digital_pulse(860, 1280, 0.22), gain=0.15, pan=0.22)

    # 6. Right Analytical Context Cards (5.2s, 6.0s, 6.8s)
    for pan, st, sd in [(0.48, 5.20, 71), (0.48, 6.00, 72), (0.48, 6.80, 73)]:
        buf.add_mono(st, make_whoosh(0.45, 240, 720, seed=sd), gain=0.18, pan=pan)
    t_cur = 5.45
    while t_cur < 6.65:
        buf.add_mono(t_cur, tick, gain=0.09, pan=0.48)
        t_cur += 0.075

    # 7. Sparkline Draw (7.3s - 9.0s) & Final Deep Bass Resolve
    buf.add_mono(7.30, make_freq_sweep(1.55, 340, 1140), gain=0.13, pan=0.48)
    for dt in [7.35, 7.62, 7.90, 8.18, 8.46, 8.74, 8.98]:
        buf.add_mono(dt, make_tick(1720.0, 0.020), gain=0.09, pan=0.48)
    buf.add_mono(8.75, make_bass_swell(1.25, f0=44.0), gain=0.34, pan=0.0)

    buf.save_wav(wav_path)


def mux_audio(video_path: Path, wav_path: Path):
    tmp_out = video_path.with_name(video_path.stem + "_muxed.mp4")
    cmd = [
        "ffmpeg", "-y",
        "-i", str(video_path),
        "-i", str(wav_path),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-ac", "2",
        "-shortest",
        "-movflags", "+faststart",
        str(tmp_out),
    ]
    subprocess.run(cmd, check=True)
    tmp_out.replace(video_path)
    print(f"Muxed SFX -> {video_path} ({video_path.stat().st_size / (1024*1024):.2f} MB)")


if __name__ == "__main__":
    sfx_dir = ROOT / "assets" / "sfx"
    wav1 = sfx_dir / "01_BSNL_Infrastructure_3D_sfx.wav"
    wav2 = sfx_dir / "02_BSNL_Loss_Surge_Chart_sfx.wav"

    print("Generating Scene 01 SFX stem...")
    build_scene01_sfx(wav1)
    print("Generating Scene 02 SFX stem...")
    build_scene02_sfx(wav2)

    mux_audio(ROOT / "outputs" / "01_BSNL_Infrastructure_3D.mp4", wav1)
    mux_audio(ROOT / "outputs" / "02_BSNL_Loss_Surge_Chart.mp4", wav2)
