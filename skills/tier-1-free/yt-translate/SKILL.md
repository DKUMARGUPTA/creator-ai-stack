---
name: yt-translate
description: Translate your finished script, title and description into a second language (Hindi, Hinglish, English or a regional language) with a glossary-first, three-pass workflow. Spoken-style output, tech words stay English, kills the robotic "AI-translated" sound.
version: 1.0.0
---

# yt-translate — Glossary-First, Three-Pass Translation

## Goal
One finished video becomes a second-language version that sounds like you made it in that language. Four outputs: (1) a terminology glossary you approve, (2) a direct line-by-line translation, (3) a reflection pass that names exactly what sounds translated, (4) a final spoken-style rewrite. Use it to reach a second audience with content you already proven.

## Why AI Translations Sound Translated
1. **Literal idiom transfer** — phrases that work in one language die word-by-word in another
2. **Register mismatch** — written, formal output for a spoken, casual video
3. **Terminology drift** — the same concept becomes 4 different words across the video
4. **Tech words forced into translation** — viewers leave when core terms get translated oddly

The workflow fixes them in order: glossary → direct → reflect → rewrite. Skipping the glossary is the single most common cause of drift.

## The Glossary-First Rule (do not skip)
Before translating a single sentence, the AI lists up to 15 key terms (topic words, product and app names, channel-specific phrases) with its proposed target-language handling and a one-line reason. YOU review and edit that table before the translation pass. Then save the approved table as `glossary-<language>.md` in your project folder and feed it to every future translation for that language. One consistent vocabulary is what makes a channel feel native in its second language.

## STEP 1 — Glossary
Give the AI: source script + target language + your niche. It returns:
- a 2-sentence summary of the video (proof it understood the content)
- a table: Term | Decision (keep English / loanword / translate) | Target form | Why
- max 15 terms
You edit the table. Nothing moves until you approve it.

## STEP 2 — Direct Pass
Faithful line-by-line translation, no creativity. Every source line keeps its number so nothing is skipped, merged or invented. Previous and next lines are included as context so pronouns and connectors stay correct.

## STEP 3 — Reflect + Rewrite
The AI re-reads its own direct translation line by line and flags:
- anything that sounds written instead of spoken
- literal idiom transfers, with a native equivalent proposed
- inconsistent terminology against the approved glossary
- lines too long to say in one breath (over ~14 words)
Then it produces the final free rewrite in your video's spoken style.

## STEP 4 — Subtitle-Line Fit (optional)
If the translation will appear as captions or a dub script, split long lines to subtitle rules and keep split points aligned with meaning. Hand off to yt-subtitles for the cue list and yt-dub for timing.

## India-Specific Rules (bake into every request)
- Tech words, product names, app names stay English: algorithm, thumbnail, CTR, UPI
- Numbers stay Latin digits (1, 2, 3) even in Devanagari scripts — easiest to read
- Spoken register: aap-level formality by default; tum/tu only if your channel talks that way
- Hinglish mode: if your channel speaks Hinglish, translate INTO Hinglish per docs/languages.md recipes — do not force pure Hindi
- Devanagari for Hindi-heavy voices, Roman for English-heavy voices (same rule as yt-voice)
- Idioms get adapted, not translated: use the equivalent your target audience actually says
- Wordplay and jokes get rewritten to land in the target language, not translated literally

## Full Copy-Paste Prompt
```
Act as a professional translator and language consultant for Indian YouTube creators. My source script is in <SOURCE_LANGUAGE>. Translate it into <TARGET_LANGUAGE>.

SOURCE SCRIPT:
[PASTE FULL SCRIPT]

MY CHANNEL: [channel name], niche: [niche], typical viewer: [audience description]. My spoken style: [Hinglish / pure Hindi / English]. Approved glossary from earlier videos (if any): [PASTE GLOSSARY TABLE OR "none yet"].

Run exactly these 4 stages, each under its own heading:

STAGE 1 — GLOSSARY. First give a 2-sentence summary of what my video says. Then a table of up to 15 key terms (topic words, product/app names, channel phrases): columns = Term | Decision (keep English / loanword / translate) | Target form | Why. Then STOP and ask me to confirm or edit the table. Continue only after I reply "approved".

STAGE 2 — DIRECT. Number every source line. Give a faithful line-by-line translation into <TARGET_LANGUAGE>, no creativity. Keep the line numbers identical to the source.

STAGE 3 — REFLECT. Re-read your stage 2 output line by line. List every line that: sounds written instead of spoken, carries a literal idiom transfer, uses terminology outside the approved glossary, or is over 14 words. For each, name the problem in one short phrase.

STAGE 4 — FINAL. Rewrite the full script in <TARGET_LANGUAGE> as spoken narration: short fragments, natural connectors, idioms adapted to native equivalents, tech words kept English per the glossary. No stage 2 artifacts, no bracketed notes except [emphasis] before stressed words and [short pause] where a breath belongs.

Rules: numbers stay Latin digits. Formality: [aap / tum]. Jokes and wordplay get rewritten to land in <TARGET_LANGUAGE>, never translated literally. At the end, list every place where you changed meaning (not just language) — if the list is empty, say so.
```

## How to Use the Outputs
- STAGE 4 is your target-language script — feed it to yt-voice for narration in that language
- STAGE 4 + timestamps → yt-subtitles for captions; yt-dub if you are replacing audio on an existing cut
- Save the approved glossary as `glossary-<language>.md` next to your project and paste it into every future run for that language
- For multi-audio uploads, translate title + description with the same glossary, then re-run yt-seo against the target language's real search phrasing — translated keywords are not target-language keywords

## When NOT to Use
- Do not use this to re-upload other creators' videos with new audio — that is content theft, not localization. Translate YOUR content, or content you have written permission to localize.
- Not for legal, medical or financial documents — use a certified human translator.
- Not for comedy whose humor depends on source-language wordplay, unless you accept a rewritten joke as the deliverable.
- Not as an SEO shortcut: translate the meaning first, then do fresh keyword research for the target language.

## Honest Limits
- Quality varies sharply by language pair: English-Hindi/Hinglish is strong; smaller regional pairs need a native-speaker read before publishing.
- The AI cannot judge cultural, religious or political sensitivity — that check is yours.
- STAGE 2 and 3 exist to make STAGE 4 better; skipping the reflection for speed brings back the translated-sounding lines.
- No timing awareness here: fitting a translation to a video timeline is yt-dub's job, caption timing is yt-subtitles' job.
- A translated upload does not inherit the original video's reach — treat the second language as a new SEO and retention project.
