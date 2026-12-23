# Changelog

All notable changes to creator-ai-stack.

## [1.9.2] - 2026-12-23

### Hardening round — AI Studio P0 fixes + Video Forge background-safe engine

Research base: reverse-engineered [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (progress-phase model, per-scene timing, provider-retry patterns) and [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (21-hook formula scorer, hook-first script rules). Both MIT. Everything re-implemented from scratch in vanilla JS for the browser — no code copied.

### Added (ai.html)
- **Hook scorer (`vfHookScore`) — yt-script ka browser port.** 10 classic hook formulas (Statistic, Mistake, Time Claim, Big Number, Direct Address, Curiosity Gap, Warning, Proof/Result, Comparison, Goal/Challenge) matched by regex on scene 1 / first output line; 0-50 score with an intro-style penalty ("dosto, aaj hum baat karenge" type openings = dead hook). Surfaces in three places: Forge Live console log after the script lands ("🎯 Hook check (scene 1): 38/50 (Statistic + Time Claim)"), AI Studio's Script Writer stat line after generate, and the manual-forge finish message.
- **Live tab-title status.** Browser tab shows `46% · Step 3/4 — Video Forge` through every phase, `✅ Video ready — Video Forge` on completion; original title restored on fail/cancel. Users can switch tabs and still track the run.
- **Adaptive per-scene ETA.** The console ETA no longer uses the naive elapsed-ratio formula: voice and image loops record completed-scene durations (`OCUI.sceneT` / `OCUI.imgT`), then ETA = remaining scenes × running average (+ fixed record tail); recording phase shows the exact countdown (`OCUI.etaFixed`).
- **Per-scene time badges.** Every AI-image cell shows its fetch duration in seconds (e.g. `14.2s`), uploaded photos get a 📸 badge; photo loading now also moves the progress bar.

### Fixed (ai.html)
- **Background-tab recording freeze — the big one.** Both recording loops (One-Click and manual forge) were `requestAnimationFrame`-driven; switching tabs froze canvas frames while the scheduled WebAudio track kept playing → frozen video / desync. Both loops now run on a **Blob-URL Web Worker tick** (`vfWorkerTick`, 33 ms — worker timers are not background-throttled) with an rAF fallback for browsers that block blob workers. Tab switch mid-recording is now safe, and the tips/notes copy was updated to say so.
- **Console progress bar was dead for ~90% of the pipeline.** `ocSet()` only updated the thin inline bar; the big console bar + % + ETA only moved during the record phase. `ocSet(pct,…)` now mirrors into `ocPct()` so Script/Voice/Images phases drive the console bar, % label, tab title and ETA live.
- **One-Click LLM prompt-echo bug.** `ocLLMScript()` appended the model's `reasoning` field to the content before JSON parsing — reasoning models' chain-of-thought (with echoed prompt fragments) poisoned `ocParseJSON`'s brace extraction and pushed good scripts to the DEMO-template fallback. Content is parsed first now; `reasoning` is only consulted as a last resort.
- **Studio output echo.** `stripEcho()` sanitizes the final streamed output: strips wrapping code fences, leading `Assistant:/Output:` labels and "You are …" instruction echoes before the Copy-able box is finalized.
- **Custom-provider keys mis-verified.** Saving a Groq/Z.ai key with an Advanced Base URL still ran OpenRouter's `/key` verify → scary "key ACCEPT NAHI KI" error for a valid key. `verifyKey()` now checks the configured base: non-OpenRouter bases skip `/key` and tell the user to confirm via Generate; `saveKeyUI()`'s sk-or- warning also adapts.
- **Network glitch = dead run.** A transient fetch failure in Studio generate went straight to the diagnostic message. Now one automatic retry after 2.5 s (30 s cooldown), and the mid-stream drop message no longer claims "Aapne cancel kiya" when the network actually broke ("Network beech me toot gaya").
- **Live model list could hang forever** — `/models` fetch now has a 15 s AbortController like every other call.
- **Page-level horizontal overflow at 375 px.** The Video Mapping table (430 px wide) pushed the whole page sideways on phones. Tables are now `display:block; overflow-x:auto` — they scroll inside their own box instead.

### Verified
- Headless-Chrome suite (`tests/test_forge_console.js`) extended to 47 asserts, all green, zero page errors: the original 37 plus hook-scorer scoring/penalty/short-flag, stripEcho (fence/label/echo), echo-wrapped JSON parse, blob-worker tick creation, ocSet→console-bar/title mirroring, done-title, table scrollability and the 375 px no-overflow check. Unit-tested `vfHookScore`/`stripEcho`/`ocParseJSON` in Node as well.

## [1.9.1] - 2026-12-23

### Added
- **Forge Live console (`ai.html` #forge) — the wait is now the feature.** The One-Click Video Forge takes ~3-6 minutes (each AI image needs 10-30 s), and until now the only feedback was one thin 8 px bar and a single status line — users had no idea what was happening in the background and left. The new full-width live console (below the forge grid, zero CDN, pure CSS + JS) shows every step as it happens:
  - **4 stage chips** (Script → Voice → Images → Video) with pulsing-amber "on", green "done" and amber "warn" states, mirrored to every pipeline transition.
  - **Big animated progress bar** (14 px, gradient shimmer) with % label, **elapsed timer** and a **live ETA** ("~2:10 baaki") recomputed at every progress update; honest "~3-6 min" estimate while progress ≤ 6 %.
  - **"Now" line** with spinner describing the exact current action in Hinglish ("Scene 3/5 ki AI image Pollinations se ban rahi hai — 10-30 sec lagte hain…").
  - **Scene strip** — one 16:9 cell per scene that flips through pending → working (pulsing ring) → done (green ring + real **thumbnail preview** of the generated image, drawn to a canvas dataURL, no second network fetch) or fail (red ring). Voice-done scenes get a 🎙 badge.
  - **Live log** — timestamped ([m:ss]) mono log of every pipeline event: script source (LLM vs template fallback), per-scene voice source + failures, per-image fetch/retry/success with duration, audio track mix status, recording countdown; capped at 40 entries with autoscroll.
  - **Engagement tips rotator** — a new creator tip every 9 s (thumbnail text overlay, 3-second hook, A/B testing, :free rate limits, "tab band mat karo — canvas background me frames draw karta hai") so the wait itself teaches something.
- **Cancel + failure states** land in the console too: cancel paths, recorder-start failure and the template-script fallback all flip the console to a red/amber "fail" state with a Hinglish reason instead of silently resetting.

### Fixed (external-review round, same day)
- **Hinglish/Hindi voice accent — root fix.** Roman-script Hinglish narration went to Google TTS as `tl=en`, so Hindi words came out in an English accent. `ocSceneAudio()` now takes the script language: Hinglish and Hindi both get `tl=hi` (the Hindi voice reads Roman text correctly — verified live), `tl=en` only for English scripts. On top, the LLM script prompt now asks for a per-scene `tts` field — the narration rewritten in Devanagari for Hinglish — and TTS speaks that field when present (cleaner pronunciation for both free Google TTS and ElevenLabs) while the on-screen captions stay Roman Hinglish.
- **Voice modes replace the single checkbox.** "AI voiceover chahiye" became a 3-way Voice mode select: **AI voice** (default, as before), **Meri mic voice** (mic permission → your live narration is recorded onto the video; 6 s per scene; 100% reliable, no proxy, and the most original content you can add), and **silent captions-only**. Mic permission denied → the pipeline logs a warning and falls back to silent instead of failing.
- **Template fallback is now labeled DEMO.** When no AI key exists (or the LLM call fails), the status line, console log and the final message all say the script is a built-in demo template with no real facts — "Manual mode me apna content jodo ya free key daalo" — instead of passing template filler off as a script.
- **Your own photos + optional Pollinations token.** Advanced options in the One-Click Forge: upload your own images (used for Scene 1, 2, 3… in order; scenes without one still get AI images — faster, fully reliable, and it sidesteps the anonymous Pollinations rate limit entirely; video clips are not supported and the UI says so). An optional Pollinations token (stored browser-only in `cas_poll_token`) is appended to every image URL in the instant generator and both forge paths; copied/share URLs deliberately omit it.
- **install-all.sh installed 21 of 22 skills** — `tier-2-transcript/yt-reference` was never copied. Fixed; the echo count now says 16+3.
- **"Zero external dependencies" claim corrected** in the README: the stack is self-owned with no install, but images (Pollinations), free voice (Google TTS via an open proxy) and optional ElevenLabs are external free-tier services — the README now says exactly that and points at the in-page honest-limits notes.
- **Monetization honesty on the page**: the ElevenLabs note next to the key field now states the free plan has no commercial license (use the paid plan or your mic voice for monetized videos), and the forge honest-limits note now warns that YouTube limits repetitive/mass-produced content — treat one-click output as a starting point and add your own research/editing.

### Verified
- Headless-Chrome suite (`tests/test_forge_console.js`, 37 asserts, all green, zero page errors): console hidden→open lifecycle, 5/8-scene strip build + rebuild on LLM scene-count mismatch, chip/pct/ETA/now updates, log 40-entry cap + ok/warn classes, scene cell work/done/fail states, 🎙 badge, thumbnail dataURL drawn from a canvas image, ocDone (100 % + "ho gaya") and ocFail states, ocFmt padding, empty-topic guard leaves console hidden, real cancel mid-pipeline → fail state + button reset + log intact **+ DEMO-template warning present in the log**, voice-mode select (3 options, auto default), photos-upload + token fields present, ocPTStore/ocPT localStorage roundtrip, imgUrl token gating (sent only when stored AND requested — share URLs stay token-free), ocGoogleURL `tl` param honored for hi/en.

## [1.9.0] - 2026-12-22

### Fixed
- **THE "Network fail hua (internet chalu hai)" bug — root cause found and killed.** The v1.8.1 streaming parser called `dec.decode(v, …)` on the whole reader result object instead of `v.value` — every response (even a perfectly successful one) threw `TypeError: Failed to execute 'decode' on 'TextDecoder'` on the first chunk, landed in the generic catch and showed "Network fail hua — internet check karo" while the internet (and the model!) were fine. One word (`v.value`) was the entire bug. Reproduced in a real headless-Chrome session before and after the fix: SSE chunks now stream into the output box, and a 401 lands on the precise "Key galat" message instead of the fake network error.
- **Failure diagnosis replaces dead-end errors.** When a generate still fails at the network level, the new `diagFail()` engine runs a live self-test and reports the actual cause in Hinglish: wrong provider Base URL in Advanced (with a one-click "Abhi reset karo" button — Z.ai/Groq bases block browser calls, which looks exactly like "network fail"), key invalid per OpenRouter's own `/key` endpoint, or a genuine ad-blocker/VPN/antivirus block of `openrouter.ai` (with a 3-step fix list). The raw browser error text is surfaced for real debugging.

### Added
- **Key verification on save.** "Key save karo" now pings OpenRouter's `/key` endpoint and answers immediately: "Key VERIFIED hai — Free tier active — ~50 requests/din" or "OpenRouter ne key ACCEPT NAHI ki (reason) — fresh copy karo". Non-OpenRouter keys (not starting `sk-or-`) get a warning instead of a silent later failure. Paste hygiene: `cleanKey()` strips surrounding quotes, backticks, commas, periods and a leading `Bearer ` from copied keys.
- **Video Forge (`#forge` on `ai.html`) — the site now generates actual video files, in the browser.** "output bas prompt milta hai, video generate nahi karta" answered head-on:
  - Each line of the scenes textarea = one scene (1-12). "AI Studio output se laao" imports a generated script (timestamps/`[SPIKE]` stripped, short lines filtered). Styles: Cinematic / Bold thumbnail / Flat illustration / Product shot; formats: Shorts 9:16 (720×1280), 16:9 (1280×720), square 1:1 (1080×1080); 3-6 s per scene.
  - Per scene, a Pollinations image (no key, `crossOrigin=anonymous` — verified `access-control-allow-origin: *`) is generated with one retry; a failed image degrades to a gradient background instead of hanging.
  - The recording pipeline is fully client-side: canvas render loop with Ken Burns zoom + alternating pan, caption overlay (word-wrapped, 3 lines max, scene counter chip), `canvas.captureStream(30)` + `MediaRecorder` (VP9/opus → VP8 → MP4 fallback with matching file extension), optional **mic voice-over** mixed into the same recording via WebAudio; 1.5 s speak-first lead-in when the mic is on. Output: inline preview + one-click download (`.webm`/`.mp4`), YouTube-uploadable.
  - Verified end-to-end in headless Chrome: 1-scene 3-s render → 793 KB VP9 720×1280 WebM, full `ffmpeg` decode pass, 90 packets at 30 fps, EBML/WebM magic bytes confirmed.
- **MoneyPrinterTurbo section (`#mpt` in the API store + Video Mapping row + Quickstart entry).** harry0703/MoneyPrinterTurbo — the free open-source full-video automation app (topic → script via your existing OpenRouter key → free Pexels/Pixabay stock footage → free Edge TTS voice-over → subtitles + music → HD MP4 in 9:16/16:9/1:1) — documented with the three zero-drama ways to run it: Desktop app download, Google Colab, or `pip install mpt` → `mpt webui` (Python 3.11+), with honest limits (4-8 GB RAM, stock-footage key, 10-15 min first setup) and the browser-only alternative (Video Forge) linked.

### Changed
- "14 :free models" hero stat corrected to the re-verified live count (12 on 2026-12-22) with the source note updated; AI Studio Step 4 now states explicitly that the Studio generates TEXT (scripts/ideas/SEO) and points to Video Forge for video files — closing the "I asked for a video and got text" expectation gap.

### Verified
- `ai.html` inline JS passes `node --check`; headless-Chrome live session tests all green: page loads with zero console errors, streaming stub test ("Namaste dosto! Ye streaming test hai." assembled from 2 SSE chunks), real 401 → "Key galat … Server ne kaha: User not found.", diagFail key-invalid path, Video Forge full render + valid WebM, zero-key image generator still works, `forgeFromStudio()` empty-output guard works; OpenRouter `/key` endpoint confirmed live (401 + CORS on bad key); Pollinations image CORS confirmed. Zero CDN / zero phone-number / zero hardcoded keys.

## [1.8.1] - 2026-12-22

### Fixed
- **AI Studio generate no longer hangs ("same jagah atka hua" bug).** The old `generate()` fired a plain `fetch` with no timeout, no progress and no cancel — on a busy free model (GLM 5.3 can take 60-120s) the status line stayed frozen at "AI likh raha hai…" forever, so the page looked broken. Step 4 was rebuilt around streaming:
  - **Live streaming output (`stream: true`)** — the OpenAI-SSE response is parsed line-by-line into the output box, so text starts appearing in ~10-40s instead of a blank wait; partial SSE lines split across network chunks are buffered until complete; `data:` events, `[DONE]` and non-stream full-JSON responses all handled (graceful fallback for providers that ignore `stream`).
  - **Hard 180s timeout** via `AbortController` — the request can never stall silently again; on timeout the user gets a plain-language message suggesting a faster `:free` model (Lightning / LFM3).
  - **Cancel button** — the Generate button flips to "Cancel karo" while running; cancel keeps any partial output (with copy action) instead of throwing it away; accidental double-click cancels are ignored within the first 2 seconds.
  - **Live elapsed timer** — status shows "12 sec — AI connect ho raha hai…" then "…AI likh raha hai…", plus a 45-second no-token hint pointing at the Cancel button and a different model. Mid-stream `error` events map to the same plain-language error table as HTTP errors.
- Preset dropdown renamed to tool-style labels a non-technical user recognizes (Script Writer / Idea Generator / Title + Description + Tags Generator / Thumbnail Designer / Voice-over Writer / Content Planner / Custom).

### Verified
- Rebuilt inline JS passes `node --check`; SSE parser simulation tested against 4 cases (normal stream with awkward chunk splits, mid-stream error event, non-stream full-JSON fallback, JSON token split across chunks) — all pass; OpenRouter models API re-verified live on 2026-12-22: all 9 curated `:free` IDs still valid (14 `:free` models total); `access-control-allow-origin: *` confirmed on the chat-completions endpoint; zero CDN / phone-number / hardcoded-key residue re-checked.

## [1.8.0] - 2026-12-22

### Added
- **AI Studio on `ai.html` — use your free OpenRouter key on the site itself.** The missing piece between "Get API Key" and "now what": a 4-step, zero-coding generator inside the same single-file page.
  - Step 1: paste the key → saved to `localStorage` only (never uploaded; every request goes browser → OpenRouter directly), show/hide toggle, one-click delete; graceful in-memory fallback when `localStorage` is unavailable (private mode).
  - Step 2: free-model picker with 9 curated `:free` models — GLM 5.3 (1M ctx, default), Gemma 4 31B, Nemotron 3.5 Lightning/Ultra, INTELLECT-4, Flint 1.1, LFM3 — IDs live-verified against OpenRouter's public models API on 2026-12-22 (14 `:free` models found). A "Live list refresh" button re-fetches the current list **without a key**, so the page never goes stale. Advanced panel: any OpenAI-compatible base URL (Groq / Z.ai / Gemini / local Ollama) + custom model ID.
  - Step 3: seven output presets mapped to the stack skills — full video script (yt-script), 10 outlier ideas with /50-scored hooks (yt-viral), title+description+tags SEO pack (yt-package/yt-seo), 3 thumbnail concepts + image-gen prompt (yt-visual), TTS-ready voice-over (yt-voice), 7-day content plan (yt-plan), custom prompt — each with a tuned system prompt and output-language choice (Hinglish Roman / Hindi / English).
  - Step 4: generate → elapsed-time status → output panel → copy button (Clipboard API + `file://`-safe fallback) → re-generate with a different model. Plain-language error mapping for 401/403 (bad key), 402 (paid model), 429 (free cap/busy), 400/404 (stale model ID), 5xx and offline — no raw jargon for non-technical users.
  - OpenRouter browser call: `POST {base}/chat/completions` with Authorization + HTTP-Referer + X-Title; reasoning-model fallback reads `reasoning` when `content` is empty.

### Changed
- **Site-wide professional redesign (v1.8 design system)** — same zero-CDN inline CSS, new look on all four pages:
  - New deep-navy token set (`--bg #0a0e15`, `--card #121a29`, `--line #22304a`, amber-coral accent `#ffb454 → #ff7a52`) replacing the old purple/neon palette; gradient-text headlines, radial-glow heroes, focus states on inputs.
  - Sticky top navigation on every page (Home / Skill Library / Video Examples / AI Studio / GitHub) — a single scrollable row on mobile. Pages are no longer dead-end islands.
  - `index.html`: AI Studio is now the primary hero CTA; "Use It Free" card, the "Free AI APIs kahan se milenge?" FAQ answer and the meta description explain on-site key usage. `videos.html`: matching tokens + nav. `skills.html`: restyled via the `build-library.py` template and regenerated (22 cards) — generator and output stay in sync.

### Verified
- Inline JS of ai.html / videos.html / skills.html passes `node --check`; zero external `<script src>` / stylesheet / CDN references across all four pages; full-repo scan confirms zero phone-number residue; skills.html regeneration is deterministic (22 cards).

## [1.7.0] - 2026-12-22

### Added
- **`ai.html` — Free AI APIs, one click.** A zero-dependency single-file page (same zero-CDN, offline-openable pattern as skills.html/videos.html) where a user can get and use free AI in one click:
  - **Zero-signup AI image generator** running on the page itself via the free Pollinations URL API (no key, no account): prompt input, Thumbnail 16:9 / Shorts 9:16 / Square sizes, fast/best-quality model toggle, 4 preset prompt chips, inline preview, "Copy image URL" / "Open image" / "New seed" actions, honest busy-hour (503) guidance.
  - **15 hand-picked free AI API cards** with per-card tag (Always free / Renews daily-monthly / One-time), card-requirement note, verified free-tier facts, honest limits (rate caps, commercial-use rules), OpenAI-compatible base URL with copy button, exact $0 model IDs with copy button, direct "Get API Key" deep link, provider-site link and a `proof` link to the provider's own pricing page. Category filters (Script & Text / Image / Video Gen / Voice & TTS / Captions / Offline) + text search, all inline JS.
  - **Video-pipeline mapping table** matching each creation step (idea/script, thumbnail, B-roll images, AI video clips, voice, captions, dub, SEO, offline mode) to the best free AI and the creator-ai-stack skill that drives it.
  - **3-step quickstart** ("key lo → base URL + model copy karo → ek hi curl pattern sab pe") with a copy-ready Groq curl example and a "no API key needed" alternative path via the Skill Library.
  - **Data source credit:** curated from KhairallahA/awesome-free-ai (MIT) — 142 verified free services, 94 free LLM APIs, 851 $0 model endpoints, claims checked against provider pricing pages on 2026-12-15; attribution + link on the page, in the footer and in the README.
- README: `ai.html` row in "What's in the box", new "Free AI APIs — Ek Click Me Lo" section, online/offline section updated to name all four pages.

### Changed
- `index.html`: hero gains a "Free AI APIs — 1 click" ghost CTA, "Use It Free" grid gains an ai.html card, FAQ gains "Free AI APIs kahan se milenge?", footer gains the ai.html link, meta description mentions the one-click free AI list.
- `videos.html`: header gains a "Free AI APIs" ghost CTA, footer links ai.html.
- `skills.html`: footer links 40 Video Examples and Free AI APIs; `scripts/build-library.py` footer template updated in sync so regeneration keeps the links.

## [1.6.0] - 2026-12-22

### Added
- **Four new skills (18 → 22)** — a production-quality layer for the stack, written from scratch in the house style (zero external dependencies, zero attribution):
  - **yt-research (Tier 1)** — research brief before scripting: 5 verified data points (UNVERIFIED beats invented), 5 real audience questions, competitor gap scan, trend check, angle upgrade, and a fact-risk list for health/money/legal claims with safe phrasing.
  - **yt-qa (Tier 1)** — pre-publish GO/NO-GO gate: 10 checks — delivery promise, slideshow risk (>30% static visuals = FAIL), hook recheck /50, audio sanity, captions, retention spikes, metadata consistency, platform specs (1080p/Shorts ≤60s/~-14 LUFS), CTA placement, legal line. FAIL on promise/slideshow/legal = automatic NO-GO; fix list capped at 5 items ranked by viewer impact.
  - **yt-styles (Tier 1)** — 4 channel style playbooks (Clean Educator, High-Energy Shorts, Cinematic Story, Data Explainer): exact hex palettes, typography roles, b-roll shot types, pacing rule, music profile, caption style, thumbnail composition + a ≤120-word Style Lock Card to paste into every yt-visual/yt-edit run; includes a violations list.
  - **yt-reference (Tier 2)** — winning-video remix: pattern extraction (hook type, structure beats, pacing, format) + why-it-worked from any pasted transcript, 2-3 original remix concepts (keep the engine, change the topic) with title/thumbnail text/first line, copy-risk check, production reality check, yt-plan handoff.
- **`llms.txt`** — machine-readable project summary for AI assistants and crawlers, so ChatGPT/Claude/Perplexity answer "what is creator-ai-stack" accurately (skills, tiers, zero-cost promise, links).

### Changed
- `skills.html` regenerated via `scripts/build-library.py`: 22 cards.
- `build-library.py` output compacted: the per-card `data-search` blob (each card's full content duplicated as an HTML attribute, ~43 KB total) is gone — search now runs on the card's own text via JS `textContent`. Library file 97 KB → 65 KB; identical search behaviour, offline single-file promise unchanged.
- Landing page (`index.html`): count updated in title, meta description, OG/Twitter tags and both JSON-LD blocks; hero paragraph now names the research brief, QA gate and style playbooks; The-Stack grid gains yt-research / yt-qa / yt-styles cards and pairs yt-transcript with yt-reference (Tier 2).
- `videos.html`: header CTA count, the 7-step loop now shows yt-research inside step 2 and the yt-qa gate inside step 7, CLI quickstart upgraded to `--steps viral,research,plan,script,package,qa`.
- README: "The 22 Skills" table (4 new rows), pipeline line and Proven Workflow (yt-research after the idea, yt-qa before packaging, yt-styles as one-time setup, yt-reference lane), `llms.txt` row in the box table, 22-count in the online/offline section.
- START_HERE: 22-count, a nudge to add yt-research/yt-qa, and 3 new "Where to go next" rows (styles, reference, qa).
- yt-reference lives in Tier 2 because it consumes a pasted transcript — tier definitions stay honest.

## [1.5.0] - 2026-12-21

### Added
- **Video Examples library (`videos.html`)** — the "Video kaise banaye" hub on the deployed site:
  - **7-step loop section** — viral → plan → script → voice → visual → edit/shorts → package (+ optional subtitles/translate/dub), with per-step time estimates and the after-publish loop (yt-comment → yt-retention → yt-audit).
  - **10-minute quickstart** — CLI one-liner (`cli/creator-ai run --idea ... --steps viral,plan,script,package`), the zero-setup browser path, voice setup (`voice-setup.sh` + `voice-test.py`), thumbnail pipeline (`svg2png.sh` / `svg2mp4.sh`), and pointers to the 4 worked examples + `real-video-workflow.md` in `examples/`.
  - **40 ready-made video examples** across 12 niches (Tech & AI, Education, Finance, Motivation, Facts & Mystery, News Explainer, Devotional, Gaming, Health & Fitness, Story & Vlog, Comedy, Kids & Learning). Every card carries niche, format (Long/Shorts), duration, the exact skill chain, recipe notes in Hinglish, and a **Copy recipe prompt** button that assembles a full 7-step pipeline prompt for that specific video (Clipboard API with a `file://`-safe `execCommand` fallback).
  - Filters: niche chips, Long/Shorts toggle, text search over title/niche/notes — all inline JS, zero external resources, works offline from `file://`.
  - Honest-limits card: the site hosts the library + guide; voice/thumbnail/edit rendering happens locally with free tools.
- **Landing page cross-links** — hero gains a "40 Video Examples" CTA, the "Use It Free" grid gains a fourth card linking the gallery, one new FAQ entry (visible + FAQPage JSON-LD), footer link, and the head meta descriptions mention the 40 examples.

## [1.4.0] - 2026-12-21

### Removed
- **Done-For-You pricing** — the landing page's Starter (₹1,499) / Growth (₹4,999) / Agency (₹15,000) price cards and their WhatsApp CTAs are gone. They are replaced by a "Pricing — everything is free. No plans, no paywalls." section: all 18 skills, the full local pipeline, web + offline use and MIT remix rights, all ₹0.
- **Personal phone / WhatsApp contact, everywhere** — `index.html` header CTA + footer, `skills.html` footer, README Community, CONTRIBUTING Community, and `.github/FUNDING.yml` (GitHub's Sponsor "custom" link pointed at WhatsApp). Support is GitHub-only now: Issues + Discussions.
- **`whatsapp-templates.md`** — the DFY client-funnel document (Day 0/1/3/7 follow-ups, HELP/CALL/STOP handling, price card) is retired together with the paid offering.
- `tests/test_skills.py` skeleton check no longer requires `whatsapp-templates.md`.

### Changed
- Landing page header CTAs: "Skill Library — 18 free prompts" is now the primary button and the GitHub link secondary (the "WhatsApp Deepak" CTA is removed).
- Landing page footer now links GitHub + Skill Library only.

## [1.3.1] - 2026-12-21

### Added
- **Skill Library (`skills.html`)** — one self-contained page with every skill's full copy-paste prompt: search box, Tier 1/2/3 filters, per-skill copy buttons (Clipboard API with a `file://`-safe `execCommand` fallback), plus each skill's Goal, When-NOT-to-Use and Honest Limits, and a web/offline how-to strip. One file, two free uses: the **web** Skill Library on the deployed site, and an **offline** copy — save the page and double-click later, zero internet needed (no CDN, no fonts, no external assets; works from `file://`).
- **`scripts/build-library.py`** — zero-dependency (stdlib) generator: parses `skills/**/SKILL.md` frontmatter and sections (Goal, Copy-Paste Prompt, When NOT to Use, Honest Limits) and emits `skills.html`. Deterministic output, fails loudly if a skill has no extractable prompt.
- **Landing page** — new "Skill Library" CTA, a new "Use It Free — online ya offline" section (web library / offline single file / full repo ZIP with download links), an offline-use FAQ entry, and the SEO head (canonical, OG/Twitter, SoftwareSourceCode + FAQPage JSON-LD) mentioning the online/offline options.
- **Tests** — new `[6] Skill Library` section in `tests/test_skills.py`: build-script exit, N-cards/buttons/prompts counts vs the live skill scan, every skill name present, no external resources, offline hint, template-mark leftovers, generator determinism (two consecutive SHA-256 runs), landing-page links + offline mention. Skeleton entries added for `skills.html` and `scripts/build-library.py`.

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

### Fixed
- Stale skill counts synced to 18 everywhere: README intro (said 16), `cli/README.md` (15), `START_HERE.md` ×2 (15), `docs/walkthrough-script.md` (15), installer echo (13); `yt-shortss` typo in START_HERE.
- **`subtitle-gen.sh` decode path made PyAV-proof**: audio now decodes via ffmpeg (16 kHz mono f32le → numpy) instead of PyAV — PyAV ≥ 15 removed the `metadata_errors` kwarg faster-whisper's `decode_audio` still passes, which crashed every fresh install at transcribe time. Verified end-to-end: fresh TTS audio → valid SRT (cue numbers, monotonic timestamps, within-duration).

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
