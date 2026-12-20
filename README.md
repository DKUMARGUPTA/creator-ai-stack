# creator-ai-stack

**Your free AI content team for YouTube — 100% self-owned, zero external dependencies.**

Built by **Deepak Kumar** for Indian YouTube creators, small businesses and agencies.

13 copy-paste-ready Claude skills that run a full YouTube pipeline:
find viral ideas → plan → script → package → edit → shorts → SEO → chapters → comments → retention → audit → visuals → voice.

---

## Quick Start

```bash
git clone https://github.com/DKUMARGUPTA/creator-ai-stack.git
bash creator-ai-stack/scripts/install-all.sh
```

Restart Claude. Then just say:

> "Use yt-viral to find 10 video ideas for my channel."

Or skip install: open any `SKILL.md`, copy the **Copy-Paste Prompt** section, paste it into Claude/ChatGPT with your topic. Done.

---

## The 15 Skills

| Skill | Tier | What it does | Needs |
|---|---|---|---|
| yt-viral | 1 | Outlier-based viral idea finder + 21 hook formulas + 5-dim hook scoring | Nothing |
| yt-plan | 1 | Turn one idea into a full video plan (angle, structure, b-roll) | Nothing |
| yt-script | 1 | Spoken Hinglish scripts that hold retention | Nothing |
| yt-package | 1 | Titles, thumbnail text, description, tags, end screen | Nothing |
| yt-edit | 1 | Edit notes: cut list, b-roll map, pacing, captions | Nothing |
| yt-shorts | 1 | Long video → 3 looped Shorts scripts | Nothing |
| yt-seo | 1 | Keyword research + metadata optimization | Nothing |
| yt-chapters | 1 | Validated chapters (0:00 start, ≥3, each ≥10s) | Nothing |
| yt-comment | 1 | Comment reply system + pinned comment + community posts | Nothing |
| yt-retention | 1 | Retention drop diagnosis + fixes | Nothing |
| yt-audit | 1 | 10-point channel audit, scored | Nothing |
| **yt-visual** | 1 | Thumbnails + animated B-roll as pure SVG code ("visuals as code") | Nothing |
| **yt-voice** | 1 | Human-sounding AI voice: humanized script → TTS settings → FFmpeg chain | Local TTS engine |
| yt-transcript | 2 | Transcript intelligence: teardown + rewrite angles | Paste transcript |
| yt-studio | 3 | Your real channel data via your own Google Cloud project | Google OAuth |

Tier 1 = zero API keys, zero MCP servers. Tier 2 = paste-in transcript. Tier 3 = your own OAuth project (free quota 10,000 units/day).

---

## Why 100% Self-Owned

- Every skill is written and maintained in this repo. No forks, no external skill repos, no third-party attribution.
- The audio pipeline (yt-voice) and the visual generator (yt-visual) were built from scratch for the Hinglish creator workflow.
- Install script clones only THIS repo. Your stack stays yours.

---

## Proven Workflow (use in this order)

```
yt-viral → yt-plan → yt-script → yt-voice (narration) → yt-visual (thumbnail + b-roll)
        → yt-edit → yt-package → yt-seo → yt-chapters → yt-shorts
        → after upload: yt-comment → yt-retention → yt-audit
```

Full worked test with the topic "AI se video kaise banaye": see
[`examples/ai-video-kaise-banaye/`](examples/ai-video-kaise-banaye/) — complete package, humanized script, TTS + FFmpeg audio pipeline, thumbnail SVG, animated B-roll SVG.

---

## Honest Limits

- Skills are process + prompts, not magic: output quality follows input quality.
- yt-visual makes graphic/geometric visuals, not photoreal images — for faces and products use a camera or an AI image tool, then overlay this text system.
- yt-voice designs the pipeline; you still need a local TTS engine (ChatTTS / Coqui XTTS v2) or Azure's free neural tier.
- yt-studio uses YOUR Google Cloud project — review Google's API terms yourself.
- No skill guarantees views. They remove guesswork, not work.

---

## Business Use

Selling this as a service? `whatsapp-templates.md` has the full client funnel (Day 0/1/3/7 follow-ups, HELP/CALL/STOP handling, compliance) and `index.html` is a ready landing page — put your own price tags on it.

## License

MIT © Deepak Kumar
