# Contributing to creator-ai-stack

First: **thank you.** This stack exists for Indian creators working with zero budget — your improvements multiply that.

## Ways to contribute (easiest first)

1. **Share results** — open an issue with the "Result share" template. Real outputs (scripts, thumbnails, retention notes) are the most valuable contribution; the best ones get linked as official examples.
2. **Report weak output** — "Bug report" with the prompt you used + the output. If a skill keeps producing weak output, that's a bug in the prompt, and it gets fixed.
3. **Propose a skill** — "Skill idea" template. Read the rules below first.
4. **Fix/extend docs, examples, scripts, the CLI** — normal PRs.

## The 2 non-negotiable rules

1. **Zero external dependencies.** No imports of other skill repos, no third-party prompt collections, no external services required by default. Everything must live and work from this repo alone. Free cloud options (Colab, Azure free tier) may be *suggested* but must never be *required*.
2. **Original content only.** Prompts must be written by you. Do not paste prompts from other projects, even with attribution — this repo stays 100% self-owned by design.

## Skill rules (if adding/updating a skill)

Every `SKILL.md` must have, in order:

- YAML frontmatter: `name`, `description`, `version`
- `## Goal` — one paragraph, no bullet dump
- `## When to Use` AND `## When NOT to Use` — be specific; a skill for everything is a skill for nothing
- `## What You Need to Provide` — the exact inputs
- `## What You Get Back` — the exact outputs (list every artifact)
- `## Copy-Paste Prompt` — the full prompt in one fenced block, with `{{PLACEHOLDER}}` tokens that the CLI can substitute ({{IDEA}}, {{NICHE}}, {{CHANNEL}}, {{LANGUAGE}}, {{AUDIENCE}})
- `## Honest Limits` — what it cannot do. Every skill has honest limits; a skill without limits section will not be merged.

## Before opening a PR

```bash
python3 tests/test_skills.py     # must pass
bash -n scripts/*.sh             # shell syntax
python3 cli/creator-ai list      # CLI still parses all skills
python3 cli/creator-ai run --idea "test idea"  # pipeline generates
```

- Keep docs in English (repo language) — Hinglish inside scripts/examples is fine and encouraged.
- New example packages need a real niche + full pipeline output (like examples/tech-earbuds-under-2000/).
- No fabricated metrics. Example numbers that are illustrative must be marked illustrative.

## Community

- WhatsApp support/community: https://wa.me/919311527314
- GitHub Discussions: enable in repo Settings → General → Discussions (maintainer setting) — share your results there too.

## License

MIT. Your contributions are released under the same license.
