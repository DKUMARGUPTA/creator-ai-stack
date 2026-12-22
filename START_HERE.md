# Start Here (10-Minute First Win)

New to this repo? Do not read all 22 skills. Run one tiny pipeline, see one real output, then explore. This guide gets you from zero to your first packaged video idea in about 10 minutes.

---

## 1. Is this for you?

| You are... | Start with |
|---|---|
| A beginner with 0 subscribers | This page, then `yt-viral` + `yt-script` |
| Already posting, low views | `yt-retention` + `yt-audit` |
| Have ideas but weak packaging | `yt-package` + `yt-seo` |
| Want automation | `cli/` (see [cli/README.md](cli/README.md)) |

**What this stack honestly is:** a tested prompt library + helper scripts. The AI does thinking/drafting; you do judging/recording. There is no magic button that makes a channel grow — see [Honest Limits](#8-honest-limits).

---

## 2. Quickstart (3 steps)

### Step 1 — Get the skills (1 min)

```bash
bash scripts/install-all.sh
```

This copies all skills to `~/.claude/skills/` (works with Claude Desktop / Claude Code). No API key, no account, nothing else needed. If you use another AI chat, just open any `SKILL.md` and copy its **Copy-Paste Prompt** section — the skills work in any chat.

### Step 2 — Set your config (2 min)

```bash
cp cli/config.example.yaml config.yaml
# edit: niche, channel_name, language, audience
```

Why this matters: 80% of weak output comes from vague input. `"growing channel idea for finance niche salaried 22-35 tier-2 city"` beats `"finance video idea"` every time.

### Step 3 — Run your first pipeline (5 min)

Option A — with the CLI (recommended):

```bash
python3 cli/creator-ai run --idea "phone se podcast kaise start kare" --steps viral,plan,script,package
```

This fills each skill's prompt with your idea + config and saves everything to `output/phone-se-podcast-kaise-start-kare/`. Open `RUN.md`, paste prompt #1 into any free AI chat (Claude, ChatGPT, Gemini free tiers), save the answer into the matching `-output.md` file, repeat.

Option B — manual (zero setup):

1. Open `skills/tier-1-free/yt-viral/SKILL.md`
2. Copy the **Copy-Paste Prompt**
3. Replace the `<idea>` placeholder with your topic
4. Paste into your AI chat, save the output

---

## 3. What a good first output looks like

After running `yt-viral` on a real idea you should get back:

- 5+ angle options, each with a **specific number, stake, or contradiction** in it
- A recommended angle with reasoning tied to YOUR niche
- 3 hooks scored (curiosity/stakes/clarity/specificity/speed, out of 50)

If you get generic lines like "In this video we will discuss..." — the input was too vague, or you accepted the first draft. Fix: add your niche config line to the prompt and reply `"push harder on specificity — give me numbers"`. See [docs/prompt-tips.md](docs/prompt-tips.md).

A worked example exists for every stage: see [examples/](examples/) (AI-video niche, tech niche, cooking niche, plus a full before/after comparison).

---

## 4. The core loop (memorize this)

```
yt-viral   -> pick the angle (outlier logic)
yt-plan    -> hook + structure + retention beats
yt-script  -> spoken-style script with [SPIKE] markers
yt-package -> title + thumbnail brief + description + tags + chapters
   (record) -> yt-edit for the edit checklist -> yt-shorts for 3 verticals
yt-seo     -> publish metadata  ->  yt-chapters verify  ->  yt-retention diagnose
yt-audit   -> after 7 days: what worked, what to repeat
```

You do not need all 22 skills. 5 of them (`viral, plan, script, package, edit`) cover 90% of the value for a new channel. Add `yt-research` for data-heavy videos and `yt-qa` before every upload.

---

## 5. Common mistakes (read before your first run)

1. **Vague idea in, generic script out.** Always include: niche + who it's for + one concrete example.
2. **Accepting the first output.** First draft is a rough draft. Use the follow-up prompts in [docs/prompt-tips.md](docs/prompt-tips.md).
3. **Written-style scripts.** If the script has words you'd never say out loud, run `yt-script`'s spoken-style pass again. Test: read it aloud.
4. **Over-reliance on AI.** AI drafts; your voice, your story, your face/voice keep people. Publish AI-only content and retention will show it (people skip generic videos).
5. **Fake engagement / sub4sub / bought views.** Kills the channel long-term, against YouTube policy. The stack never suggests this.
6. **Ignoring chapters & first 30s.** Most drop-off happens there. `yt-chapters` enforces the 4 hard rules; keep them.
7. **Wrong language for your audience.** Hinglish (Roman script) is the default because it matches how Indian creators actually talk. See [docs/languages.md](docs/languages.md) for pure Hindi, English, and regional languages.

---

## 6. Video walkthrough

A 5-minute setup video is being recorded — the exact shot list + voiceover is in [docs/walkthrough-script.md](docs/walkthrough-script.md). Until then, Section 2 above is the written version of the same walkthrough.

---

## 7. Where to go next

| Goal | Read |
|---|---|
| Make thumbnails without a designer | `skills/tier-1-free/yt-visual/SKILL.md` + helper scripts in `scripts/` |
| Lock a consistent channel look | `skills/tier-1-free/yt-styles/SKILL.md` |
| Borrow a winning video's format safely | `skills/tier-2-transcript/yt-reference/SKILL.md` + `yt-transcript` |
| Stop publishing broken videos | `skills/tier-1-free/yt-qa/SKILL.md` (run before every upload) |
| Fix robotic TTS audio | `skills/tier-1-free/yt-voice/SKILL.md` + `scripts/voice-setup.sh` |
| Full worked example | [examples/ai-video-kaise-banaye/](examples/ai-video-kaise-banaye/) |
| Run everything from one command | [cli/README.md](cli/README.md) |
| Score your own scripts | [docs/quality-rubrics.md](docs/quality-rubrics.md) |
| Share your results | open a "Result share" issue (template provided) |

---

## 8. Honest limits

- No view/subscriber guarantees. The stack improves packaging and structure; the market decides.
- `yt-visual` produces SVG graphics (clean flat design), not photo-realistic thumbnails.
- `yt-voice` needs a local TTS engine (one command: `bash scripts/voice-setup.sh`) or a free cloud tier.
- `yt-studio` needs your own Google Cloud OAuth (free, 10,000 units/day quota).
- Everything here is MIT licensed. Use it, remix it, sell services built on it. An optional credit note is appreciated, never required.
