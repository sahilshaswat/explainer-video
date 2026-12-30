#!/usr/bin/env python3
"""
Upload all ASSET_*.mp4 (and updated PRODUCTION_INDEX.md) to the target Google Drive folder,
skipping files already present by exact name and retrying cleanly on Drive rateLimitExceeded.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

FOLDER_ID = "1GxMFUEyaUBvzF_6ls5RPcJnJ-Cm18WfL"
ROOT = Path(__file__).resolve().parent.parent
OUTPUTS_DIR = ROOT / "outputs"


def run_gdrive(args, max_retries=6):
    delay = 4.0
    for attempt in range(max_retries):
        res = subprocess.run(["gdrive", *args], capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout.strip()
        err = (res.stderr or "") + (res.stdout or "")
        if "RATE_LIMIT_EXCEEDED" in err or "rateLimitExceeded" in err or "429" in err:
            print(f"  [Rate limit] sleeping {delay:.0f}s (attempt {attempt + 1}/{max_retries})...", flush=True)
            time.sleep(delay)
            delay = min(delay * 1.8, 45.0)
            continue
        raise RuntimeError(f"gdrive {' '.join(args)} failed: {err}")
    raise RuntimeError(f"gdrive {' '.join(args)} exhausted retries")


def list_existing():
    out = run_gdrive(["readonly", "ls", FOLDER_ID, "--json"])
    items = json.loads(out) if out else []
    # Keep map of name -> list of IDs
    existing = {}
    for it in items:
        name = it.get("name")
        fid = it.get("id")
        if name and fid:
            existing.setdefault(name, []).append(fid)
    return existing


def main():
    existing = list_existing()
    print(f"Found {len(existing)} unique filenames already in Drive folder {FOLDER_ID}.", flush=True)

    mp4s = sorted(OUTPUTS_DIR.glob("ASSET_*.mp4"))
    targets = list(mp4s) + [ROOT / "PRODUCTION_INDEX.md", ROOT / "VERIFIED_DATA_SHEET.md"]

    uploaded = 0
    updated = 0
    skipped = 0

    for path in targets:
        if not path.exists():
            print(f"SKIP missing: {path}", flush=True)
            continue
        name = path.name
        if name in existing:
            if path.suffix == ".md":
                fid = existing[name][0]
                print(f"UPDATE {name} ({fid})...", flush=True)
                run_gdrive(["mutate", "update", fid, str(path)])
                updated += 1
                time.sleep(2.0)
            else:
                print(f"EXISTS {name} ({existing[name][0]}) - skipping.", flush=True)
                skipped += 1
            continue

        print(f"UPLOAD {name} ({path.stat().st_size / 1048576:.2f} MB)...", flush=True)
        run_gdrive(["mutate", "upload", str(path), "--parent", FOLDER_ID])
        uploaded += 1
        time.sleep(2.2)

    print(f"\nSummary: uploaded={uploaded}, updated={updated}, skipped={skipped}", flush=True)


if __name__ == "__main__":
    main()
