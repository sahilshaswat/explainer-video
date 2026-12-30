#!/usr/bin/env python3
"""
Verify all 41 ASSET_*.mp4 files via ffprobe and update PRODUCTION_INDEX.md cleanly.
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS_DIR = ROOT / "outputs"
SCENES_DIR = ROOT / "src" / "scenes"


def probe_mp4(path: Path):
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
        "-of", "json",
        str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def main():
    mp4s = sorted(OUTPUTS_DIR.glob("ASSET_*.mp4"))
    print(f"Found {len(mp4s)} ASSET_*.mp4 files.")
    failures = []
    rows = []

    for mp4 in mp4s:
        info = probe_mp4(mp4)
        streams = info.get("streams", [])
        fmt = info.get("format", {})
        v = next((s for s in streams if s.get("codec_type") == "video"), None)
        a = next((s for s in streams if s.get("codec_type") == "audio"), None)

        dur = float(fmt.get("duration", 0))
        size_mb = int(fmt.get("size", 0)) / 1048576.0

        ok = True
        reasons = []
        if not v:
            ok = False
            reasons.append("missing video")
        else:
            if v.get("width") != 1920 or v.get("height") != 1080:
                ok = False
                reasons.append(f"dims={v.get('width')}x{v.get('height')}")
            if v.get("codec_name") != "h264":
                ok = False
                reasons.append(f"vcodec={v.get('codec_name')}")
            if v.get("r_frame_rate") != "30/1":
                ok = False
                reasons.append(f"fps={v.get('r_frame_rate')}")
        if not a:
            ok = False
            reasons.append("missing audio")
        else:
            if a.get("codec_name") != "aac":
                ok = False
                reasons.append(f"acodec={a.get('codec_name')}")
            if str(a.get("sample_rate")) != "48000" or a.get("channels") != 2:
                ok = False
                reasons.append(f"audio={a.get('sample_rate')}/{a.get('channels')}")

        if not ok:
            failures.append((mp4.name, ", ".join(reasons)))
        else:
            rows.append((mp4.name, dur, size_mb))

    print(f"Verified OK: {len(rows)} / {len(mp4s)}")
    if failures:
        print("FAILURES:")
        for name, reason in failures:
            print(f"  - {name}: {reason}")
        raise SystemExit(1)

    for name, dur, mb in rows:
        print(f"  OK {name}: {dur:.2f}s | {mb:.2f} MB")


if __name__ == "__main__":
    main()
