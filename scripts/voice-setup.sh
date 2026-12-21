#!/usr/bin/env bash
# voice-setup.sh — one-command local TTS setup (ChatTTS, CPU-friendly).
# Usage: bash scripts/voice-setup.sh
#
# First run downloads ~1 GB (CPU torch + ChatTTS) and takes ~10 min.
# Then it automatically runs voice-test.py: a 30-second Hinglish sample
# saved to ~/.creator-ai-voice/sample.wav — LISTEN to it before full runs.
#
# Free cloud alternatives if your machine is slow (see notebooks/voice-colab.ipynb):
#   - Google Colab (free GPU): run the notebook, download the WAVs
#   - Azure free tier: 'Swara' neural voice, 500k chars/month free
#   - ElevenLabs free tier: ~10k chars/month, best English, OK Hindi
set -euo pipefail

VENV="${VENV:-$HOME/.creator-ai-voice}"
HERE="$(cd "$(dirname "$0")" && pwd)"

command -v python3 >/dev/null 2>&1 || { echo "python3 missing — install Python 3.8+ first"; exit 1; }

if [ ! -d "$VENV" ]; then
  echo "[1/3] Creating venv at $VENV ..."
  python3 -m venv "$VENV"
fi

PIP="$VENV/bin/pip"
echo "[2/3] Installing CPU torch + ChatTTS (~1 GB, grab chai)..."
"$PIP" install --upgrade pip -q
"$PIP" install torch --index-url https://download.pytorch.org/whl/cpu -q \
  || "$PIP" install torch -q
"$PIP" install ChatTTS -q

echo "[3/3] Running 30-second voice test..."
"$VENV/bin/python" "$HERE/voice-test.py"

echo ""
echo "Done. Sample at: $VENV/sample.wav"
echo "Next: run your full humanized script through it (see skills/yt-voice),"
echo "then apply the FFmpeg chain from that skill before muxing into video."
