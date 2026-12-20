# Changelog

All notable changes to creator-ai-stack.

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
