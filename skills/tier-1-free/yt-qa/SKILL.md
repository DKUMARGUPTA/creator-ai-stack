---
name: yt-qa
description: Pre-publish GO/NO-GO gate — 10-point check before upload. Delivery promise, slideshow risk, hook recheck, audio, captions, metadata consistency, platform specs. Catches broken uploads before the public does.
version: 1.0.0
---

# yt-qa — Pre-Publish Quality Gate

## Goal
Upload button dabane se pehle ek structured gate. Ek FAIL check audience ko pehle dikhta hai aur aapko baad me — drop-off, dislike, "thumbnail jhoot tha" comments. Ye skill video ko publish se pehle 10 points par judge karta hai aur seedha verdict deta hai: GO ya FIX-FIRST.

## When to Use
- After yt-edit, before yt-package gets finalized and you hit upload
- Every video, first 10 videos especially — checklist becomes instinct
- Any video where you changed the title/thumbnail after the edit (promise drift risk)

## What You Need to Provide
1. Final title + thumbnail text
2. The script or transcript of the final cut
3. Edit facts: runtime, how much is b-roll vs face/screen, captions used or not, music used
4. Platform + format (YouTube long / Shorts / Reels)

## What You Get Back
1. **10-point gate report** — each check PASS / WARN / FAIL + the exact fix for anything not PASS
2. **GO / FIX-FIRST verdict** with the minimum fixes before upload
3. **Promise-vs-payoff line** — one sentence: what the title promises, what the video delivers, do they match

## The 10 Checks
1. **Delivery promise** — title/thumbnail ka promise video actually deliver karta hai?
2. **Slideshow risk** — kya >30% runtime ek hi static visual par hai? (zoom-hi-zoom = animated PPT)
3. **Hook recheck** — first 15 seconds re-scored on the 5 dimensions (curiosity/stakes/clarity/specificity/speed), /50
4. **Audio sanity** — silence spikes, clipping, music louder than voice, dead-air between sections
5. **Captions** — present, timed, and matching spoken words (Hinglish mangling check)
6. **Retention spikes** — pattern interrupt every 30-40s as planned in yt-plan?
7. **Metadata consistency** — title, description, chapters, tags all tell the same story as the video
8. **Platform specs** — Long 1920×1080 16:9 · Shorts/Reels 1080×1920 ≤60s · loudness around -14 LUFS · first frame not black
9. **CTA placement** — subscribe/CTA at ~70%, never inside the first 30s
10. **Legal line** — music/footage rights, claims phrasing (health/money), face/permission if someone else appears

## Copy-Paste Prompt
```
Act as a YouTube pre-publish QA gate. Judge this video before upload — be strict, release nothing broken.
Title: [TITLE]. Thumbnail text: [TEXT]. Platform: [LONG/SHORTS]. Runtime: [MM:SS].
Script/transcript of final cut: [PASTE]
Edit facts: b-roll % [X], static-visual % [Y], captions [YES/NO + source], music [SOURCE], face/screen % [Z].

Run all 10 checks, each PASS/WARN/FAIL with a one-line reason and an exact fix for anything not PASS:
1. DELIVERY PROMISE — does the video pay off the title/thumbnail promise within the stated time?
2. SLIDESHOW RISK — is more than 30% of runtime one static visual with only zoom/pan? Slideshow risk = FAIL.
3. HOOK RECHECK — score the first 15 seconds: curiosity, stakes, clarity, specificity, speed, /50. Below 35 = WARN.
4. AUDIO SANITY — silence spikes, clipping risk, music-vs-voice balance, dead air between sections.
5. CAPTIONS — present, synced, Hinglish words not mangled?
6. RETENTION SPIKES — pattern interrupt roughly every 30-40 seconds, as planned?
7. METADATA CONSISTENCY — title/description/chapters/tags match the actual video content?
8. PLATFORM SPECS — resolution/aspect correct, Shorts ≤60s, loudness ~-14 LUFS, first frame not black?
9. CTA PLACEMENT — CTA at ~70% mark, not in the first 30 seconds?
10. LEGAL LINE — music/footage rights, safe phrasing on health/money claims, visible people gave permission?

Then give: VERDICT — GO, or FIX-FIRST with the minimum list of fixes. No fix list longer than 5 items; rank by viewer impact.
Rules: FAIL on checks 1, 2 or 10 = automatic NO-GO. Do not soften a FAIL to a WARN.
```

## Output Format
10-row table (check / verdict / reason / fix), then verdict block.

## When NOT to Use
- Draft-stage videos — fix the plan first (yt-plan) instead of QA-ing a half edit
- Live streams and community posts — different gates entirely

## Honest Limits
- The AI judges from what you paste — it cannot watch your MP4. Audio levels are free to measure yourself: `ffmpeg -i final.mp4 -af loudnorm=print_format=summary -f null -` (and `scripts/subtitle-gen.sh` already timestamps captions).
- Specs like loudness are guidelines, not YouTube policy verbatim — the YouTube Help page is the final word.
- A PASS here means "publishable", not "viral". Packaging and topic decide reach; this gate only stops self-inflicted damage.
