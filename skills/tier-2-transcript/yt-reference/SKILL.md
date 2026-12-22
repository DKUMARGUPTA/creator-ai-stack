---
name: yt-reference
description: Turn any video you love into 2-3 original concepts for YOUR channel — keeps the winning pattern (hook, pacing, structure), changes topic and treatment. Works from the transcript.
version: 1.0.0
---

# yt-reference — Reference Video Remix

## Goal
Ek winning video dekho, uska pattern seekho, apna version banao. Ye "copy" nahi hai — structure borrowing: jo hook type, pacing aur structure us video ko chalati hai, wahi engine aapke topic par lagana. Fresh idea nahi mil raha? Doosre niche ki winning video aapki idea factory hai.

## When to Use
- You found an outlier video (huge views, small channel) in ANY niche
- A format is trending and you want it adapted to your channel, not copied
- Your own niche feels exhausted — borrow structure from outside it

## What You Need to Provide
1. Video link + title + view count
2. Its transcript (paste-in, same 20-second flow as yt-transcript: `...more` → Show transcript → copy)
3. Your niche + your audience + what your channel can actually produce (face on camera / voiceover / screen recording)

## What You Get Back
1. **Pattern extraction** — hook type (question/stakes/shock/result-first), structure beats, pacing (cuts per minute feel), format type (list/story/test/challenge)
2. **Why it worked** — 3 probable reasons tied to the transcript, not vibes
3. **2-3 remix concepts** — each with: what STAYS (the pattern), what CHANGES (topic/treatment), new title, thumbnail text, first spoken line
4. **Copy-risk check** — what would make your version look like a clone, and how each concept avoids it
5. **Production reality check** — which concept your stated production style can actually make this week
6. **Handoff** — the best concept, pre-filled for yt-plan

## Copy-Paste Prompt
```
Act as a YouTube format strategist. Remix a winning video's pattern for my channel.
Reference video: [TITLE], views [N], link [LINK].
Transcript: [PASTE TRANSCRIPT]
My channel: niche [NICHE], audience [AUDIENCE], production style [FACE/VOICEOVER/SCREEN RECORDING].

Give me:
1. PATTERN EXTRACTION — hook type, the structure beats in order, pacing (fast/medium/slow and why), format type. Pattern only, no content details.
2. WHY IT WORKED — 3 probable reasons, each tied to a specific line or moment in the transcript.
3. THREE REMIX CONCEPTS — same pattern, my topic. For each: what stays from the pattern, what changes, a new title, thumbnail text (max 4 words), and the first spoken line in Hinglish.
4. COPY-RISK CHECK — for each concept: what part could look like a clone of the reference, and how the concept avoids it. Structure can match; wording, footage, examples and visuals must be 100% mine.
5. REALITY CHECK — which concept my production style can actually shoot/produce well, and which one to skip for now.
6. HANDOFF — pick the strongest concept and write its one-line angle + viewer promise, ready for yt-plan.

Rules: never reuse the reference's sentences, examples or footage ideas; remix the ENGINE, not the content. If the reference's hook only works for its specific topic, say so instead of forcing it.
```

## Output Format
Numbered blocks 1–6. Remix concepts as three titled cards.

## When NOT to Use
- The reference is in a niche with zero overlap with anything your audience cares about
- You only want the transcript analyzed (use yt-transcript directly — this skill is for building YOUR video)

## Honest Limits
- Free-stack analysis works from transcript + title + description — camera work, thumbnails and visual style are NOT analyzed. Watch the video once yourself for the visual layer.
- Pattern borrowing works; content borrowing is plagiarism. Check the copyright line: koi bhi clip, music ya footage reference video se nahi.
- "Why it worked" is inference from one data point. If your remix underperforms, the pattern was one suspect — log it and test the second concept.
