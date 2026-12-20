---
name: yt-retention
description: Diagnose YouTube retention curve drops and prescribe exact fixes per drop point — re-hooks, cuts, b-roll, CTA relocation. Zero dependencies.
version: 1.1.0
---

# yt-retention — Retention Doctor

## Goal
Read your retention curve like an X-ray: every drop has a cause and every cause has a fix.

## When to Use
- 48h after every upload (Studio → Analytics → Engagement)
- Before scripting the next video (avoid repeating the same drop)

## What You Need to Provide
The retention curve: timestamps + % viewers (screenshot description or paste the numbers). Optional: the script sections at those timestamps.

## Drop Diagnosis Table
| Drop | Usual cause | Fix |
|---|---|---|
| 0–15s cliff (−15%+) | Slow intro, no payoff promised | Cut to the hook; state payoff in line 1–2 |
| 20–40s dip | Setup too long | Move first proof/demo into the setup |
| Mid-video sawtooth | Pattern interrupts too rare | Add b-roll change / question / number every 30–40s |
| One deep single drop | A boring or confusing section | Cut that section 30% in the next video; re-explain with an analogy |
| 60–70% gradual slide | Value exhausted, CTA placement wrong | Add the promised "best part" at 70%; CTA max 10s |
| End collapse | Loop missed | End loops back to opening line |

## What You Get Back
1. Every drop >8% listed with: timestamp, %, diagnosed cause
2. A prescribed fix per drop
3. A 5-point checklist for the NEXT video so the same drop doesn't repeat

## Copy-Paste Prompt
```
Act as a YouTube retention analyst.
Retention data: [PASTE: timestamp + % viewer pairs, e.g. 0:00 100%, 0:30 78%, ...]
Script sections at those times: [OPTIONAL PASTE]

1. List every drop >8%: timestamp, size, and the most likely cause from this table: slow intro / long setup / missing pattern interrupts / boring section / CTA misplacement / missing loop
2. Prescribe a specific fix for each drop (re-hook wording, cut %, b-roll idea, section move)
3. Give me a 5-point checklist for my next video to prevent repeating the biggest drop

Be blunt. If the intro is weak, say "your first 15 seconds have no payoff promise".
```

## Output Format
Drop table → fixes → next-video checklist.

## Honest Limits
- Needs REAL numbers from YouTube Studio. Percentage-only guesses produce generic advice.
- One video's curve has noise; confirm a pattern across 3 videos before restructuring your format.
