# 5-Minute Walkthrough — shot list + voiceover (ready to record)

This is the script for the setup video. Record it with OBS (free) or a phone screen recording + voiceover. Keep takes raw; spoken style beats polish. Publish as the repo's pinned issue video or YouTube video and link it here.

**Target:** 5:00 · **Language:** Hinglish · **Screen:** 1920×1080, browser + terminal side by side where noted.

---

## Shot 1 — Hook (0:00-0:25) · screen: repo page

> Ye repo 18 AI skills hai — video ideas se lekar script, thumbnail, voice tak.
> Free hai. Koi API key nahi, koi subscription nahi.
> Aur 5 minute mein main isse apna pehla output nikal ke dikhaunga.
> Chalo — screen record karte hain, sirf 3 steps.

*(Do NOT greet. First line = what + time promise — same rule the skills teach.)*

## Shot 2 — Step 1: Install (0:25-1:20) · screen: terminal

```bash
git clone https://github.com/DKUMARGUPTA/creator-ai-stack.git
bash creator-ai-stack/scripts/install-all.sh
```

> Ek command. Skills install ho gayi. 18 skills — har ek ka kaam README mein likha hai.
> Tension mat lo yaad karne ki. Aaj sirf 5 chahiye: viral, plan, script, package, edit.

## Shot 3 — Step 2: Config (1:20-2:00) · screen: editor, config.yaml

```bash
python3 cli/creator-ai init
# open config.yaml — show editing niche + language
```

> Ye line sabse important hai — niche. "Finance videos" nahi —
> "personal finance for salaried beginners". Jitna specific, utna accha output.
> Ye CLI ek organizer hai — prompts tumhare idea ke saath fill karta hai.

## Shot 4 — Step 3: Run (2:00-3:00) · screen: terminal + output folder

```bash
python3 cli/creator-ai run --idea "phone se podcast kaise start kare"
```

> Dekho — output folder ban gaya. RUN.md mein checklist.
> Har step ka prompt file mein ready hai. Ab main pehla prompt kholke
> apne AI chat mein paste karta hoon.

## Shot 5 — First output (3:00-4:20) · screen: AI chat

- Paste `01-viral.md` content, hit send, let it generate (speed this up 2x)

> Ye ho gaya — 5 angles, har ek ke saath hook scores. Ye score /50 hai —
> curiosity, stakes, clarity, specificity, speed. 44 wala pick karo.
> Phir wapas jaake 02-plan.md ka prompt paste karo. 4 files bharne ke baad
> tumhare paas complete video package hai — title, script, description, chapters.

## Shot 6 — Where to next (4:20-5:00) · screen: repo page scroll

> Script mil gaya? Ab do cheezein:
> Thumbnail ke liye yt-visual — SVG code, render karne ke liye scripts folder.
> Voice ke liye yt-voice — aur agar PC slow hai toh Colab notebook free GPU pe.
> Links description mein. Ye repo MIT license hai — use karo, badlo, share karo.

---

## Recording checklist

- [ ] Terminal font ≥16px; browser zoom 110%
- [ ] Close personal tabs — screen recording catches everything
- [ ] Do a dry run of the 3 commands BEFORE recording (install already done = faster demo)
- [ ] Speed up AI generation segment 2x in the edit; keep hook at 1x
- [ ] Chapters: 0:00 Install / 0:25 Config / 2:00 First run / 3:00 First output / 4:20 Next steps
- [ ] End card: link START_HERE.md + examples/before-after/comparison.md
