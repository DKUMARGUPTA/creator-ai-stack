#!/usr/bin/env python3
"""build-library.py — generate skills.html, the web + offline skill library.

Zero dependencies (stdlib only). Run from anywhere:

    python3 scripts/build-library.py

What it does:
  1. Scans skills/**/SKILL.md (frontmatter: name, description, version).
  2. Extracts per skill: Goal, the Copy-Paste Prompt (first fenced block after
     the "Copy-Paste Prompt" heading), When NOT to Use (if present) and
     Honest Limits.
  3. Writes ROOT/skills.html — ONE fully self-contained file:
       - served on the web (Vercel / any static host) as the Skill Library,
       - downloaded, it still works offline (no CDN, no fonts, no external
         assets — search, filters and copy buttons are inline JS).

Deterministic output: same skills in, same bytes out (no timestamps).
Exit code 0 = generated, 1 = nothing found / missing prompt.
"""

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
OUT = ROOT / "skills.html"

TIER_LABEL = {
    "tier-1-free": ("Tier 1 · Free", "no API keys — runs in any AI chat"),
    "tier-2-transcript": ("Tier 2 · Free", "needs a transcript you paste"),
    "tier-3-analytics": ("Tier 3 · Free", "uses your own free Google Cloud quota"),
}

PROMPT_HEADING = re.compile(r"^##\s+(?:Full\s+)?Copy-Paste Prompt\s*$", re.M)
FENCE_OPEN = re.compile(r"^```\S*\s*$")


def parse_frontmatter(text):
    """Return dict of frontmatter keys (name, description, version, ...)."""
    fm = {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return fm
    for line in m.group(1).splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fm[key.strip()] = value.strip()
    return fm


def section_after(text, heading_regex):
    """Raw lines of the section body between a heading and the next ## heading."""
    if isinstance(heading_regex, str):
        m = re.search(heading_regex, text, re.M)
    else:
        m = heading_regex.search(text)
    if not m:
        return ""
    start = m.end()
    rest = text[start:]
    nxt = re.search(r"^##\s+", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def first_fence(body):
    """Content of the first fenced code block in body ('' if none)."""
    lines = body.splitlines()
    in_fence = False
    buf = []
    for line in lines:
        if not in_fence and FENCE_OPEN.match(line):
            in_fence = True
            continue
        if in_fence and line.strip().startswith("```"):
            return "\n".join(buf).strip()
        if in_fence:
            buf.append(line)
    return "\n".join(buf).strip() if buf else ""


def rich(markdown_text):
    """Escape for HTML, then restore **bold** and `code` as tags."""
    esc = html.escape(markdown_text.strip())
    esc = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc)
    esc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc)
    return esc


def bullets(raw):
    """Markdown list lines -> list of strings (dash/number prefix stripped)."""
    items = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        line = re.sub(r"^[-*\d.)\s]+", "", line).strip()
        if line:
            items.append(line)
    return items


def collect_skills():
    skills = []
    for path in sorted(SKILLS_DIR.glob("tier-*/**/SKILL.md")):
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        tier_dir = path.parent.parent.name
        tier_label, tier_note = TIER_LABEL.get(tier_dir, (tier_dir, ""))
        prompt = first_fence(section_after(text, PROMPT_HEADING))
        goal = section_after(text, r"^##\s+Goal\s*$").strip()
        not_use = bullets(section_after(text, r"^##\s+When NOT to Use\s*$"))
        limits = bullets(section_after(text, r"^##\s+Honest Limits\s*$"))
        skills.append(
            {
                "name": fm.get("name", path.parent.name),
                "description": fm.get("description", ""),
                "version": fm.get("version", "1.0.0"),
                "tier": tier_label,
                "tier_note": tier_note,
                "tier_dir": tier_dir,
                "goal": goal,
                "prompt": prompt,
                "not_use": not_use,
                "limits": limits,
                "path": str(path.relative_to(ROOT)),
            }
        )
    return skills


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Skill Library — creator-ai-stack (__SKILL_COUNT__ free skills, works offline)</title>
<meta name="description" content="All creator-ai-stack skills with full copy-paste prompts: search, filter and copy. This one file works online and offline.">
<style>
  :root{
    --bg:#060a13;--bg-soft:#0a1120;
    --surface:rgba(255,255,255,.035);--surface2:#0c1322;
    --line:rgba(151,168,205,.14);--line2:rgba(151,168,205,.32);
    --txt:#f2f5fc;--body:#c3cce2;--dim:#8e9ab8;
    --acc:#ffb454;--acc2:#ff6a3d;--pink:#ff5e62;
    --grad:linear-gradient(115deg,#ffc46a,#ff8a4c 48%,#ff5e62);
    --grad-soft:linear-gradient(135deg,rgba(255,180,84,.16),rgba(255,94,98,.10));
    --ok:#3ddc97;--vio:#a78bfa;--cyan:#56ccf2;
    --r:18px;--navh:62px;
    --shadow:0 18px 50px rgba(2,6,16,.55);
    --font:ui-sans-serif,system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;
    --mono:ui-monospace,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace;
  }
  *{margin:0;padding:0;box-sizing:border-box;font-family:var(--font)}
  html{scroll-behavior:smooth}
  @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
  body{background:
    radial-gradient(1100px 560px at 88% -120px,rgba(255,122,82,.13),transparent 62%),
    radial-gradient(900px 520px at -12% 26%,rgba(140,110,255,.09),transparent 55%),
    var(--bg);
    color:var(--body);line-height:1.65;font-size:16px;-webkit-font-smoothing:antialiased}
  .wrap{max-width:1180px;margin:0 auto;padding:0 28px}
  h1,h2,h3{color:var(--txt);letter-spacing:-.02em}
  a{color:var(--acc)}
  :focus-visible{outline:2px solid var(--acc);outline-offset:2px;border-radius:6px}
  ::selection{background:rgba(255,138,76,.35)}

  /* nav */
  .nav{position:sticky;top:0;z-index:60;background:rgba(6,10,19,.82);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
  .nav .wrap{display:flex;align-items:center;gap:4px;min-height:var(--navh);flex-wrap:wrap;padding-top:6px;padding-bottom:6px}
  .logo{font-weight:800;font-size:16px;color:var(--txt);text-decoration:none;letter-spacing:-.3px;margin-right:auto;display:inline-flex;align-items:center;gap:9px}
  .logo .mark{width:26px;height:26px;border-radius:8px;background:var(--grad);display:inline-flex;align-items:center;justify-content:center;flex:0 0 26px}
  .logo .mark svg{width:12px;height:12px;display:block}
  .logo b{color:var(--acc)}
  .nlink{color:var(--dim);text-decoration:none;font-size:14px;font-weight:600;padding:8px 13px;border-radius:10px;transition:color .15s,background .15s}
  .nlink:hover{color:var(--txt);background:rgba(255,255,255,.06)}
  .nlink.on{color:var(--txt);background:rgba(255,180,84,.10);box-shadow:inset 0 0 0 1px rgba(255,180,84,.28)}
  .nlink.gh{color:#150a05;background:var(--grad);font-weight:800;padding:8px 15px;border-radius:11px;margin-left:6px;box-shadow:0 6px 18px rgba(255,110,70,.28)}
  .nlink.gh:hover{filter:brightness(1.07);color:#150a05}

  /* hero */
  .hero{padding:72px 0 58px}
  .hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:52px;align-items:center}
  .kicker{display:inline-flex;align-items:center;gap:8px;font-size:12px;font-weight:800;letter-spacing:1.8px;text-transform:uppercase;color:var(--acc);background:rgba(255,180,84,.08);border:1px solid rgba(255,180,84,.26);padding:7px 14px;border-radius:99px}
  .kicker .dot{width:7px;height:7px;border-radius:99px;background:var(--grad);box-shadow:0 0 10px rgba(255,138,76,.8)}
  h1{font-size:clamp(32px,4.6vw,50px);font-weight:900;line-height:1.08;margin-top:22px}
  h1 .grad{background:var(--grad);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
  .lede{color:var(--dim);font-size:17px;max-width:560px;margin-top:16px}
  .lede b{color:var(--body)}
  .checks{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
  .check{display:inline-flex;align-items:center;gap:8px;font-size:13.5px;font-weight:600;color:var(--body);background:var(--surface);border:1px solid var(--line);border-radius:99px;padding:8px 14px}
  .check svg{width:13px;height:13px;flex:0 0 13px}
  .back{display:inline-flex;align-items:center;gap:7px;margin-top:22px;color:var(--acc);text-decoration:none;font-weight:700;font-size:14px}
  .back:hover{text-decoration:underline}

  /* hero mock */
  .mock{background:linear-gradient(180deg,#0e1526,#0a0f1c);border:1px solid var(--line2);border-radius:20px;box-shadow:var(--shadow);overflow:hidden}
  .mock-bar{height:42px;display:flex;align-items:center;gap:8px;padding:0 16px;border-bottom:1px solid var(--line);background:rgba(255,255,255,.025)}
  .mock-bar i{width:11px;height:11px;border-radius:99px;display:inline-block}
  .mock-bar i:nth-child(1){background:#ff5f57}.mock-bar i:nth-child(2){background:#febc2e}.mock-bar i:nth-child(3){background:#28c840}
  .mock-url{margin-left:10px;flex:1;background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:8px;font-size:11.5px;color:var(--dim);padding:4px 12px;font-family:var(--mono);white-space:nowrap;overflow:hidden}
  .mock-body{padding:20px;display:grid;gap:12px}
  .mock-search{display:flex;align-items:center;gap:9px;background:rgba(255,255,255,.045);border:1px solid var(--line);border-radius:12px;padding:12px 15px;font-size:13.5px;color:var(--body)}
  .mock-search .cursor{width:1.5px;height:16px;background:var(--acc);animation:blink 1.1s steps(1) infinite}
  @keyframes blink{50%{opacity:0}}
  .mhit{display:flex;align-items:center;gap:10px;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:11px 14px;font-size:13.5px}
  .mhit b{color:var(--txt);font-weight:800}
  .mhit .mnote{color:var(--dim);font-size:11.5px;margin-left:auto}
  .mhit.hl{border-color:rgba(61,220,151,.4);background:rgba(61,220,151,.06)}
  .mcopy{background:var(--grad);color:#150a05;font-weight:800;font-size:11.5px;border-radius:8px;padding:6px 12px;white-space:nowrap;box-shadow:0 6px 16px rgba(255,110,70,.28)}
  .mock-tag{font-size:10.5px;color:var(--ok);font-weight:700;display:inline-flex;align-items:center;gap:6px}
  .mock-tag i{width:6px;height:6px;border-radius:99px;background:var(--ok)}

  /* howto */
  .howto{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:34px;text-align:left}
  .hcard{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:18px 20px}
  .hcard .ht{font-size:19px;line-height:1;margin-bottom:10px;display:block}
  .hcard b{display:block;margin-bottom:5px;color:var(--txt);font-size:14.5px}
  .hcard small{color:var(--dim);font-size:13px;line-height:1.6}

  /* search bar */
  .bar{position:sticky;top:var(--navh);z-index:40;background:rgba(6,10,19,.88);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line);padding:16px 0}
  .bar .wrap{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
  #q{flex:1;min-width:210px;background:var(--surface2);border:1px solid var(--line);color:var(--txt);border-radius:12px;padding:12px 16px;font-size:15px;outline:none;transition:border-color .15s,box-shadow .15s}
  #q:focus{border-color:var(--acc);box-shadow:0 0 0 3px rgba(255,180,84,.14)}
  .tf{background:var(--surface);border:1px solid var(--line);color:var(--dim);border-radius:99px;padding:9px 16px;font-size:13.5px;font-weight:700;cursor:pointer;transition:all .15s}
  .tf:hover{color:var(--txt);border-color:var(--line2)}
  .tf.on{color:#150a05;background:var(--grad);border-color:transparent;box-shadow:0 6px 16px rgba(255,110,70,.25)}
  .xa{background:rgba(255,255,255,.04);border:1px solid var(--line2);color:var(--body);border-radius:99px;padding:9px 15px;font-size:13px;font-weight:700;cursor:pointer;transition:all .15s}
  .xa:hover{color:var(--acc);border-color:rgba(255,180,84,.4)}
  #count{color:var(--dim);font-size:13.5px;font-weight:600;margin-left:auto;white-space:nowrap}

  /* skill cards */
  section{padding:44px 0}
  .card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);margin-top:18px;overflow:hidden;transition:border-color .15s,background .15s;scroll-margin-top:calc(var(--navh) + 70px)}
  .card:hover{border-color:var(--line2)}
  .chead{display:flex;gap:14px;align-items:center;flex-wrap:wrap;padding:20px 22px 0}
  .tile{width:44px;height:44px;border-radius:13px;display:flex;align-items:center;justify-content:center;font-size:21px;flex:0 0 44px;background:var(--grad-soft);border:1px solid rgba(255,180,84,.3)}
  .tile.t1{background:rgba(61,220,151,.10);border-color:rgba(61,220,151,.3)}
  .tile.t2{background:rgba(167,139,250,.10);border-color:rgba(167,139,250,.3)}
  .tile.t3{background:rgba(86,204,242,.10);border-color:rgba(86,204,242,.3)}
  .cnames{flex:1;min-width:200px}
  .card h2{font-size:19px;font-weight:800}
  .v{color:#7e8aa8;font-size:12px;font-family:var(--mono)}
  .copy{background:var(--grad);color:#150a05;border:0;border-radius:11px;padding:9px 18px;font-weight:800;cursor:pointer;font-size:13px;white-space:nowrap;box-shadow:0 6px 16px rgba(255,110,70,.25);transition:transform .15s,filter .15s}
  .copy:hover{filter:brightness(1.07);transform:translateY(-1px)}
  .copy.ok{background:rgba(61,220,151,.14);color:var(--ok);border:1px solid rgba(61,220,151,.4);box-shadow:none}
  .cmeta{display:flex;gap:8px;align-items:center;flex-wrap:wrap;padding:10px 22px 0}
  .pill{display:inline-flex;align-items:center;font-size:11px;font-weight:700;padding:4px 11px;border-radius:99px;background:rgba(255,255,255,.05);border:1px solid var(--line);color:var(--dim);white-space:nowrap}
  .pill.t1{color:var(--ok);border-color:rgba(61,220,151,.35);background:rgba(61,220,151,.08)}
  .pill.t2{color:var(--vio);border-color:rgba(167,139,250,.35);background:rgba(167,139,250,.08)}
  .pill.t3{color:var(--cyan);border-color:rgba(86,204,242,.35);background:rgba(86,204,242,.08)}
  .cbody{padding:10px 22px 20px}
  .desc{color:var(--body);margin-top:2px;font-size:14.5px;line-height:1.65}
  .goal{color:var(--dim);font-size:13.5px;margin-top:6px;line-height:1.6}
  details{border-top:1px solid var(--line);background:rgba(255,255,255,.015)}
  summary{padding:13px 22px;font-weight:700;cursor:pointer;display:flex;align-items:center;gap:11px;list-style:none;color:var(--txt);font-size:14px}
  summary::-webkit-details-marker{display:none}
  summary::before{content:"+";flex:0 0 auto;width:22px;height:22px;border-radius:99px;background:rgba(255,255,255,.06);border:1px solid var(--line);display:inline-flex;align-items:center;justify-content:center;font-weight:800;color:var(--acc);transition:transform .2s}
  details[open] summary::before{transform:rotate(45deg);background:var(--grad-soft);border-color:rgba(255,180,84,.4)}
  summary .sv{color:#7e8aa8;font-weight:600;font-size:12px;margin-left:auto;white-space:nowrap}
  pre{background:#080d18;border-top:1px solid var(--line);padding:18px 22px;overflow-x:auto;white-space:pre-wrap;word-break:break-word;font-size:13px;line-height:1.6;color:#d7dcEA;font-family:var(--mono)}
  .box{padding:14px 22px 2px;font-size:14px}
  .box h3{font-size:11.5px;letter-spacing:1.4px;text-transform:uppercase;color:var(--acc);margin-bottom:7px}
  .box ul{list-style:none}
  .box li{padding:3px 0;color:var(--dim);font-size:13.5px;line-height:1.6}
  .box li::before{content:"· ";color:var(--acc);font-weight:900}
  .src{color:#5f6b87;font-size:11.5px;padding:12px 22px 18px;font-family:var(--mono)}
  .src code{font-family:var(--mono)}
  .none{display:none!important}
  #nomatch{color:var(--dim);padding:26px 0}

  /* footer */
  footer{border-top:1px solid var(--line);padding:44px 0 52px;margin-top:24px}
  footer .wrap{display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap}
  footer .fl{display:flex;gap:18px;flex-wrap:wrap}
  footer a{color:var(--dim);text-decoration:none;font-size:14px;font-weight:600}
  footer a:hover{color:var(--acc)}
  .fnote{color:#5f6b87;font-size:13px;line-height:1.7}
  .fnote code{font-family:var(--mono);background:rgba(255,255,255,.06);border-radius:5px;padding:1px 6px;font-size:12px}

  #btt{position:fixed;right:22px;bottom:22px;z-index:70;width:44px;height:44px;border-radius:99px;border:1px solid var(--line2);background:rgba(10,16,30,.9);backdrop-filter:blur(8px);color:var(--acc);font-size:18px;cursor:pointer;display:flex;align-items:center;justify-content:center;opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;transform:translateY(8px)}
  #btt.show{opacity:1;pointer-events:auto;transform:none}
  #btt:hover{border-color:var(--acc)}

  @media(max-width:980px){
    .hero{padding:52px 0 46px}
    .hero .wrap{grid-template-columns:1fr;gap:40px}
    .hero .mock{max-width:560px}
    .howto{grid-template-columns:1fr 1fr}
  }
  @media(max-width:640px){
    .wrap{padding:0 20px}
    .howto{grid-template-columns:1fr}
    #count{width:100%;margin-left:0}
    .nlink{padding:7px 10px;font-size:13.5px}
    .nlink.gh{margin-left:0}
    summary{flex-wrap:wrap}
    summary .sv{display:none}
  }
</style>
</head>
<body>

<nav class="nav"><div class="wrap">
  <a class="logo" href="index.html"><span class="mark"><svg viewBox="0 0 12 12" fill="none"><path d="M2 1.5l8.5 4.5L2 10.5z" fill="#150a05"/></svg></span>creator-<b>ai</b>-stack</a>
  <a class="nlink" href="index.html">Home</a>
  <a class="nlink on" href="skills.html">Skill Library</a>
  <a class="nlink" href="videos.html">Video Examples</a>
  <a class="nlink" href="ai.html">AI Studio</a>
  <a class="nlink gh" href="https://github.com/DKUMARGUPTA/creator-ai-stack">GitHub ↗</a>
</div></nav>

<header class="hero">
  <div class="wrap">
    <div>
      <span class="kicker"><i class="dot"></i>Skill Library · works online + offline</span>
      <h1>Every prompt, <span class="grad">free to copy</span></h1>
      <p class="lede">__SKILL_COUNT__ self-owned AI skills for the full YouTube pipeline. Open any skill, <b>copy the prompt, paste into your AI chat</b> with your content. No login, no API keys, no payment.</p>
      <div class="checks">
        <span class="check"><svg viewBox="0 0 14 14" fill="none"><path d="M2.5 7.5l3 3 6-7" stroke="#3ddc97" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Search + filters</span>
        <span class="check"><svg viewBox="0 0 14 14" fill="none"><path d="M2.5 7.5l3 3 6-7" stroke="#3ddc97" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>One-click copy</span>
        <span class="check"><svg viewBox="0 0 14 14" fill="none"><path d="M2.5 7.5l3 3 6-7" stroke="#3ddc97" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Offline single file</span>
      </div>
      <a class="back" href="index.html">← Back to creator-ai-stack home</a>
    </div>
    <div class="mock" aria-hidden="true">
      <div class="mock-bar"><i></i><i></i><i></i><span class="mock-url">skills.html — saved offline, still works</span></div>
      <div class="mock-body">
        <div class="mock-search">🔍 yt-script — spoken Hinglish<span class="cursor"></span></div>
        <div class="mhit hl"><b>yt-script</b><span class="mnote">Spoken Hinglish script</span><span class="mcopy">Copy prompt</span></div>
        <div class="mhit"><b>yt-viral</b><span class="mnote">Outlier ideas + hooks</span></div>
        <div class="mhit"><b>yt-package</b><span class="mnote">Titles, tags, description</span></div>
        <span class="mock-tag"><i></i>Copied ✓ — paste into any AI chat</span>
      </div>
    </div>
  </div>
</header>

<div class="bar">
  <div class="wrap">
    <input id="q" type="search" placeholder="Search skills — e.g. subtitle, dub, thumbnail, retention…" aria-label="Search skills">
    <button class="tf on" data-f="all">All</button>
    <button class="tf" data-f="tier-1-free">Tier 1</button>
    <button class="tf" data-f="tier-2-transcript">Tier 2</button>
    <button class="tf" data-f="tier-3-analytics">Tier 3</button>
    <button class="xa" id="xall" type="button">Expand all</button>
    <button class="xa" id="xnone" type="button">Collapse all</button>
    <span id="count">__SKILL_COUNT__ skills</span>
  </div>
</div>

<section>
  <div class="wrap" id="list">
__CARDS__
  </div>
  <div class="wrap"><p id="nomatch" class="none">No skill matches that search. Try shorter words — e.g. "voice", "srt", "hook".</p></div>
</section>

<footer>
  <div class="wrap">
    <div class="fnote">Skill Library · creator-ai-stack · MIT license · free forever<br>Regenerate: <code>python3 scripts/build-library.py</code> — page save karke offline bhi chalega</div>
    <div class="fl">
      <a href="https://github.com/DKUMARGUPTA/creator-ai-stack">GitHub</a>
      <a href="index.html">Landing page</a>
      <a href="videos.html">40 Video Examples</a>
      <a href="ai.html">AI Studio + Free APIs</a>
    </div>
  </div>
</footer>

<button id="btt" aria-label="Back to top">↑</button>

<script>
(function(){
  var q=document.getElementById('q'),count=document.getElementById('count'),nomatch=document.getElementById('nomatch');
  var cards=[].slice.call(document.querySelectorAll('.card'));
  var boxes=[].slice.call(document.querySelectorAll('details.promptbox'));
  var filter='all';
  function apply(){
    var term=q.value.toLowerCase().trim(),shown=0;
    cards.forEach(function(c){
      var okF=(filter==='all'||c.dataset.tier===filter);
      var okT=!term||c.textContent.toLowerCase().indexOf(term)>-1;
      var vis=okF&&okT;
      c.classList.toggle('none',!vis);
      if(vis)shown++;
    });
    count.textContent=shown+(shown===1?' skill':' skills');
    nomatch.classList.toggle('none',shown!==0);
  }
  q.addEventListener('input',apply);
  [].slice.call(document.querySelectorAll('.tf')).forEach(function(b){
    b.addEventListener('click',function(){
      [].slice.call(document.querySelectorAll('.tf')).forEach(function(x){x.classList.remove('on')});
      b.classList.add('on');filter=b.dataset.f;apply();
    });
  });
  document.getElementById('xall').addEventListener('click',function(){boxes.forEach(function(d){d.open=true})});
  document.getElementById('xnone').addEventListener('click',function(){boxes.forEach(function(d){d.open=false})});
  function copyText(t,btn){
    if(navigator.clipboard&&navigator.clipboard.writeText&&window.isSecureContext){
      navigator.clipboard.writeText(t).then(function(){ok(btn)},function(){fallback(t,btn)});
    }else{fallback(t,btn)}
  }
  function fallback(t,btn){
    var ta=document.createElement('textarea');
    ta.value=t;ta.style.position='fixed';ta.style.opacity='0';
    document.body.appendChild(ta);ta.select();
    try{document.execCommand('copy');ok(btn)}catch(e){btn.textContent='Select manually'}
    document.body.removeChild(ta);
  }
  function ok(btn){var old=btn.textContent;btn.textContent='Copied ✓';btn.classList.add('ok');
    setTimeout(function(){btn.textContent=old;btn.classList.remove('ok')},1600)}
  [].slice.call(document.querySelectorAll('.copy')).forEach(function(btn){
    btn.addEventListener('click',function(){
      copyText(btn.closest('.card').querySelector('pre').textContent,btn);
    });
  });
  var btt=document.getElementById('btt');
  function sc(){btt.classList.toggle('show',window.scrollY>600)}
  window.addEventListener('scroll',sc,{passive:true});sc();
  btt.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});
})();
</script>

</body>
</html>
"""

EMOJI = {
    "yt-audit": "🧭", "yt-chapters": "⏱️", "yt-comment": "💬", "yt-dub": "🔊",
    "yt-edit": "✂️", "yt-package": "📦", "yt-plan": "🗺️", "yt-qa": "✅",
    "yt-research": "🔍", "yt-retention": "📈", "yt-script": "✍️", "yt-seo": "🔎",
    "yt-shorts": "📱", "yt-styles": "🎭", "yt-subtitles": "📝", "yt-translate": "🌐",
    "yt-viral": "🚀", "yt-visual": "🎨", "yt-voice": "🎙️", "yt-reference": "🔖",
    "yt-transcript": "📄", "yt-studio": "📊",
}

TIER_CLASS = {
    "tier-1-free": "t1",
    "tier-2-transcript": "t2",
    "tier-3-analytics": "t3",
}


def card_html(s, index):
    not_use = ""
    if s["not_use"]:
        not_use = '<div class="box"><h3>When NOT to use</h3><ul>%s</ul></div>' % "".join(
            "<li>%s</li>" % rich(x) for x in s["not_use"]
        )
    limits = ""
    if s["limits"]:
        limits = '<div class="box"><h3>Honest limits</h3><ul>%s</ul></div>' % "".join(
            "<li>%s</li>" % rich(x) for x in s["limits"]
        )
    words = len(s["prompt"].split())
    dir_name = s["path"].split("/")[-2]
    emoji = EMOJI.get(dir_name, "🎯")
    tcls = TIER_CLASS.get(s["tier_dir"], "t1")
    open_attr = " open" if index == 0 else ""
    return (
        '<div class="card" id="%s" data-tier="%s">\n'
        '  <div class="chead"><span class="tile %s">%s</span>'
        '<div class="cnames"><h2>%s</h2><span class="v">v%s · %d words</span></div>'
        '<button class="copy" type="button">Copy prompt</button></div>\n'
        '  <div class="cmeta"><span class="pill %s">%s</span><span class="pill">%s</span></div>\n'
        '  <div class="cbody">\n'
        '  <p class="desc">%s</p>\n'
        '  <p class="goal">%s</p>\n'
        '  </div>\n'
        '  <details class="promptbox"%s><summary>Copy-Paste Prompt · %d words'
        '<span class="sv">paste into any AI chat + your content</span></summary>\n'
        "<pre>%s</pre></details>\n"
        "%s%s\n"
        '  <p class="src">source: <code>%s</code></p>\n'
        "</div>"
    ) % (
        s["name"],
        s["tier_dir"],
        tcls,
        emoji,
        html.escape(s["name"]),
        html.escape(s["version"]),
        words,
        tcls,
        s["tier"],
        s["tier_note"],
        rich(s["description"]),
        rich(s["goal"]),
        open_attr,
        words,
        html.escape(s["prompt"]),
        not_use,
        limits,
        html.escape(s["path"]),
    )

    not_use = ""
    if s["not_use"]:
        not_use = '<div class="box"><h3>When NOT to use</h3><ul>%s</ul></div>' % "".join(
            "<li>%s</li>" % rich(x) for x in s["not_use"]
        )
    limits = ""
    if s["limits"]:
        limits = '<div class="box"><h3>Honest limits</h3><ul>%s</ul></div>' % "".join(
            "<li>%s</li>" % rich(x) for x in s["limits"]
        )
    words = len(s["prompt"].split())
    return (
        '<div class="card" id="%s" data-tier="%s">\n'
        '  <div class="chead"><h2>%s</h2><span class="v">v%s</span>'
        '<span class="pill">%s</span><span class="pill" style="color:var(--dim)">%s</span>'
        '<button class="copy" type="button">Copy prompt</button></div>\n'
        '  <p class="desc">%s</p>\n'
        '  <p class="goal">%s</p>\n'
        '  <details open><summary><span class="arrow">▸</span> Copy-Paste Prompt · %d words'
        '<span class="v" style="margin-left:8px">paste into any AI chat + your content</span></summary>\n'
        "<pre>%s</pre></details>\n"
        "%s%s\n"
        '  <p class="src">source: <code>%s</code></p>\n'
        "</div>"
    ) % (
        s["name"],
        s["tier_dir"],
        html.escape(s["name"]),
        html.escape(s["version"]),
        s["tier"],
        s["tier_note"],
        rich(s["description"]),
        rich(s["goal"]),
        words,
        html.escape(s["prompt"]),
        not_use,
        limits,
        html.escape(s["path"]),
    )


def main():
    skills = collect_skills()
    if not skills:
        print("FAIL: no SKILL.md found under skills/")
        return 1
    missing = [s["name"] for s in skills if len(s["prompt"].split()) < 50]
    if missing:
        print("FAIL: prompt missing/too short for: %s" % ", ".join(missing))
        return 1
    cards = "\n".join(card_html(s, i) for i, s in enumerate(skills))
    page = TEMPLATE.replace("__CARDS__", cards).replace(
        "__SKILL_COUNT__", str(len(skills))
    )
    OUT.write_text(page, encoding="utf-8")
    kb = OUT.stat().st_size / 1024
    print("OK: %d skills -> %s (%.0f KB)" % (len(skills), OUT, kb))
    for s in skills:
        print("  - %-14s %s · prompt %d words · limits %d" % (
            s["name"], s["tier"], len(s["prompt"].split()), len(s["limits"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
