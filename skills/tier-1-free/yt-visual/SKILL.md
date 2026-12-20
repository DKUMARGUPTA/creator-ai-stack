---
name: yt-visual
description: Generate YouTube thumbnails and animated B-roll as pure SVG code — zero image APIs, zero editors, renders in any browser. Built on the "visuals as code" approach.
version: 1.1.0
---

# yt-visual — Visuals as Code

## Goal
Thumbnail-ready SVGs (1280×720) and looping animated B-roll SVGs (1920×1080) that you render in a browser and capture — no Photoshop, no Canva subscription, no image-generation API. The visual IS a code file you own and version-control.

## When to Use
- Thumbnail needed in the next 10 minutes
- B-roll for sections where you have no footage
- Consistent branded visuals across a series (same gradient + font system, new text)

## What You Need to Provide
1. Video topic + thumbnail text (≤4 words)
2. Brand colors (or say "pick for my niche" — tech = dark+orange, finance = navy+gold, vlog = warm)
3. Mood: bold / clean / dramatic / techy

## What You Get Back
1. `thumbnail.svg` — 1280×720: gradient background, one focal shape at the golden-ratio point, ≤4-word text at 110–150px with dark outline, right 22% kept clear (YouTube timestamp overlay)
2. `broll-<name>.svg` — 1920×1080: 3–5 shapes animated with `<animateTransform>` + CSS `@keyframes`, 6–12s infinite loop, dark overlay so any text stays readable

## Copy-Paste Prompt
```
Act as a visuals-as-code designer. Create SVG code (code, not images) for:
Topic: [TOPIC]  Thumbnail text: "[MAX 4 WORDS]"  Mood: [BOLD/CLEAN/DRAMATIC/TECHY]  Colors: [HEX LIST or "pick for niche"]

THUMBNAIL rules (1280×720):
- background: <linearGradient>, 2–3 stops, high contrast
- one focal <path>/<circle>/<polygon> near x≈800, y≈290 (golden ratio)
- text: <text> font-family="sans-serif" font-weight="900" font-size 110–150px, white fill, paint-order="stroke" stroke dark for outline
- keep right 22% clear for the YouTube timestamp
- under 60 elements total so it stays editable

B-ROLL rules (1920×1080):
- 3–5 animated shapes using <animateTransform type="translate|rotate|scale"> and CSS @keyframes
- 6–12 second infinite loop, slow and calm — never flickering
- a full-frame dark <rect> (opacity 0.2–0.35) so voiceover text stays readable
- optional <text> headline if I ask

Output: one complete <svg> code block per file, nothing else between blocks.
```

## How to Render
- **Thumbnail → PNG**: open the SVG in a browser at 100% zoom → screenshot. Or if you have Inkscape: `inkscape thumbnail.svg -o thumbnail.png -w 1280`
- **B-roll → MP4**: screen-record one full loop in the browser, trim in any editor. Frame-perfect option: render frames with a headless browser then `ffmpeg -framerate 30 -i frame%03d.png -c:v libx264 -pix_fmt yuv420p broll.mp4`

## Design System (keep a series consistent)
Reuse the same `<defs>` gradient block and text style across a series — change only the text and focal shape. Save your best thumbnail as `templates/thumbnail-base.svg` and duplicate it.

## Honest Limits
- Graphic/geometric style only — no photoreal faces or products. For those: shoot on phone or use an AI image tool, then apply THIS skill's text system on top.
- Keep ≤5 animated elements — SVG is not a video editor, complex scenes get heavy.
- Test every thumbnail at 120px wide before publishing; what reads at full size often dies when small.
