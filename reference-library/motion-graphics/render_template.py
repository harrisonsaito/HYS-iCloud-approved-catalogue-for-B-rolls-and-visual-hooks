#!/usr/bin/env python3
"""
Return to Self — Deterministic Motion Graphics Renderer
Renders any MG-XX HTML template (with optional URL query parameters) to:
  - H.264 MP4 preview (yuv420p, 30fps, crisp 1080x1920 or 1920x1080)
  - Optional VP9 WebM with true alpha channel (yuva420p) for zero-friction overlays

Usage:
  python3 render_template.py templates/MG-04_editorial-hook-top.html \
      --out previews/MG-04_preview.mp4 \
      --query "line1=When pushing through&line2=stops <em>working</em>"

  python3 render_template.py templates/MG-04_editorial-hook-top.html \
      --out alpha/MG-04_alpha.webm --alpha \
      --query "bg=transparent&line1=When pushing through&line2=stops <em>working</em>"
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote
from playwright.sync_api import sync_playwright


def render_template(html_path: str, out_path: str, query: str = "", fps: int = 30,
                    alpha: bool = False, width: int = None, height: int = None,
                    duration: float = None):
    html_abs = Path(html_path).resolve()
    if not html_abs.exists():
        raise FileNotFoundError(f"Template not found: {html_abs}")

    url = html_abs.as_uri()
    if query:
        url += ("&" if "?" in url else "?") + query

    out_abs = Path(out_path).resolve()
    out_abs.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="rts_mg_") as tmpdir:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path="/usr/bin/chromium" if Path("/usr/bin/chromium").exists() else None,
                args=["--no-sandbox", "--disable-gpu-sandbox", "--font-render-hinting=none"]
            )
            page = browser.new_page(viewport={"width": width or 1080, "height": height or 1920}, device_scale_factor=1)
            page.add_init_script("window.__HEADLESS__ = true;")
            page.goto(url, wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")

            meta = page.evaluate("() => ({w: window.WIDTH || 1080, h: window.HEIGHT || 1920, d: window.DURATION || 5.0})")
            W = width or int(meta["w"])
            H = height or int(meta["h"])
            D = duration or float(meta["d"])
            if W != (width or 1080) or H != (height or 1920):
                page.set_viewport_size({"width": W, "height": H})

            total_frames = int(round(D * fps))
            print(f"[render] {html_abs.name} -> {out_abs.name} ({W}x{H} @ {fps}fps, {D:.2f}s, {total_frames} frames, alpha={alpha})")

            for i in range(total_frames):
                t = i / float(fps)
                page.evaluate("(t) => window.renderAt(t)", t)
                frame_file = os.path.join(tmpdir, f"frame_{i:05d}.png")
                page.screenshot(path=frame_file, omit_background=alpha)

            browser.close()

        frame_pattern = os.path.join(tmpdir, "frame_%05d.png")
        if alpha:
            cmd = [
                "ffmpeg", "-y", "-framerate", str(fps), "-i", frame_pattern,
                "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "22",
                "-auto-alt-ref", "0", str(out_abs)
            ]
        else:
            cmd = [
                "ffmpeg", "-y", "-framerate", str(fps), "-i", frame_pattern,
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                "-preset", "medium", "-movflags", "+faststart", str(out_abs)
            ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(res.stderr, file=sys.stderr)
            raise RuntimeError(f"FFmpeg failed for {out_abs}")
        size_kb = out_abs.stat().st_size / 1024
        print(f"[done] {out_abs} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("template", help="Path to MG HTML template")
    ap.add_argument("--out", required=True, help="Output MP4 or WebM file")
    ap.add_argument("--query", default="", help="URL query string (e.g. 'line1=Hello&bg=transparent')")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--alpha", action="store_true", help="Render transparent VP9 WebM (yuva420p)")
    ap.add_argument("--width", type=int, default=None)
    ap.add_argument("--height", type=int, default=None)
    ap.add_argument("--duration", type=float, default=None)
    args = ap.parse_args()
    render_template(args.template, args.out, args.query, args.fps, args.alpha, args.width, args.height, args.duration)
