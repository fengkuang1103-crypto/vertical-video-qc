#!/usr/bin/env python3
"""Check vertical short videos before publishing: size, fps, duration, audio."""
import argparse, json, subprocess, sys
from pathlib import Path

def probe(path):
    out = subprocess.run(["ffprobe","-v","quiet","-print_format","json",
        "-show_format","-show_streams",str(path)],capture_output=True,text=True)
    if out.returncode: raise RuntimeError(out.stderr.strip() or "ffprobe failed")
    return json.loads(out.stdout)

def check(path, width=1080, height=1920, min_fps=24, max_seconds=180):
    data = probe(path); issues=[]
    video = next((s for s in data["streams"] if s["codec_type"]=="video"), None)
    audio = next((s for s in data["streams"] if s["codec_type"]=="audio"), None)
    if not video: return ["no video stream"]
    if (video["width"], video["height"]) != (width, height):
        issues.append(f"size {video['width']}x{video['height']}, expected {width}x{height}")
    num, den = map(int, video.get("avg_frame_rate","0/1").split("/"))
    fps = num/den if den else 0
    if fps < min_fps: issues.append(f"fps {fps:.1f} below {min_fps}")
    duration = float(data["format"].get("duration",0))
    if duration > max_seconds: issues.append(f"duration {duration:.1f}s over {max_seconds}s")
    if not audio: issues.append("no audio stream")
    return issues

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("files",nargs="+"); p.add_argument("--width",type=int,default=1080)
    p.add_argument("--height",type=int,default=1920); a=p.parse_args(); bad=0
    for f in a.files:
        issues=check(Path(f),a.width,a.height)
        print(("FAIL " if issues else "OK   ")+f+(": "+"; ".join(issues) if issues else ""))
        bad += bool(issues)
    return 1 if bad else 0
if __name__=="__main__": sys.exit(main())
