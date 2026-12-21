#!/usr/bin/env python3
"""voice-test.py — 30-second ChatTTS sanity test with a Hinglish line.

Run via voice-setup.sh, or manually:
    ~/.creator-ai-voice/bin/python scripts/voice-test.py [path/to/script.txt]

If a text file path is given, it is spoken instead of the built-in sample.
Output: ~/.creator-ai-voice/sample.wav (24 kHz mono WAV).
"""

import sys
import wave
from pathlib import Path

SAMPLE = (
    "Namaste dosto! Dekho, aaj main aapko AI se video banana sikhaunga — "
    "bilkul free mein, bina editor, bina camera. Haan, yaar, sach mein. "
    "Chalo shuru karte hain — pehle script, phir voice, phir thumbnail."
)


def save_wav(path, audio, sr=24000):
    import numpy as np
    a = np.clip(audio, -1.0, 1.0)
    pcm = (a * 32767).astype("int16")
    with wave.open(str(path), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def main():
    text = SAMPLE
    if len(sys.argv) > 1:
        p = Path(sys.argv[1])
        if p.exists():
            text = p.read_text(encoding="utf-8", errors="replace").strip()
            print(f"Using script from {p} ({len(text)} chars)")
        else:
            print(f"Warning: {p} not found, using built-in sample.")

    try:
        import ChatTTS  # noqa
        import torch
    except ImportError:
        print("ChatTTS/torch not installed. Run: bash scripts/voice-setup.sh")
        print("(or use the free Colab notebook: notebooks/voice-colab.ipynb)")
        sys.exit(1)

    print("Loading ChatTTS (first run downloads the model, be patient)...")
    chat = ChatTTS.Chat()
    chat.load(compile=False)

    params = chat.InferCodeParams(
        temperature=0.3,
        top_P=0.7,
        top_K=20,
        oral=2,
        laugh=1,
    )
    print("Generating...")
    wavs = chat.generate([text], params_refine_text=None, params_infer_code=params)

    out = Path.home() / ".creator-ai-voice" / "sample.wav"
    out.parent.mkdir(parents=True, exist_ok=True)
    save_wav(out, wavs[0])

    seconds = len(wavs[0]) / 24000
    print(f"Saved: {out} ({seconds:.1f}s)")
    print("\nNow CHECK it (the yt-voice 4-point listen test):")
    print("  1. Any pauses feel natural, not machine-gun?")
    print("  2. Pitch rises and falls (not monotone)?")
    print("  3. Hinglish rhythm sounds like a person, not a newsreader?")
    print("  4. Speed OK at 1.0x (try 1.05x if slow)?")
    print("If all 4 pass -> run your full script. If not -> re-check yt-voice params.")


if __name__ == "__main__":
    main()
