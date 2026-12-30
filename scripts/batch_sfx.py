#!/usr/bin/env python3
"""
Reusable profile-driven procedural documentary SFX generator & MP4 muxer (NO music).
Supports all 41 BSNL documentary assets across arbitrary durations.
"""
import argparse
import subprocess
from pathlib import Path
from generate_sfx import (
    SR, StereoBuffer, make_hum, make_tick, make_digital_pulse,
    make_whoosh, make_cinematic_impact, make_bass_swell, make_freq_sweep,
)

ROOT = Path(__file__).resolve().parent.parent


def generate_profile_sfx(profile: str, duration: float, wav_path: Path, cues: list[float] | None = None):
    n_samples = int(round(SR * duration))
    buf = StereoBuffer(n_samples)
    tick = make_tick(1560.0, 0.024)

    # Subtle room/telecom hum bed (no music)
    hum_gain = 0.12 if profile in ("map_reveal", "tech_flow", "spectrum") else 0.07
    buf.add_mono(0.0, make_hum(duration, f0=56.0, fade_in=0.6, fade_out=1.0), gain=hum_gain, pan=0.0)

    if profile == "map_reveal":
        buf.add_mono(0.15, make_digital_pulse(520, 880, 0.28), gain=0.15, pan=0.0)
        buf.add_mono(0.95, make_whoosh(0.85, 180, 740, seed=101), gain=0.22, pan=0.1)
        for i, t_n in enumerate([2.3, 2.7, 3.1, 3.5, 4.0, 4.6, 5.2]):
            if t_n < duration - 0.5:
                buf.add_mono(t_n, make_digital_pulse(780 + i * 40, 1220 + i * 35, 0.20), gain=0.11, pan=(-0.3 + (i % 4) * 0.2))
        buf.add_mono(max(0.5, duration - 2.4), make_bass_swell(1.8, f0=46.0), gain=0.28, pan=0.0)

    elif profile == "modules":
        buf.add_mono(0.20, make_whoosh(0.55, 220, 700, seed=102), gain=0.18, pan=0.0)
        buf.add_mono(0.70, make_digital_pulse(680, 980, 0.22), gain=0.14, pan=0.0)
        for idx, t_m in enumerate(cues or [1.9, 2.8, 3.7, 4.6]):
            if t_m < duration - 0.4:
                pan = -0.42 if idx % 2 == 0 else 0.42
                buf.add_mono(t_m, make_whoosh(0.45, 240, 720, seed=110 + idx), gain=0.18, pan=pan)
                buf.add_mono(t_m + 0.15, make_digital_pulse(760 + idx * 50, 1140 + idx * 50, 0.20), gain=0.12, pan=pan)
        buf.add_mono(max(0.5, duration - 1.8), make_bass_swell(1.5, f0=46.0), gain=0.26, pan=0.0)

    elif profile == "split_wave":
        buf.add_mono(0.40, make_whoosh(0.65, 200, 760, seed=103), gain=0.22, pan=0.0)
        buf.add_mono(0.95, make_digital_pulse(640, 920, 0.22), gain=0.13, pan=-0.45)
        buf.add_mono(2.35, make_digital_pulse(820, 1320, 0.26), gain=0.15, pan=0.45)
        buf.add_mono(3.10, make_cinematic_impact(0.75, 86, 40), gain=0.30, pan=0.0)
        buf.add_mono(3.60, make_whoosh(1.4, 170, 920, seed=104), gain=0.34, pan=0.2)
        buf.add_mono(4.45, make_freq_sweep(1.6, 340, 1180), gain=0.14, pan=0.0)
        buf.add_mono(max(0.5, duration - 1.6), make_bass_swell(1.4, f0=44.0), gain=0.28, pan=0.0)

    elif profile == "tech_flow":
        buf.add_mono(0.20, make_whoosh(0.55, 220, 780, seed=105), gain=0.18, pan=0.0)
        buf.add_mono(0.65, make_digital_pulse(740, 1140, 0.24), gain=0.14, pan=0.0)
        for idx, t_c in enumerate(cues or [1.8, 2.3, 2.8, 3.3]):
            if t_c < duration - 0.4:
                buf.add_mono(t_c, make_digital_pulse(860 + idx * 45, 1320 + idx * 45, 0.18), gain=0.11, pan=(-0.4 if idx % 2 == 0 else 0.4))
        buf.add_mono(2.20, make_freq_sweep(2.2, 420, 260), gain=0.14, pan=0.0)
        buf.add_mono(max(0.5, duration - 1.7), make_bass_swell(1.4, f0=46.0), gain=0.26, pan=0.0)

    elif profile == "challenges_climax":
        buf.add_mono(0.30, make_digital_pulse(600, 860, 0.22), gain=0.13, pan=0.0)
        for idx, t_c in enumerate(cues or [1.4, 2.5, 3.6, 4.7]):
            pan = -0.42 if idx % 2 == 0 else 0.42
            buf.add_mono(t_c, make_whoosh(0.48, 200, 680, seed=120 + idx), gain=0.20, pan=pan)
            buf.add_mono(t_c + 0.12, make_cinematic_impact(0.50, 82, 42), gain=0.22, pan=pan)
        buf.add_mono(6.60, make_whoosh(0.95, 160, 840, seed=129), gain=0.34, pan=0.0)
        buf.add_mono(7.30, make_cinematic_impact(1.35, 96, 36), gain=0.52, pan=0.0)
        buf.add_mono(8.80, make_bass_swell(2.2, f0=44.0), gain=0.32, pan=0.0)

    elif profile == "timeline":
        buf.add_mono(0.20, make_whoosh(0.55, 220, 700, seed=106), gain=0.18, pan=0.0)
        t_cur = 0.45
        while t_cur < 2.45:
            buf.add_mono(t_cur, tick, gain=0.09, pan=0.0)
            t_cur += 0.075
        buf.add_mono(2.60, make_freq_sweep(2.4, 280, 960), gain=0.11, pan=0.0)
        for idx, t_m in enumerate(cues or [3.1, 4.5, 5.9, 7.3]):
            if t_m < duration - 0.5:
                pan = -0.45 + idx * 0.30
                buf.add_mono(t_m, make_digital_pulse(780 + idx * 50, 1180 + idx * 50, 0.20), gain=0.13, pan=pan)
                buf.add_mono(t_m + 0.18, make_whoosh(0.45, 220, 660, seed=130 + idx), gain=0.15, pan=pan)
        buf.add_mono(max(0.5, duration - 1.8), make_bass_swell(1.5, f0=46.0), gain=0.26, pan=0.0)

    elif profile == "financial_impact":
        buf.add_mono(0.20, make_whoosh(0.60, 200, 700, seed=140), gain=0.20, pan=0.0)
        t_cur = 1.1
        while t_cur < min(duration - 2.0, 4.5):
            buf.add_mono(t_cur, tick, gain=0.10, pan=0.0)
            t_cur += 0.068
        impact_t = min(duration - 1.8, 4.5)
        buf.add_mono(impact_t, make_cinematic_impact(1.45, 98, 34), gain=0.64, pan=0.0)
        buf.add_mono(max(0.5, duration - 1.6), make_bass_swell(1.4, f0=44.0), gain=0.28, pan=0.0)

    else:  # chart_growth / spectrum / closing
        buf.add_mono(0.20, make_whoosh(0.60, 200, 720, seed=150), gain=0.20, pan=0.0)
        buf.add_mono(1.40, make_freq_sweep(1.8, 320, 1080), gain=0.12, pan=0.0)
        t_cur = 1.5
        while t_cur < min(duration - 1.8, 5.2):
            buf.add_mono(t_cur, tick, gain=0.09, pan=0.0)
            t_cur += 0.08
        buf.add_mono(max(0.5, duration - 1.9), make_bass_swell(1.6, f0=45.0), gain=0.30, pan=0.0)

    buf.save_wav(wav_path)


def mux_mp4(mp4_path: Path, wav_path: Path):
    tmp = mp4_path.with_name(mp4_path.stem + "_sfxtmp.mp4")
    subprocess.run([
        "ffmpeg", "-y",
        "-i", str(mp4_path),
        "-i", str(wav_path),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-ac", "2",
        "-shortest",
        "-movflags", "+faststart",
        str(tmp),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    tmp.replace(mp4_path)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mp4", help="Relative MP4 path")
    p.add_argument("profile", help="SFX profile name")
    p.add_argument("--duration", type=float, default=10.0)
    args = p.parse_args()

    mp4_path = ROOT / args.mp4
    wav_path = ROOT / "assets" / "sfx" / f"{mp4_path.stem}_sfx.wav"
    generate_profile_sfx(args.profile, args.duration, wav_path)
    mux_mp4(mp4_path, wav_path)
    print(f"SFX muxed -> {mp4_path.name} ({args.profile}, {args.duration}s)", flush=True)
