# Prompt Tips — customize the Copy-Paste Prompts without breaking them

The skills' prompts are tuned, not sacred. This page shows the safe ways to bend them and the 5 follow-up replies that lift almost any output one grade.

## 1. Always attach your context line

Every prompt improves when the first line is your config line:

```
Context: I run <channel>, a <niche> channel for <audience>, videos are <length>, language <language>.
Here is my idea: <idea>
[then the skill's prompt]
```

The CLI does this automatically from `config.yaml`. Doing it by hand? That one line is worth more than any clever prompt trick.

## 2. The 5 follow-up replies (memorize)

| Follow-up | What it fixes |
|---|---|
| `Push harder on specificity — every claim needs a number, name or price. Replace vague words (kai, bahut, achha).` | generic filler |
| `Now rewrite for SPEECH: contractions, fillers (yaar/matlab/dekho max 3 per 100 words), no written-style connectors.` | written-style scripts |
| `Give me the 3 weakest lines and WHY they are weak. Then fix only those.` | uneven quality |
| `Score this hook on curiosity/stakes/clarity/specificity/speed out of 10 each, then beat your own score.` | weak packaging |
| `Same content, 30% shorter. Cut anything a viewer would skip.` | bloat |

## 3. Safe customizations

- **Swap the niche examples** inside a prompt with YOUR niche's examples — improves output sharply (the AI mirrors your examples).
- **Add real data:** your own outlier videos, your retention graphs, your audience comments. Paste 3-5 real examples into the prompt.
- **Change the output table shape** (e.g. ask for a checklist instead of prose) — structure changes are safe.
- **Add a banned-words list:** `Banned in output: 'in today's video', 'kai saari', 'bahut achha', generic greetings.` Works well.

## 4. Do NOT change (these carry the logic)

- The 5 hook-scoring dimensions (curiosity/stakes/clarity/specificity/speed) — changing them breaks comparability.
- The chapters hard rules (0:00 start, ≥3 chapters, ≥10s each) — they are YouTube's actual validity rules.
- The voice params ranges (stability 0.3-0.5, variance 0.6-0.8) — tested ranges; smaller steps = more machine-like, larger = chaotic.
- The FFmpeg chain ORDER in yt-voice — highpass before EQ before compressor before room-tone before loudnorm. Reordering produces audible artifacts.

## 5. Common failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Output ignores your niche | context line missing | add the context line from §1 |
| Output is generic listicles | idea was a topic, not an angle | reply: `Pick one contrarian angle from these 5 and go deep.` |
| Script too long | no length constraint | add: `~300 words, ~2:10 at 140 wpm` |
| Hooks all sound same | no pattern variety | reply: `Give 5 hooks: one question, one number, one contrarian, one story, one sacrifice.` |
| English leaks into Hinglish script | language not stated | put `language: Hinglish (Roman script)` in the context line |

## 6. The one rule that rules them all

**Input quality > prompt quality.** A vague idea with the best prompt loses to a sharp idea with an average prompt. If output keeps disappointing, the fix is upstream: sharpen the idea with yt-viral first.
