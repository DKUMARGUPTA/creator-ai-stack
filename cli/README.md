# creator-ai CLI

A zero-dependency command-line workflow manager for the stack. Pure Python stdlib — no pip installs needed. It turns the prompt library into a working tool: fills prompts with your config, organizes every run's outputs in one folder, and generates a publish calendar.

```bash
python3 cli/creator-ai init      # one-time: create config.yaml + output/
python3 cli/creator-ai list      # see all 18 skills
python3 cli/creator-ai run --idea "phone se podcast kaise start kare"
python3 cli/creator-ai calendar --ideas "idea 1,idea 2,idea 3" --start 2026-01-05
python3 cli/creator-ai render examples/ai-video-kaise-banaye/thumbnail.svg
python3 cli/creator-ai check     # which optional tools do you have?
```

## What `run` actually does

For each step (`viral,plan,script,package` by default):

1. Finds the matching `SKILL.md`
2. Extracts its **Copy-Paste Prompt** section
3. Substitutes your idea + config values into `{{IDEA}} / {{NICHE}} / {{CHANNEL}} / {{LANGUAGE}} / {{AUDIENCE}}` placeholders
4. Writes two files: `01-viral.md` (the filled prompt) and `01-viral-output.md` (a stub for the AI's answer)
5. Leaves a `RUN.md` checklist so you never lose the thread

The design is deliberately **paste-in**: you paste each prompt into any free AI chat (Claude, ChatGPT, Gemini free tiers) — no API key, no cost, no dependency on any provider. The CLI is a workflow organizer, not a bot farm.

Prefer full automation? Add an `--api` flag by wiring your own key in `cli/creator-ai` — the substitution layer is ready for it. We ship without one so the core stays free and provider-neutral.

## Config reference (`config.yaml`)

| Key | Used by | Example |
|---|---|---|
| `niche` | all skills via `{{NICHE}}` | `personal finance for salaried beginners` |
| `channel_name` | packaging skills | `PaisaSimple` |
| `language` | script/voice skills | `Hinglish` (see docs/languages.md) |
| `audience` | idea + script skills | `22-35, tier-2 city, salaried` |
| `video_length` | plan + script | `8-10 min` |
| `upload_interval_days` | calendar | `3` |

## Outputs → Notion / Obsidian / Google Sheets

- **Notion:** every output is plain markdown. Notion → Import → Markdown, drag the folder in. Done.
- **Obsidian:** point your vault at `output/` or copy the run folder in. Links stay intact.
- **Google Sheets:** `calendar --ideas ...` writes `output/content-calendar.csv` — File → Import into any sheet, then track Status/Notes columns as you publish.

## A real session

```text
$ python3 cli/creator-ai run --idea "AI se video kaise banaye" --steps viral,plan,script,package
Pipeline ready -> output/ai-se-video-kaise-banaye
Open RUN.md and work the checklist.

$ ls output/ai-se-video-kaise-banaye
01-viral.md        01-viral-output.md
02-plan.md         02-plan-output.md
03-script.md       03-script-output.md
04-package.md      04-package-output.md
RUN.md
```

Each `.md` is a ready-to-paste prompt; each `-output.md` collects the answer. When `04-package-output.md` is filled, compare it against the reference in [examples/ai-video-kaise-banaye/package.md](../examples/ai-video-kaise-banaye/package.md).
