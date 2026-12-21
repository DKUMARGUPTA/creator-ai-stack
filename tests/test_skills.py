#!/usr/bin/env python3
"""test_skills.py — structural validation suite for creator-ai-stack.

Zero dependencies (stdlib only). Run from the repo root:

    python3 tests/test_skills.py

What it checks:
  1. Repo skeleton files exist and are non-trivial
  2. Every SKILL.md has valid frontmatter + required sections + an extractable prompt
  3. CLI parses all skills, builds a pipeline, and embeds your idea via the context line
  4. Calendar CSV generation works
  5. Shell scripts pass `bash -n`
  6. SVG example files are well-formed XML with expected dimensions
  7. Colab notebook is valid JSON with nbformat 4
  8. Skill Library: build script regenerates skills.html deterministically;
     the page embeds every skill prompt with copy buttons and zero external resources

Exit code 0 = all green.
"""

import hashlib

import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cli"))

PASS, FAIL = [], []


def check(name, condition, detail=""):
    (PASS if condition else FAIL).append((name, detail))
    print(f"  [{'PASS' if condition else 'FAIL'}] {name}" + (f" — {detail}" if detail and not condition else ""))


# ---------------------------------------------------------------- skeleton

def test_skeleton():
    print("\n[1] Repo skeleton")
    required = {
        "README.md": 2000, "LICENSE": 500, "CHANGELOG.md": 300, "CONTRIBUTING.md": 1000,
        "START_HERE.md": 2000, "whatsapp-templates.md": 2000, "index.html": 2000,
        "scripts/install-all.sh": 500, "scripts/svg2png.sh": 300, "scripts/svg2mp4.sh": 400,
        "scripts/voice-setup.sh": 300, "scripts/voice-test.py": 500,
        "scripts/subtitle-gen.sh": 800, "scripts/build-library.py": 2000,
        "skills.html": 20000,
        "cli/creator-ai": 3000, "cli/config.example.yaml": 100, "cli/README.md": 1000,
        "notebooks/voice-colab.ipynb": 500,
        "docs/prompt-tips.md": 1000, "docs/languages.md": 1000,
        "docs/quality-rubrics.md": 1000, "docs/walkthrough-script.md": 1000,
        "docs/localization-guide.md": 2000,
        "templates/voice.md": 200, "templates/niche-profile.md": 200,
        "examples/real-video-workflow.md": 1000,
        "examples/ai-video-kaise-banaye/package.md": 2000,
        "examples/ai-video-kaise-banaye/audio-pipeline.md": 1000,
        "examples/tech-earbuds-under-2000/package.md": 2000,
        "examples/cooking-5-minute-breakfast/package.md": 2000,
        "examples/before-after/before-script.md": 500,
        "examples/before-after/after-script.md": 500,
        "examples/before-after/comparison.md": 500,
    }
    for rel, min_len in required.items():
        p = ROOT / rel
        ok = p.exists() and len(p.read_text(encoding="utf-8", errors="replace")) >= min_len
        check(f"exists+size: {rel}", ok, f"missing or smaller than {min_len} chars" if not ok else "")

    for rel in (".github/PULL_REQUEST_TEMPLATE.md",
                ".github/ISSUE_TEMPLATE/bug_report.md",
                ".github/ISSUE_TEMPLATE/skill_idea.md",
                ".github/ISSUE_TEMPLATE/result_share.md"):
        check(f"exists: {rel}", (ROOT / rel).exists())


# ---------------------------------------------------------------- skills

REQUIRED_SECTIONS = ["Copy-Paste Prompt", "Honest Limits"]


def extract_section(text, heading_pattern):
    m = re.search(heading_pattern, text, re.M)
    if not m:
        return ""
    start = m.end()
    rest = text[start:]
    nxt = re.search(r"^#+ ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def test_skills():
    print("\n[2] SKILL.md files")
    skills = sorted(ROOT.glob("skills/**/SKILL.md"))
    check("skill count >= 18", len(skills) >= 18, f"found {len(skills)}")
    for md in skills:
        text = md.read_text(encoding="utf-8", errors="replace")
        rel = md.relative_to(ROOT)
        fm = re.search(r"\A---\s*\n(.*?)\n---", text, re.S)
        check(f"frontmatter: {rel}", fm is not None and "name:" in fm.group(1) and "description:" in fm.group(1))
        for sec in REQUIRED_SECTIONS:
            check(f"section '{sec}': {md.parent.name}",
                  len(extract_section(text, rf"^#+ .*{sec}.*$")) > 0)
        section = extract_section(text, r"^#+ .*Copy-Paste Prompt.*$")
        check(f"prompt extractable+long: {md.parent.name}", len(section) > 300)
        check(f"no TODO/placeholder marks: {md.parent.name}",
              not re.search(r"TODO|FIXME|XXX", text), "leftover marker found")


# ---------------------------------------------------------------- CLI

def test_cli():
    print("\n[3] CLI behaviour")
    cli = str(ROOT / "cli" / "creator-ai")
    r = subprocess.run([sys.executable, cli, "list"], capture_output=True, text=True)
    check("creator-ai list exits 0", r.returncode == 0, r.stderr[-200:])
    check("list shows >=18 skills", r.stdout.count("tier-") >= 18, f"got {r.stdout.count('tier-')}")

    with tempfile.TemporaryDirectory() as td:
        r = subprocess.run(
            [sys.executable, cli, "run", "--idea", "test idea for suite",
             "--steps", "viral,script", "--config", str(Path(td) / "cfg.yaml")],
            capture_output=True, text=True, cwd=str(ROOT),
        )
        check("creator-ai run exits 0", r.returncode == 0, r.stderr[-200:])
        outdir = ROOT / "output" / "test-idea-for-suite"
        files_ok = all((outdir / f).exists() for f in
                       ("RUN.md", "01-viral.md", "01-viral-output.md", "02-script.md", "02-script-output.md"))
        check("run produced pipeline files", files_ok)
        if (outdir / "01-viral.md").exists():
            body = (outdir / "01-viral.md").read_text(encoding="utf-8", errors="replace")
            check("run embeds the idea via context line", "My idea: test idea for suite" in body)
        subprocess.run(["rm", "-rf", str(ROOT / "output" / "test-idea-for-suite")],
                       capture_output=True, text=True)

    r = subprocess.run(
        [sys.executable, cli, "calendar", "--ideas", "a,b", "--start", "2026-01-01",
         "--config", str(ROOT / "cli" / "config.example.yaml")],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    check("creator-ai calendar exits 0", r.returncode == 0, r.stderr[-200:])
    csv_path = ROOT / "output" / "content-calendar.csv"
    check("calendar CSV written", csv_path.exists())
    if csv_path.exists():
        check("calendar has 2 data rows", csv_path.read_text().count("\n") >= 3)
        csv_path.unlink()
    if (ROOT / "output").is_dir() and not any((ROOT / "output").iterdir()):
        (ROOT / "output").rmdir()


# ---------------------------------------------------------------- shell

def test_shell():
    print("\n[4] Shell scripts")
    for sh in sorted((ROOT / "scripts").glob("*.sh")):
        r = subprocess.run(["bash", "-n", str(sh)], capture_output=True, text=True)
        check(f"bash -n: {sh.name}", r.returncode == 0, r.stderr[-200:])


# ---------------------------------------------------------------- svg / notebook

def test_svg_and_notebook():
    print("\n[5] SVG assets + notebook")
    expected = {"examples/ai-video-kaise-banaye/thumbnail.svg": ("1280", "720"),
                "examples/ai-video-kaise-banaye/broll-intro.svg": ("1920", "1080")}
    for rel, (w, h) in expected.items():
        p = ROOT / rel
        if not p.exists():
            check(f"svg exists: {rel}", False)
            continue
        try:
            root = ET.parse(p).getroot()
            check(f"svg well-formed {w}x{h}: {rel}",
                  root.tag.endswith("svg") and root.get("width") == w and root.get("height") == h)
        except ET.ParseError as e:
            check(f"svg well-formed: {rel}", False, str(e))

    nb = ROOT / "notebooks" / "voice-colab.ipynb"
    try:
        data = json.loads(nb.read_text(encoding="utf-8"))
        check("notebook valid JSON + nbformat 4", data.get("nbformat") == 4)
        check("notebook has code cells", any(c["cell_type"] == "code" for c in data["cells"]))
    except Exception as e:
        check("notebook valid JSON", False, str(e))


def test_library():
    print("\n[6] Skill Library (web + offline)")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build-library.py")],
                       capture_output=True, text=True)
    check("build-library.py exits 0", r.returncode == 0, r.stderr[-200:])
    page_path = ROOT / "skills.html"
    page = page_path.read_text(encoding="utf-8") if page_path.exists() else ""
    skills = sorted(ROOT.glob("skills/**/SKILL.md"))
    n = len(skills)
    cards = page.count('data-tier="')
    buttons = page.count('class="copy"')
    prompts = page.count("<pre")
    limits = page.lower().count("limit")
    check(f"library has {n} cards", cards == n,
          f"got {cards}" if page else "page missing")
    check(f"library has {n} copy buttons", buttons == n, f"got {buttons}")
    check(f"library has {n} prompts", prompts == n, f"got {prompts}")
    check(f"library mentions limits {n}+ times", limits >= n, f"got {limits}")
    names_ok = all(p.parent.name in page for p in skills)
    check("every skill name present", names_ok)
    check("no external css/js resources", 'src="http' not in page and "<link" not in page,
          "external resource found — breaks offline use")
    check("offline hint present", "offline" in page.lower())
    for old in ("__CARDS__", "__SKILL_COUNT__"):
        check(f"no leftover template mark {old}", old not in page)
    r1 = subprocess.run([sys.executable, str(ROOT / "scripts" / "build-library.py")],
                        capture_output=True, text=True)
    h1 = hashlib.sha256(page_path.read_bytes()).hexdigest()
    r2 = subprocess.run([sys.executable, str(ROOT / "scripts" / "build-library.py")],
                        capture_output=True, text=True)
    h2 = hashlib.sha256(page_path.read_bytes()).hexdigest()
    check("regeneration is deterministic", r1.returncode == 0 and r2.returncode == 0 and h1 == h2)
    idx = (ROOT / "index.html").read_text(encoding="utf-8")
    check("landing page links the library", 'href="skills.html"' in idx)
    check("landing page mentions offline use", "offline" in idx.lower())


def main():
    print(f"creator-ai-stack structural tests — root: {ROOT}")
    test_skeleton()
    test_skills()
    test_cli()
    test_shell()
    test_svg_and_notebook()
    test_library()
    print(f"\n{'=' * 60}\n{len(PASS)} passed, {len(FAIL)} failed")
    if FAIL:
        print("\nFailures:")
        for name, detail in FAIL:
            print(f"  - {name}: {detail}")
        sys.exit(1)
    print("All green.")


if __name__ == "__main__":
    main()
