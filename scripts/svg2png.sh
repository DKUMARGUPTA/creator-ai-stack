#!/usr/bin/env bash
# svg2png.sh — render an SVG to PNG with whatever tool you already have.
# Usage: bash scripts/svg2png.sh input.svg [output.png] [width]
# Fallback chain: rsvg-convert -> inkscape -> headless chromium.
# Install hint if all missing:  sudo apt install librsvg2-bin
set -euo pipefail

IN="${1:?usage: svg2png.sh input.svg [output.png] [width]}"
OUT="${2:-${IN%.*}.png}"
W="${3:-1280}"

if command -v rsvg-convert >/dev/null 2>&1; then
  rsvg-convert -w "$W" -o "$OUT" "$IN"
elif command -v inkscape >/dev/null 2>&1; then
  inkscape "$IN" --export-type=png --export-filename="$OUT" -w "$W"
elif command -v chromium >/dev/null 2>&1 || command -v chromium-browser >/dev/null 2>&1 || command -v google-chrome >/dev/null 2>&1; then
  CHROME="$(command -v chromium || command -v chromium-browser || command -v google-chrome)"
  "${CHROME}" --headless --disable-gpu --window-size="${W},720" --screenshot="$(pwd)/${OUT}" "file://$(cd "$(dirname "$IN")" && pwd)/$(basename "$IN")" >/dev/null 2>&1
  echo "(chrome path: image is window-sized; prefer rsvg-convert for exact width)"
else
  echo "No SVG renderer found. Install one (any one):"
  echo "  sudo apt install librsvg2-bin        # smallest"
  echo "  sudo apt install inkscape            # full editor"
  exit 1
fi

echo "PNG -> ${OUT}"
