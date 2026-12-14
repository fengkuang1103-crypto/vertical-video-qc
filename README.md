# vertical-video-qc

Pre-publish QC checker for vertical short videos. Checks resolution
(default 1080x1920), frame rate, duration and audio presence before you
upload to TikTok / Douyin / WeChat Video.

## Usage
Requires Python 3 and ffprobe (ffmpeg).

    python3 qc.py video1.mp4 video2.mp4
    python3 qc.py --width 720 --height 1280 clip.mp4

Exit code 0 = all pass, 1 = issues found, printed per file.

## Tests
    python3 -m pytest tests -q

MIT License.
