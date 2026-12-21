# Language Support — Hinglish, Hindi, English, and Indian regional languages

Default and tested: **Hinglish** (Hindi + English words, written in Roman script) because it matches how Indian creators actually talk on YouTube and how their audiences comment. But every skill handles other languages — here is exactly how.

## Set it in one place

`config.yaml` → `language:` key, or `python3 cli/creator-ai run --language Hindi ...`. The CLI injects it into every prompt. By hand: put it in the context line (see docs/prompt-tips.md §1).

## Per-language guidance

| Language | How to ask | What changes | Watch out |
|---|---|---|---|
| **Hinglish** (default) | `language: Hinglish (Roman script)` | nothing — baseline | cap fillers ≤3 per 100 words or it gets cringe |
| **Hindi (Devanagari)** | `language: Hindi, Devanagari script, spoken style` | scripts read more formal by default — add `boli jaane wali Hindi, shuddh nahi` | TTS for Devanagari needs an engine with Devanagari support (Azure hi-IN voices handle it) |
| **English (Indian)** | `language: English (Indian accent, conversational)` | yt-script's filler rules swap to English fillers (look, honestly, right?) | avoid US/UK idiom imports; say "30k" not "thirty thousand dollars" unless true |
| **Tamil / Telugu / Marathi / Bengali / Kannada / Malayalam / Punjabi** | `language: <name>; tech words stay in English; written for speech` | full script in that script or Roman — pick ONE and say which | skill prompts' Hindi examples become misleading — ask to replace examples with your language |

### Regional-language recipe (works for all)

Add this block to any prompt:

```
Write the script in <LANGUAGE>. Keep numbers, product names and tech
words in English (as spoken naturally). Replace any Hindi example in
your instructions with an equivalent example in <LANGUAGE>.
Script must sound spoken, not translated from English.
```

The last line matters most — direct translation is the #1 failure of regional-language AI scripts.

## TTS engine support (yt-voice)

| Engine | Hinglish | Hindi (Devanagari) | Regional | Note |
|---|---|---|---|---|
| ChatTTS (local/Colab) | OK | weak | weak | best with Roman-script text; oral=2, laugh=1 settings |
| Coqui XTTS v2 | OK | OK | partial | needs 6s reference clip; train the reference in YOUR language |
| Azure neural | best | best | best | `hi-IN-SwaraNeural`, `hi-IN-MadhurNeural`, `ta-IN-PallaviNeural`, `te-IN-ShrutiNeural`, `mr-IN-AarohiNeural`, `bn-IN-TanishaaNeural`; 500k chars/month free tier |
| ElevenLabs | OK | OK | weak | best English quality; free tier ~10k chars/month |

Rule: the humanization step (script → spoken style) is language-independent and STILL the most important step. No engine rescues a written-style script.

## Thumbnails and on-screen text (yt-visual)

SVG text supports any language if you name a font that has the glyphs:

```
<text font-family="Noto Sans Devanagari" ...>
```

Install locally: `sudo apt install fonts-noto` includes Devanagari, Tamil, Telugu, Bengali, etc. In headless Chromium renders, system fonts apply. If text shows as boxes (tofu), the font is missing — install the Noto family for that script.

## Honest limits

- The 21 hook formulas and scoring rubric were tuned on Hindi/Hinglish + English content. For regional languages the STRUCTURE holds (stakes, specificity, spoken-ness) but treat the scores as relative (compare outputs to each other), not absolute.
- yt-transcript works on YouTube auto-captions; regional-language caption quality varies a lot — paste a cleaned transcript for better teardowns.
