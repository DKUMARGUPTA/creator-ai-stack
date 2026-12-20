---
name: yt-comment
description: Comment reply system — classify any comment, reply in your voice, handle criticism calmly, pinned comment template, community post ideas. Zero dependencies.
version: 1.1.0
---

# yt-comment — Comment System

## Goal
Reply to every meaningful comment in under 2 minutes each, in a consistent voice — because comment velocity in the first hour feeds the algorithm.

## The 6 Comment Types
1. **Praise** → thank + bounce one question back (drives reply #2)
2. **Question** → direct answer + link the exact timestamp/tool
3. **Criticism** → acknowledge one valid point + one fact + invite to DM. Never argue in public.
4. **Spam/hate** → hide user from channel. No reply, no emotion.
5. **Collab request** → fixed criteria reply (subs, niche overlap, sample work)
6. **Mixed-language confusion** → restate their question in one line, then answer

## When to Use
- First hour after upload (reply to everything)
- Daily 15-minute comment block

## What You Need to Provide
Paste the comments (or just the tricky ones) + your channel voice if you have `templates/voice.md`.

## What You Get Back
- A ready-to-paste reply per comment, in your tone, Hinglish where natural
- A pinned comment template for each new video
- 5 community-post ideas to keep the tab alive between uploads

## Copy-Paste Prompt
```
Act as my comment manager. My channel voice: [PASTE voice.md OR "friendly Hinglish creator"].
Comments: [PASTE COMMENTS]

For each comment: classify it (praise / question / criticism / spam / collab / mixed), then give me a ready-to-paste reply ≤40 words.
Rules:
- Praise: thank + one question back
- Question: answer directly + point to timestamp/tool
- Criticism: acknowledge one valid point + one fact + "DM karo, dekh leta hoon" — never defensive
- Spam/hate: reply only with "HIDE USER"
- Keep it Hinglish where natural, never corporate

Then: give me 1 pinned comment template for this video + 5 community post ideas (poll, quiz, behind-the-scenes, question, tip).
```

## Output Format
Per comment: `[TYPE] → reply`. Then pinned template + 5 post ideas.

## Honest Limits
- The AI hasn't watched your video — answers about specific timestamps need your confirmation.
- Never let automation mass-post identical replies; YouTube flags it as spam. This skill drafts, you approve.
