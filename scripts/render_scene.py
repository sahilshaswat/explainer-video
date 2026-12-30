#!/usr/bin/env python3
"""
Deterministic 1920x1080 @ 30 FPS H.264 MP4 renderer for BSNL Documentary scenes.
Uses headless Google Chrome + SwiftShader WebGL + ffmpeg CRF 17.
"""
import argparse
import functools
import http.server
import os
import shutil
import socketserver
import subprocess
import sys
import threading
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server(directory: Path):
    handler = functools.partial(QuietHandler, directory=str(directory))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def render_scene(scene_rel_path: str, out_mp4: str, fps: int = 30, preview_times=(2.0, 5.0, 9.0), preview_only: bool = False, fast: bool = False):
    out_path = ROOT / out_mp4
    out_path.parent.mkdir(parents=True, exist_ok=True)
    scene_name = out_path.stem
    frames_dir = ROOT / "outputs" / "frames" / scene_name
    previews_dir = ROOT / "outputs" / "previews"
    previews_dir.mkdir(parents=True, exist_ok=True)

    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True, exist_ok=True)

    httpd, port = start_server(ROOT)
    url = f"http://127.0.0.1:{port}/{scene_rel_path}"
    print(f"Rendering {url} -> {out_path} (preview_only={preview_only}, fast={fast})", flush=True)

    ext = "jpg" if fast else "png"

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path="/usr/bin/google-chrome",
                headless=True,
                args=[
                    "--use-gl=angle",
                    "--use-angle=swiftshader",
                    "--enable-webgl",
                    "--ignore-gpu-blocklist",
                    "--no-sandbox",
                ],
            )
            page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
            errors = []
            page.on("pageerror", lambda err: errors.append(str(err)))
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)

            page.goto(url, wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            time.sleep(0.3)

            duration = float(page.evaluate("() => window.DURATION || 10.0"))
            total_frames = int(round(duration * fps))
            print(f"Duration: {duration}s | Total frames: {total_frames} @ {fps} FPS", flush=True)

            if preview_only:
                for pt in preview_times:
                    page.evaluate("(timeSec) => window.renderAtTime(timeSec)", float(pt))
                    pfile = previews_dir / f"{scene_name}_t{int(pt):02d}.png"
                    page.screenshot(path=str(pfile), type="png")
                    print(f"  Saved preview {pfile.name}", flush=True)
                browser.close()
                return

            preview_frames = {int(round(pt * fps)): pt for pt in preview_times}

            for f in range(total_frames):
                t = f / fps
                page.evaluate("(timeSec) => window.renderAtTime(timeSec)", t)
                frame_file = frames_dir / f"frame_{f:04d}.{ext}"
                if fast:
                    page.screenshot(path=str(frame_file), type="jpeg", quality=98)
                else:
                    page.screenshot(path=str(frame_file), type="png")
                if f in preview_frames:
                    pfile = previews_dir / f"{scene_name}_t{int(preview_frames[f]):02d}.png"
                    if fast:
                        page.screenshot(path=str(pfile), type="png")
                    else:
                        shutil.copy(frame_file, pfile)
                if (f + 1) % 60 == 0 or f == total_frames - 1:
                    print(f"  Captured {f + 1}/{total_frames} frames", flush=True)

            if errors:
                print("Browser warnings/errors:", errors, flush=True)
            browser.close()
    finally:
        httpd.shutdown()

    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-framerate", str(fps),
        "-i", str(frames_dir / f"frame_%04d.{ext}"),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "17",
        "-preset", "medium" if fast else "slow",
        "-movflags", "+faststart",
        str(out_path),
    ]
    subprocess.run(ffmpeg_cmd, check=True)
    shutil.rmtree(frames_dir)
    print(f"Done: {out_path} ({out_path.stat().st_size / (1024*1024):.2f} MB)", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("scene", help="Relative path to HTML scene file")
    parser.add_argument("out", help="Relative output MP4 path")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--preview-only", action="store_true")
    parser.add_argument("--fast", action="store_true")
    args = parser.parse_args()
    render_scene(args.scene, args.out, fps=args.fps, preview_only=args.preview_only, fast=args.fast)
