# Changelog

All notable changes to creator-ai-stack.

## [1.2.0] - 2026-12-21

### Added
- **CLI** — `cli/creator-ai`, a zero-dependency (pure stdlib) workflow manager: `init` (config + output folders), `list`, `run --idea "topic" --steps ...` (extracts each skill's Copy-Paste Prompt, substitutes `{{IDEA}}/{{NICHE}}/{{CHANNEL}}/{{LANGUAGE}}/{{AUDIENCE}}` + always embeds a context line, organizes outputs per run with a RUN.md checklist), `calendar` (Sheets-ready content calendar CSV), `render` (delegates to the SVG helpers), `check` (environment report), `config`.
- **Config** — `cli/config.example.yaml` → flat `config.yaml` (niche, channel_name, language, audience, video_length, upload_interval_days).
- **Helper scripts** — `scripts/svg2png.sh` (rsvg-convert → inkscape → headless-chromium fallback chain), `scripts/svg2mp4.sh` (SVG → 1920×1080 MP4 via ffmpeg zoompan, no browser automation needed), `scripts/voice-setup.sh` (one-command CPU ChatTTS setup), `scripts/voice-test.py` (30-second Hinglish sanity test with the 4-point listen checklist).
- **Colab notebook** — `notebooks/voice-colab.ipynb`: free-GPU ChatTTS + free-tier comparison (Azure/ElevenLabs/XTTS) + FFmpeg finishing chain.
- **Onboarding** — `START_HERE.md` (10-minute first win, common mistakes, honest limits) and `docs/walkthrough-script.md` (ready-to-record 5-minute setup video script).
- **Docs** — `docs/prompt-tips.md` (customization + 5 follow-up replies + failure modes), `docs/languages.md` (Hinglish/Hindi/English/regional recipes + TTS language matrix), `docs/quality-rubrics.md` (strong-vs-weak per skill, /50 script rubric).
- **Examples** — two new niches: `examples/tech-earbuds-under-2000/` and `examples/cooking-5-minute-breakfast/`; plus `examples/before-after/` (raw prompt 19/50 vs stack 46/50 with traceability).
- **Community** — `CONTRIBUTING.md`, issue templates (Bug report / Skill idea / Result share), PR template with the zero-dependency checklist.
- **Tests** — `tests/test_skills.py`: 126-check structural suite (skills sections, prompt extraction, CLI behaviour end-to-end, calendar CSV, shell syntax, SVG XML validity, notebook JSON validity). Current status: **126 passed, 0 failed**.

### Changed
- README restructured: Start-Here pointer, box inventory, examples index, community section, honest-limits additions (illustrative-numbers rule), optional-attribution license note.
- CLI `run` always prepends a context line (idea + niche + channel + audience + language) so prompts stay strong even when a skill uses `<bracket>` placeholders.

## [1.1.0] - 2026-12-20

### Added
- **yt-visual** — thumbnail + animated B-roll generator as pure SVG code ("visuals as code"), zero image APIs, zero editors.
- **yt-voice** — AI voice humanization pipeline: humanized Hinglish script → TTS generation settings → FFmpeg audio chain → synced MP4.
- `examples/ai-video-kaise-banaye/` — complete real test package for the topic "AI se video kaise banaye": full video package, humanized script, TTS + FFmpeg pipeline, thumbnail SVG, animated B-roll SVG.
- Self-owned rewrite of every skill — all external skill-repo dependencies removed. The stack now depends only on this repo.

### Changed
- Installer (`scripts/install-all.sh`) now clones only this repository.

## [1.0.0] - 2026-12-19

### Added
- Initial release: 11 Tier 1 skills (yt-viral, yt-plan, yt-script, yt-package, yt-edit, yt-shorts, yt-seo, yt-chapters, yt-comment, yt-retention, yt-audit), yt-transcript (Tier 2), yt-studio (Tier 3), voice + niche templates, installer, landing page, WhatsApp sales kit.
