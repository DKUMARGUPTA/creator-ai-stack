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
  :root{--bg:#0a0e15;--bg2:#0d1320;--card:#121a29;--line:#22304a;--txt:#e9edf6;--dim:#94a1bd;--acc:#ffb454;--acc2:#ff7a52;--ok:#3ddc97;--warn:#fbbf24;}
  *{margin:0;padding:0;box-sizing:border-box;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
  body{background:var(--bg);color:var(--txt);line-height:1.6}
  .wrap{max-width:1080px;margin:0 auto;padding:0 24px}
  header{padding:56px 0 32px;text-align:center;background:radial-gradient(900px 420px at 50% -8%,rgba(255,160,84,.16),transparent 62%),linear-gradient(180deg,#0e1526 0%,var(--bg) 80%)}
  h1{font-size:36px;font-weight:900;line-height:1.2}
  h1 span{background:linear-gradient(135deg,var(--acc),var(--acc2));-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:var(--acc)}
  .sub{color:var(--dim);max-width:680px;margin:14px auto 0;font-size:16px}
  .bar{position:sticky;top:54px;z-index:9;background:rgba(10,14,21,.95);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);padding:14px 0}
  .bar .wrap{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
  #q{flex:1;min-width:200px;background:var(--card);border:1px solid var(--line);color:var(--txt);border-radius:10px;padding:10px 14px;font-size:15px}
  .tf{background:var(--card);border:1px solid var(--line);color:var(--dim);border-radius:10px;padding:9px 14px;font-size:14px;cursor:pointer}
  .tf.on{color:var(--acc);border-color:var(--acc)}
  #count{color:var(--dim);font-size:14px;margin-left:auto}
  .back{display:inline-block;margin-top:20px;color:var(--acc);text-decoration:none;font-weight:700;font-size:14px}
  .howto{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:26px;text-align:left}
  .hcard{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
  .hcard b{display:block;margin-bottom:4px}
  .hcard small{color:var(--dim);font-size:13px}
  section{padding:28px 0}
  .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;margin-top:16px}
  .chead{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
  .card h2{font-size:22px;font-weight:900}
  .v{color:var(--dim);font-size:12px}
  .pill{display:inline-block;font-size:11px;padding:2px 10px;border-radius:99px;background:#1d2436;color:var(--acc);white-space:nowrap}
  .desc{color:var(--txt);margin-top:8px}
  .goal{color:var(--dim);font-size:14px;margin-top:8px}
  details{margin-top:14px;border:1px solid var(--line);border-radius:12px;background:#10141f}
  summary{padding:12px 16px;font-weight:700;cursor:pointer;display:flex;align-items:center;gap:10px;list-style:none}
  summary::-webkit-details-marker{display:none}
  summary .arrow{color:var(--acc)}
  pre{background:#0b0d12;border-top:1px solid var(--line);padding:16px;overflow-x:auto;white-space:pre-wrap;word-break:break-word;font-size:13px;line-height:1.55;color:#d7dcEA}
  .copy{margin-left:auto;background:linear-gradient(90deg,var(--acc),var(--acc2));color:#0b0d12;border:0;border-radius:8px;padding:7px 16px;font-weight:800;cursor:pointer;font-size:13px;white-space:nowrap}
  .copy.ok{background:#1d2436;color:var(--acc);outline:1px solid var(--acc)}
  .box{margin-top:12px;font-size:14px}
  .box h3{font-size:13px;letter-spacing:1px;text-transform:uppercase;color:var(--acc);margin-bottom:6px}
  .box ul{list-style:none}
  .box li{padding:3px 0;color:var(--dim);font-size:14px}
  .box li::before{content:"· ";color:var(--acc);font-weight:900}
  .src{color:#5b6478;font-size:11px;margin-top:12px}
  footer{padding:36px 0 44px;border-top:1px solid var(--line);color:var(--dim);font-size:14px;text-align:center}
  footer a{color:var(--acc)}
  .none{display:none!important}
  @media(max-width:640px){h1{font-size:28px}#count{width:100%;margin-left:0}}
  /* top nav */
  .nav{position:sticky;top:0;z-index:50;background:rgba(10,14,21,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
  .nav .wrap{display:flex;align-items:center;gap:14px;height:54px;overflow-x:auto;white-space:nowrap;scrollbar-width:none}
  .nav .wrap::-webkit-scrollbar{display:none}
  .logo{font-weight:900;font-size:15px;color:var(--txt);text-decoration:none;letter-spacing:-.3px;margin-right:auto}
  .logo b{color:var(--acc)}
  .nlink{color:var(--dim);text-decoration:none;font-size:13.5px;font-weight:600;padding:6px 10px;border-radius:8px}
  .nlink:hover{color:var(--txt);background:rgba(255,180,84,.08)}
  .nlink.on{color:var(--acc)}
  .nlink.gh{color:var(--txt);background:linear-gradient(135deg,var(--acc),var(--acc2));font-weight:800;padding:7px 14px;border-radius:9px}
</style>
</head>
<body>

<nav class="nav"><div class="wrap">
<a class="logo" href="index.html">creator-<b>ai</b>-stack</a>
  <a class="nlink" href="index.html">Home</a>
  <a class="nlink on" href="skills.html">Skill Library</a>
  <a class="nlink" href="videos.html">Video Examples</a>
  <a class="nlink" href="ai.html">AI Studio</a>
  <a class="nlink gh" href="https://github.com/DKUMARGUPTA/creator-ai-stack">GitHub ↗</a>
</div></nav>

<header>
  <div class="wrap">
    <h1>creator-ai-stack<br><span>Skill Library — every prompt, free to copy</span></h1>
    <p class="sub">__SKILL_COUNT__ self-owned AI skills for the full YouTube pipeline. Open any skill, copy the prompt, paste it into your AI chat with your content. No login, no API keys, no payment.</p>
    <a class="back" href="index.html">← Back to creator-ai-stack home</a>
    <div class="howto">
      <div class="hcard"><span class="pill">Web · online</span><b>Use it right here</b><small>You are already set. Search, hit Copy, paste into any AI chat. Nothing to install.</small></div>
      <div class="hcard"><span class="pill">Offline · single file</span><b>Save this page</b><small>Ctrl/Cmd+S now. The saved file IS the whole library — double-click it later with zero internet; search, filters and copy buttons still work.</small></div>
      <div class="hcard"><span class="pill">Offline · full stack</span><b>Clone the repo</b><small>git clone → CLI + voice (ChatTTS) + thumbnails (SVG) + captions (whisper) all run on your machine — 100% local, ₹0. Or grab the <a style="color:var(--acc)" href="https://github.com/DKUMARGUPTA/creator-ai-stack/archive/refs/heads/main.zip">repo ZIP</a>.</small></div>
    </div>
  </div>
</header>

<div class="bar">
  <div class="wrap">
    <input id="q" type="search" placeholder="Search skills, e.g. subtitle, dub, thumbnail, retention…" aria-label="Search skills">
    <button class="tf on" data-f="all">All</button>
    <button class="tf" data-f="tier-1-free">Tier 1</button>
    <button class="tf" data-f="tier-2-transcript">Tier 2</button>
    <button class="tf" data-f="tier-3-analytics">Tier 3</button>
    <span id="count">__SKILL_COUNT__ skills</span>
  </div>
</div>

<section>
  <div class="wrap" id="list">
__CARDS__
  </div>
  <div class="wrap"><p id="nomatch" class="none" style="color:var(--dim);padding:24px 0">No skill matches that search. Try shorter words — e.g. "voice", "srt", "hook".</p></div>
</section>

<footer>
  <div class="wrap">
    Skill Library · creator-ai-stack · MIT license · free forever<br>
    Regenerate: <code>python3 scripts/build-library.py</code> ·
    <a href="https://github.com/DKUMARGUPTA/creator-ai-stack">GitHub</a> ·
    <a href="index.html">Landing page</a> ·
    <a href="videos.html">40 Video Examples</a> ·
    <a href="ai.html">AI Studio + Free APIs</a>
  </div>
</footer>

<script>
(function(){
  var q=document.getElementById('q'),count=document.getElementById('count'),nomatch=document.getElementById('nomatch');
  var cards=[].slice.call(document.querySelectorAll('.card'));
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
})();
</script>

</body>
</html>
"""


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
