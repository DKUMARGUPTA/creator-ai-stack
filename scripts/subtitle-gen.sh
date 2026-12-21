#!/usr/bin/env bash
# subtitle-gen.sh — one-command local subtitle generation (faster-whisper, CPU).
# Usage: bash scripts/subtitle-gen.sh <audio-or-video-file> [language-code]
#   language-code: hi, en, ta, te, bn, mr, gu, pa, kn, ml, or omit for auto-detect
#
# First run installs faster-whisper into a venv and downloads the model
# (~250-500 MB depending on SUB_MODEL). Output: <input-name>.srt next to the input.
#
# Model: SUB_MODEL=small by default (good Hindi/Indian-language accuracy on CPU).
#   SUB_MODEL=base  → faster, weaker on Hindi
#   SUB_MODEL=large-v3 → best, needs ~3 GB RAM and more time
#
# MIXED-LANGUAGE WARNING (Hinglish): recognizers struggle when Hindi and English
# switch mid-sentence. Do NOT trust auto-detect on Hinglish audio — pass the
# dominant language code explicitly. Timing usually survives; spellings at the
# language-switch points often need fixing. Always proofread before publishing
# and run the SRT through yt-subtitles MODE C to clean and re-split.
#
# Free cloud alternatives if your machine is too slow:
#   - Google Colab free GPU: adapt notebooks/voice-colab.ipynb pattern
#   - YouTube's own auto-captions (free): download and fix via yt-subtitles MODE C
set -euo pipefail

VENV="${VENV:-$HOME/.creator-ai-subtitles}"
SUB_MODEL="${SUB_MODEL:-small}"

[ $# -ge 1 ] || { echo "Usage: bash scripts/subtitle-gen.sh <audio-or-video-file> [language-code]"; exit 1; }
INPUT="$1"
LANG_ARG="${2:-}"
[ -f "$INPUT" ] || { echo "File not found: $INPUT"; exit 1; }

command -v python3 >/dev/null 2>&1 || { echo "python3 missing — install Python 3.8+ first"; exit 1; }

if [ ! -d "$VENV" ]; then
  echo "[1/3] Creating venv at $VENV ..."
  python3 -m venv "$VENV"
fi

echo "[2/3] Installing faster-whisper (first run downloads the model too)..."
"$VENV/bin/pip" install --upgrade pip -q
"$VENV/bin/pip" install faster-whisper -q

echo "[3/3] Transcribing: $INPUT (model: $SUB_MODEL, language: ${LANG_ARG:-auto})..."
if ! "$VENV/bin/python" - "$INPUT" "$LANG_ARG" "$SUB_MODEL" <<'PY'
import sys
from pathlib import Path

from faster_whisper import WhisperModel

input_path = Path(sys.argv[1]).resolve()
lang = sys.argv[2] or None
model_size = sys.argv[3]


def ts(t):
    ms = int(round(t * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


model = WhisperModel(model_size, device="cpu", compute_type="int8")
kwargs = {"vad_filter": True}
if lang:
    kwargs["language"] = lang

segments, info = model.transcribe(str(input_path), **kwargs)

out = input_path.with_suffix(".srt")
count = 0
with out.open("w", encoding="utf-8") as f:
    for i, seg in enumerate(segments, 1):
        text = seg.text.strip()
        if not text:
            continue
        count += 1
        f.write(f"{i}\n{ts(seg.start)} --> {ts(seg.end)}\n{text}\n\n")

print(f"\nDone. {count} cues written to: {out}")
print(f"Detected language: {info.language} (confidence {info.language_probability:.2f})")
print("Next: proofread the SRT, then run yt-subtitles MODE C to clean and re-split.")
PY
then
  echo "Transcription failed. If the codec is unusual, first convert:"
  echo "  ffmpeg -i \"$INPUT\" -vn -ar 16000 -ac 1 \"${INPUT%.*}_16k.wav\""
  echo "then rerun this script on the WAV file."
  exit 1
fi
