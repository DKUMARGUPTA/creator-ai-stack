#!/usr/bin/env bash
# svg2mp4.sh — turn an SVG into a ready-to-edit MP4 clip.
# Usage: bash scripts/svg2mp4.sh input.svg [output.mp4] [seconds] [zoompan|static]
#
# Default mode = 'zoompan': renders the SVG to PNG, then ffmpeg adds a slow
# cinematic push-in (Ken Burns). This works on ANY machine with ffmpeg —
# no browser automation, no screen recording, no extra deps.
#
# For TRUE self-animated SVG motion (the <animateTransform> B-roll from
# yt-visual): open the SVG in a browser and screen-record it, or add OBS —
# see skills/tier-1-free/yt-visual/SKILL.md section 'Turning SVG into Video'.
set -euo pipefail

IN="${1:?usage: svg2mp4.sh input.svg [output.mp4] [seconds] [zoompan|static]}"
OUT="${2:-${IN%.*}.mp4}"
SEC="${3:-8}"
MODE="${4:-zoompan}"
FPS=25
FRAMES=$(( SEC * FPS ))

command -v ffmpeg >/dev/null 2>&1 || { echo "ffmpeg missing: sudo apt install ffmpeg"; exit 1; }

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

bash "$(cd "$(dirname "$0")" && pwd)/svg2png.sh" "$IN" "$TMP/frame.png" 1920

case "$MODE" in
  zoompan)
    ffmpeg -y -loglevel error -i "$TMP/frame.png" \
      -vf "zoompan=z='min(zoom+0.0008,1.12)':d=${FRAMES}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1920x1080:fps=${FPS},format=yuv420p" \
      -c:v libx264 -preset medium -movflags +faststart "$OUT"
    ;;
  static)
    ffmpeg -y -loglevel error -loop 1 -i "$TMP/frame.png" -t "$SEC" \
      -vf "scale=1920:1080,format=yuv420p" -c:v libx264 -r "$FPS" -movflags +faststart "$OUT"
    ;;
  *)
    echo "mode must be zoompan or static"; exit 1
    ;;
esac

echo "MP4 -> ${OUT} (${SEC}s, ${MODE} mode, 1920x1080)"
