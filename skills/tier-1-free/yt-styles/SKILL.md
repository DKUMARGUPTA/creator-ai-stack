---
name: yt-styles
description: Channel style playbooks — pick one of 4 complete visual/audio identities (palette, typography, b-roll, captions, music, thumbnail language) and lock it for consistency. Works with yt-visual and yt-edit.
version: 1.0.0
---

# yt-styles — Channel Style Playbooks

## Goal
Ek recognizable channel = ek repeated look. Har video naya font, naya color, naya caption style = viewer ko lagta hai channel alag hai. Ye skill 4 complete style playbooks deta hai — ek chuno, 10 videos tak lock karo, aur har asset (thumbnail, b-roll, captions, title cards) usi language me bane. Recognition is retention.

## When to Use
- New channel: pick your playbook BEFORE the first video
- Existing channel that feels "inconsistent": audit which playbook you accidentally are, then lock it
- Before running yt-visual / yt-edit: the playbook is their input

## What You Need to Provide
1. Niche + audience (viewer age band helps)
2. Production reality: face on camera / voiceover / screen recording
3. Where videos will live (YouTube long, Shorts-first, both)

## What You Get Back
1. **Playbook selection** — which of the 4 fits your niche + production style, with the reason
2. **Applied style sheet** — colors, typography, b-roll types, pacing, music profile, caption style, thumbnail composition, title-card style for YOUR next video
3. **Style lock card** — one short block to save in templates/, paste into every future yt-visual/yt-edit run
4. **Violations list** — the 3 things you probably do today that break consistency

## The 4 Playbooks

| | **CLEAN EDUCATOR** | **HIGH-ENERGY SHORTS** | **CINEMATIC STORY** | **DATA EXPLAINER** |
|---|---|---|---|---|
| Best for | teaching, tech reviews, how-to | motivation, facts, comedy, Shorts-first | vlogs, stories, documentary mood | finance, analysis, comparisons |
| Background | deep navy `#0D1B2A` | saturated gradient `#FF5E00`→`#FF2E63` | warm earth `#3E2C23` | charcoal `#12141C` |
| Text | white `#F5F7FA` | white + yellow `#FFD400` | cream `#F2E8DC` | white + green `#00C48C` / red `#FF5C5C` |
| Accent | electric blue `#2F6BFF` | hot pink `#FF2E63` | amber `#E8A87C` | teal `#00B4D8` |
| Typography | one bold sans, big titles | extra-bold sans, ALL-CAPS short words | serif titles, sans body | sans + mono for numbers |
| B-roll | screen recordings, demos, diagrams | punch-ins, quick cuts, text pops | slow pans, hands, environment, faces | animated bars/lines, big numerals |
| Pacing | steady, cut per point | cut every 1-2s, punch-in per beat | slow, let shots breathe | medium, one visual per stat |
| Music | none or soft lo-fi under voice | trending beat, cut-synced | ambient score, low | minimal pulse |
| Captions | white on dark box, medium size | huge yellow words, word-pop | small cream, bottom third | clean white, number emphasis |
| Thumbnail | face left + object right, 3-4 words | face + huge 3-word text, high saturation | mood photo + small overlay text | ONE big number or % |

## Copy-Paste Prompt
```
Act as a channel art director. Assign and apply a style playbook.
Niche: [NICHE]. Audience: [AUDIENCE + AGE BAND]. Production: [FACE/VOICEOVER/SCREEN]. Main surface: [LONG/SHORTS/BOTH].

Choose one of these four playbooks: CLEAN EDUCATOR, HIGH-ENERGY SHORTS, CINEMATIC STORY, DATA EXPLAINER.

Give me:
1. SELECTION — the chosen playbook + one honest reason why it fits my niche and production reality.
2. APPLIED STYLE SHEET — for my next video: exact palette (background/text/accent with hex codes), typography roles, 5 b-roll shot types I can actually shoot in my setup, pacing rule, music profile, caption style, thumbnail composition, title-card look. Hinglish text styling where relevant.
3. STYLE LOCK CARD — compress everything into a single reusable block (max 120 words) I will paste into every yt-visual / yt-edit / thumbnail run from now on.
4. VIOLATIONS — the 3 inconsistencies typical for my niche that kill recognition, and the one-line rule that fixes each.

Rules: every choice must be achievable with free tools (SVG thumbnails, ffmpeg edits, free music libraries). No "get a designer". Hex codes mandatory — vague words like "vibrant" are banned.
```

## Output Format
Four numbered blocks. Style lock card in a fenced block so it copies cleanly.

## When NOT to Use
- One-off collabs or event videos where the host sets the style
- Don't switch playbooks between videos for variety — that is exactly the inconsistency this skill exists to kill. Re-decide only after 10 videos of data.

## Honest Limits
- A playbook is a decision framework, not a renderer — yt-visual draws the SVG assets in these colors, your editor implements the pacing.
- Hex colors on thumbnails render differently across screens — always check the exported PNG at phone brightness.
- Consistency beats polish: a simple look repeated 20 times builds more recall than a beautiful look you change every week.
