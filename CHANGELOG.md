# Changelog

All notable changes to creator-ai-stack.

## [1.3.0] - 2026-12-21

### Added
- **Localization vertical** — three new Tier 1 skills:
  - **yt-translate** — glossary-first three-pass translation (approved glossary → direct → reflection → spoken-style final rewrite); tech words stay English, numbers stay Latin digits, Hinglish mode, regional-language guidance, per-language glossary file practice.
  - **yt-subtitles** — broadcast caption rules (2 lines max, ~42 chars/line Latin / ~35 Devanagari, under ~16 chars/sec, 1–7 s cues, split at punctuation, no orphan words) with three workflows: script-to-cue, raw-transcript-to-cue, and machine-SRT cleanup.
  - **yt-dub** — fit-to-slot dubbing: slot table → trim each line to its time slot (fillers and visual-redundancy cut, meaning kept, speed ceiling 1.2x/1.4x) → TTS text cleaning → per-slot audio on the yt-voice engine → ffmpeg recipe (adelay+apad slot locking, sidechaincompress ducking, loudnorm −14 LUFS).
- **`scripts/subtitle-gen.sh`** — one-command local captions: audio/video → `.srt` with real timestamps via faster-whisper (CPU, int8, `SUB_MODEL` selectable, explicit language-code arg). Includes the Hinglish mixed-language warning, codec-failure fallback tip, and yt-subtitles MODE C as the next step.
- **`docs/localization-guide.md`** — second-language strategy table (dubbed re-upload vs multi-audio vs separate channel), the localization pipeline in stack order, language practicality matrix, Hinglish ASR warning, glossary-file template, worked Hinglish → Hindi flow.
- **Tests** — suite extended for the three new skills and the helper script; status now **144 passed, 0 failed**.

### Changed
- README: 18-skill table, second-language workflow loop, box-inventory rows for `subtitle-gen.sh` and the localization guide.
- CLI `list` / `run` pick up the three new skills automatically (no CLI code change needed).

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
