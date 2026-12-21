# Quality Rubrics — what strong vs weak output looks like, per skill

This fixes the "no measure of consistency" gap. Two uses:

1. **Self-check:** score your output before acting on it.
2. **Before/after proof:** score the raw version, run the skill, score again (see examples/before-after/).

## Universal script rubric (yt-script / yt-shorts) — /50

| Dimension | / | Weak looks like | Strong looks like |
|---|---|---|---|
| Hook | 15 | greeting, topic announcement, slow build | first 7s: number, stake, or contradiction — no warm-up |
| Specificity | 10 | "kai saari apps", "bahut achha", unnamed tools | named tools, prices, counts: "Anchor, 0 rupaye, 20 cm" |
| Spoken-ness | 10 | connectors: "jo ki", "iske alaava", "thereafter" | read-aloud passes; ≤3 fillers per 100 words; one natural stumble kept |
| Structure | 10 | random order, no beats | spike every 25-40s, steps ordered by user's failure point |
| CTA | 5 | "like & subscribe" | asks for input AND promises a return (feedback, next video) |

Anchor: raw-prompt baseline scores ~19/50 (examples/before-after/before-script.md); stack output scores ~46/50 (after-script.md). Anything under 30 → rerun with docs/prompt-tips.md follow-ups.

## Hook scoring (yt-viral) — 5 dims × 10

Curiosity (open loop?) · Stakes (what happens if you ignore?) · Clarity (one listening, fully understood?) · Specificity (numbers/names?) · Speed (words per second — can it be said in 7s?). Score ≤35 = rewrite; 40+ = usable; 44+ = lead hook. Scores are RELATIVE — compare within one run.

## Idea quality (yt-viral) — pass/fail checks

- Outlier ratio stated (views ÷ channel median) — no number, no idea
- Angle is falsifiable ("cost myth is wrong" vs "podcast is popular")
- Fits YOUR niche profile (templates/niche-profile.md filled)
- You can honestly deliver the promise in the title

## Package quality (yt-package / yt-seo)

| Check | Weak | Strong |
|---|---|---|
| Title | topic-shaped ("Podcast kaise start kare") | outcome+obstacle ("...bina mic, 0 rupaye") |
| Title searchability | clever but zero search match | main keyword in first 40 chars |
| Thumbnail brief | 3+ competing messages | ONE face/subject + ≤4 words + readable at 120px wide |
| Description | 2 lines | first 2 lines = search pitch; chapters included |
| Tags | 1-2 broad terms | 10-15: mix of broad + long-tail + misspellings |

## Chapters (yt-chapters) — hard pass/fail

Starts 0:00 · ≥3 chapters · each ≥10s · names describe content (not "Part 1"). All 4 or it fails — no partial credit; YouTube hides invalid chapters entirely.

## Retention diagnosis (yt-retention)

| Drop point | Weak conclusion | Strong conclusion |
|---|---|---|
| 0-15s | "hook accha nahi tha" | names the promise-delay: "payoff tease came at 0:22 — move to 0:08" |
| mid-video | "log bore ho gaye" | maps drop to a specific beat: "test 2 had no SPIKE for 55s — add verdict line" |
| end | normal | separates CTR loss vs end-card jump — different fixes |

Any diagnosis without a named timestamp + a moved/added element is not a diagnosis.

## Voice output (yt-voice) — 4-point listen test

1. Pauses feel human (no machine-gun sentences) 2. Pitch varies (not monotone) 3. Hinglish rhythm sounds like a person 4. Speed OK at 1.0-1.05x. 4/4 = render full; ≤2/4 = fix script humanization FIRST, settings second.

## Visual output (yt-visual)

- Thumbnail readable at 120×68 px (shrink it — if unreadable, font size up, elements down)
- One focal point at ≈ x800,y290 (golden-ratio zone); right 22% kept clear for the timestamp
- ≤60 elements (thumbnail) / ≤5 animated elements (b-roll); animate only transform/opacity

## Consistency testing (repo-level)

`python3 tests/test_skills.py` validates structure (every skill has required sections, prompts extract cleanly, SVGs parse, installer compiles). Output-quality consistency = the rubrics above; there is no automated judge for taste — that check is yours, deliberately.
