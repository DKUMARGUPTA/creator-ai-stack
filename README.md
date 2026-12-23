# creator-ai-stack

**Your free AI content team for YouTube — 100% self-owned, no install, no server.** Everything runs in your browser; text and video files are generated client-side via the free tiers of external services (OpenRouter for scripts, Pollinations for images, Google TTS via an open proxy + optional ElevenLabs for voice) — so those features need internet and inherit those free-tier limits. Honest limits are written on every page.

Built by **Deepak Kumar** for Indian YouTube creators, small businesses and agencies.

22 copy-paste-ready skills that run the full YouTube pipeline:
find viral ideas → research → plan → script → package → edit → QA gate → shorts → SEO → chapters → comments → retention → audit → visuals → styles → voice → translate → subtitles → dub.

> **New here? Start with [START_HERE.md](START_HERE.md) — first output in 10 minutes.**

---

## Quick Start

```bash
git clone https://github.com/DKUMARGUPTA/creator-ai-stack.git
cd creator-ai-stack
python3 cli/creator-ai init        # config + output folder
python3 cli/creator-ai run --idea "your topic"   # first pipeline
```

Skills-only setup (for Claude Desktop / Claude Code):

```bash
bash scripts/install-all.sh
```

Restart Claude. Then just say:

> "Use yt-viral to find 10 video ideas for my channel."

Or skip install: open any `SKILL.md`, copy the **Copy-Paste Prompt** section, paste it into Claude/ChatGPT with your topic. Done.

---

## The 22 Skills

| Skill | Tier | What it does | Needs |
|---|---|---|---|
| yt-viral | 1 | Outlier-based viral idea finder + 21 hook formulas + 5-dim hook scoring | Nothing |
| **yt-research** | 1 | Research brief before scripting: 5 verified data points, real audience questions, competitor gap, trend check, fact-risk list | Nothing |
| yt-plan | 1 | Turn one idea into a full video plan (angle, structure, b-roll) | Nothing |
| yt-script | 1 | Spoken Hinglish scripts that hold retention | Nothing |
| yt-package | 1 | Titles, thumbnail text, description, tags, end screen | Nothing |
| yt-edit | 1 | Edit notes: cut list, b-roll map, pacing, captions | Nothing |
| **yt-qa** | 1 | Pre-publish GO/NO-GO gate: delivery promise, slideshow risk, hook recheck, audio/captions, platform specs, legal line | Nothing |
| yt-shorts | 1 | Long video → 3 looped Shorts scripts | Nothing |
| yt-seo | 1 | Keyword research + metadata optimization | Nothing |
| yt-chapters | 1 | Validated chapters (0:00 start, ≥3, each ≥10s) | Nothing |
| yt-comment | 1 | Comment reply system + pinned comment + community posts | Nothing |
| yt-retention | 1 | Retention drop diagnosis + fixes | Nothing |
| yt-audit | 1 | 10-point channel audit, scored | Nothing |
| **yt-visual** | 1 | Thumbnails + animated B-roll as pure SVG code ("visuals as code") | Nothing |
| **yt-styles** | 1 | 4 channel style playbooks (Clean Educator / High-Energy Shorts / Cinematic Story / Data Explainer): hex palette, typography, b-roll, captions, thumbnail language + Style Lock Card | Nothing |
| **yt-voice** | 1 | Human-sounding AI voice: humanized script → TTS settings → FFmpeg chain | Local TTS engine |
| **yt-translate** | 1 | Glossary-first, three-pass translation into a second Indian language (spoken style, tech words stay English) | Nothing |
| **yt-subtitles** | 1 | Broadcast-standard captions: line/reading-speed rules + script / transcript / SRT workflows | Nothing (helper: audio file) |
| **yt-dub** | 1 | Fit-to-slot dubbing: trim each line to its time slot, TTS-clean, ffmpeg mix over ducked original | Local TTS + ffmpeg |
| yt-transcript | 2 | Transcript intelligence: teardown + rewrite angles | Paste transcript |
| yt-reference | 2 | Winning-video remix: pattern extraction + why it worked, 2-3 original concepts for your channel, copy-risk check | Paste transcript |
| yt-studio | 3 | Your real channel data via your own Google Cloud project | Google OAuth |

Tier 1 = zero API keys, zero MCP servers. Tier 2 = paste-in transcript. Tier 3 = your own OAuth project (free quota 10,000 units/day).

---

## What's in the box (beyond the skills)

| Path | What it is |
|---|---|
| `cli/creator-ai` | Zero-dependency CLI: `init` / `list` / `run` / `calendar` / `render` / `check`. Fills prompts from `config.yaml`, organizes outputs, generates a Sheets-ready content calendar. See [cli/README.md](cli/README.md). |
| `scripts/svg2png.sh` + `scripts/svg2mp4.sh` | One-command SVG → PNG and SVG → MP4 (Ken Burns) converters with tool fallbacks |
| `scripts/voice-setup.sh` + `scripts/voice-test.py` | One-command local TTS (ChatTTS) setup + 30-second Hinglish sanity test |
| `scripts/subtitle-gen.sh` | One-command local captions: audio/video → `.srt` with real timestamps (faster-whisper, CPU) |
| `skills.html` | **Skill Library — web + offline.** Every skill's full copy-paste prompt in one self-contained page: search box, tier filters, per-skill copy buttons. Served on the site for online use; save the page and it works with zero internet (no CDN, no fonts, no external assets). |
| `ai.html` | **AI Studio + Video Forge + Free AI APIs — one click.** The AI Studio lets any non-technical user paste their free OpenRouter key and generate full video scripts, 10 viral ideas, SEO packs, thumbnail concepts, TTS-ready voice-overs and 7-day content plans right on the page — 4 numbered steps, no coding, key stored only in the browser (requests go straight to OpenRouter, auto-verified against the `/key` endpoint on save), plain-language error messages backed by a live failure-diagnosis engine (wrong Base URL → one-click reset; invalid key; ad-blocker/VPN detection), and a built-in "Live list refresh" for the current `:free` model IDs (re-verified 2026-12-22, 12 live). Output streams live into the page (first tokens in ~10-40s), with a hard 180s timeout, a working Cancel button and a live elapsed timer — the request can never hang silently. **Video Forge generates real video files in the browser**: script lines → scenes → Pollinations AI images → canvas recording (Ken Burns motion + captions + optional mic voice-over) → downloadable WebM/MP4 (9:16, 16:9, 1:1), zero install. Also on the page: a zero-signup AI image generator, the MoneyPrinterTurbo full-video-automation guide (desktop app / Colab / `pip install mpt`) plus 15 hand-picked free AI APIs (script, image, video-gen, voice, captions, offline) with verified free-tier facts, honest limits, OpenAI-compatible base URLs, $0 model IDs and direct "Get API Key" links — each mapped to the video-pipeline skill it serves. Data source: [KhairallahA/awesome-free-ai](https://github.com/KhairallahA/awesome-free-ai) (MIT, claims verified against provider pricing pages 2026-12-15). Same zero-CDN single-file promise: save it and it opens offline. |
| `llms.txt` | Machine-readable project summary for AI assistants and crawlers — ChatGPT/Claude/Perplexity can answer "what is creator-ai-stack" from it. |
| `scripts/build-library.py` | Regenerates `skills.html` from `skills/**/SKILL.md` (stdlib only, deterministic) — run it after adding or editing a skill |
| `notebooks/voice-colab.ipynb` | Free GPU voice on Google Colab + free-tier comparison (Azure / ElevenLabs) |
| `docs/prompt-tips.md` | How to customize prompts + the 5 follow-up replies that fix weak output |
| `docs/languages.md` | Hindi / English / regional language support + TTS engine matrix |
| `docs/quality-rubrics.md` | Strong vs weak output per skill, scored — plus the /50 script rubric |
| `docs/localization-guide.md` | Second-language strategy, localization pipeline, language matrix, Hinglish ASR warning |
| `docs/walkthrough-script.md` | Ready-to-record 5-minute setup video script |
| `tests/test_skills.py` | Zero-dependency structural test suite (`python3 tests/test_skills.py`) |
| `templates/` | Voice + niche-profile templates to fill once |

---

## Free AI APIs — Ek Click Me Lo

Video banane ke liye jo bhi AI chahiye — script, thumbnail images, AI video clips, voice, captions — `ai.html` pe 15 verified free options hain, sab "Get API Key" one-click links ke saath:

- **AI Studio (in-site):** apni OpenRouter key paste karo — script, 10 viral ideas, SEO pack, thumbnail concepts, voice-over script, 7-din plan — sab `ai.html` par hi generate hota hai. Key sirf aapke browser me save hoti hai, save karte waqt OpenRouter se verify hoti hai, har request seedha OpenRouter ko jata hai. Model IDs re-verified 2026-12-22 (GLM 5.3 · Gemma 4 · Nemotron — 12 `:free` models live), "Live list refresh" button built-in. Output streaming ke saath live likhta dikhta hai (pehle tokens ~10-40s me) — 180s hard timeout + Cancel button, aur fail hone par live diagnosis engine asli wajah batata hai (galat Base URL, invalid key, ya ad-blocker). Studio TEXT banata hai — video file ke liye Video Forge.
- **Video Forge (in-site, `ai.html` #forge):** script ki har line = ek scene — browser me hi AI images (Pollinations, bina key) + captions + zoom motion + aapki mic voice ko canvas recorder se `.webm`/`.mp4` video file me convert karta hai. Shorts 9:16 / 16:9 / 1:1, 1-12 scenes, preview + one-click download. Zero install, zero key.
- **MoneyPrinterTurbo (full automation, laptop/Colab):** topic do — poora MP4 khud: script (aapki OpenRouter key), free Pexels/Pixabay stock video footage, free Edge TTS voice-over (bina key), subtitles + background music. Desktop app download, Google Colab, ya Python 3.11+ pe `pip install mpt` → `mpt webui`. Guide `ai.html` #mpt card me.
- **Zero signup:** Pollinations image generator page pe hi chalta hai — prompt likho, thumbnail/B-roll image ready, koi key nahi.
- **Scripts (LLM):** Google AI Studio (Gemini 3.8 Flash) · Groq · OpenRouter `:free` models · Z.ai GLM Flash · ModelScope (43 $0 endpoints) · NVIDIA NIM (33 $0 endpoints) · Cloudflare Workers AI (10K Neurons/day).
- **AI video clips:** Vercel AI Gateway — $5 free credits har month, no card: WAN 3.0, Kling 2.6, Veo 3.1 fast, Seedance.
- **Voice:** ElevenLabs (10k credits/month) · Cartesia (20K credits/month) · Gemini TTS via gateway.
- **Captions:** AssemblyAI (185 hrs free) · Deepgram ($200 credit, no expiry).
- **Offline:** Ollama · LM Studio · Jan — localhost OpenAI-compatible servers, internet ke bina.

Har card pe honest limits (rate caps, card requirement, commercial-use rules) aur ek `proof` link provider ke apne pricing page pe. Free tiers change hote hain — use se pehle proof link ek baar khol lo.

---

## Why 100% Self-Owned

- Every skill is written and maintained in this repo. No forks, no external skill repos, no third-party attribution.
- The audio pipeline (yt-voice) and the visual generator (yt-visual) were built from scratch for the Hinglish creator workflow.
- Install script clones only THIS repo. Your stack stays yours.
- Free cloud options (Colab, Azure free tier) are suggested but never required.

---

## Proven Workflow (use in this order)

```
yt-viral → yt-research → yt-plan → yt-script → yt-voice (narration) → yt-visual (thumbnail + b-roll)
        → yt-edit → yt-qa (GO/NO-GO gate) → yt-package → yt-seo → yt-chapters → yt-shorts
        → after upload: yt-comment → yt-retention → yt-audit
        (one-time: yt-styles locks the channel look — feeds yt-visual and yt-edit)

Idea from a winning video: yt-reference → yt-transcript teardown → yt-plan → (same pipeline)
Second language: yt-translate → yt-voice → yt-subtitles → yt-dub → yt-seo (target-language keywords)
```

Worked examples, multiple niches:

- [`examples/ai-video-kaise-banaye/`](examples/ai-video-kaise-banaye/) — full package, humanized script, TTS + FFmpeg audio pipeline, thumbnail SVG, animated B-roll SVG
- [`examples/tech-earbuds-under-2000/`](examples/tech-earbuds-under-2000/package.md) — budget tech review niche
- [`examples/cooking-5-minute-breakfast/`](examples/cooking-5-minute-breakfast/package.md) — quick-recipe niche
- [`examples/before-after/`](examples/before-after/comparison.md) — same topic, without vs with the stack, scored 19/50 → 46/50

---

## Community

- **Share your results:** open a **Result share** issue (template provided) — best outputs get featured in examples.
- **Contributing:** read [CONTRIBUTING.md](CONTRIBUTING.md) — bug reports with real outputs, skill ideas, doc fixes all welcome. PR checklist included.
- Issue templates: Bug report · Skill idea · Result share. Discussions tab: enable in Settings → General.

---

## Honest Limits

- Skills are process + prompts, not magic: output quality follows input quality.
- yt-visual makes graphic/geometric visuals, not photoreal images — for faces and products use a camera or an AI image tool, then overlay this text system.
- yt-voice designs the pipeline; you still need a local TTS engine (`bash scripts/voice-setup.sh`), the Colab notebook, or Azure's free neural tier.
- Localization is prompt-strong but lip-sync-zero: dubbed audio needs cutaways and b-roll to cover mouth movement (playbook in yt-dub's limits).
- yt-studio uses YOUR Google Cloud project — review Google's API terms yourself.
- No skill guarantees views. They remove guesswork, not work.
- Example numbers in docs are illustrative unless marked as real; never publish measurements you did not take.

---

## Free Forever

This stack is 100% free — no paid tiers, no Done-For-You plans, no contact funnel. Every skill, the CLI, the helper scripts, the web Skill Library and the offline file cost ₹0, always. Under the MIT license you may still build and sell your own services on top of it — but this repo itself sells nothing and asks for nothing.

## Use It Online or Offline — Both Free

- **Online:** the deployed site serves `index.html` (landing page), `skills.html` (Skill Library), `videos.html` (40 video examples) and `ai.html` (AI Studio + free AI APIs + zero-signup image generator) — search, filter, copy and generate from the browser, no login.
- **Offline, one file:** open the Skill Library page and save it (Ctrl/Cmd+S). The saved file IS the whole library — double-click it later; everything works without internet, including search and copy buttons.
- **Offline, full stack:** clone the repo or grab the ZIP — skills, CLI, scripts, docs, examples and tests all run locally.
- Adding or editing a skill? Regenerate the page with `python3 scripts/build-library.py` — every card is rebuilt straight from the SKILL.md files, so the library can never go stale.

## License

MIT © Deepak Kumar. Free to use, remix, and build services on. Attribution optional — a "made with creator-ai-stack" note is appreciated, never required.
