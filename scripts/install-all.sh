#!/usr/bin/env bash
# creator-ai-stack installer — 100% self-owned.
# Clones ONLY this repo. No third-party skill repos, no external MCP servers.
set -e

REPO="https://github.com/DKUMARGUPTA/creator-ai-stack.git"
SKILLS_DIR="${HOME}/.claude/skills"
TEMPLATES_DIR="${HOME}/.claude/templates"
TMP="$(mktemp -d)"

echo "==> Cloning creator-ai-stack (shallow)..."
git clone --depth 1 "$REPO" "$TMP"

echo "==> Installing Tier 1 skills (16) + Tier 2/3 (3)..."
mkdir -p "$SKILLS_DIR" "$TEMPLATES_DIR"
cp -r "$TMP"/skills/tier-1-free/* "$SKILLS_DIR"/
cp -r "$TMP"/skills/tier-2-transcript/yt-transcript "$SKILLS_DIR"/
cp -r "$TMP"/skills/tier-2-transcript/yt-reference "$SKILLS_DIR"/
cp -r "$TMP"/skills/tier-3-analytics/yt-studio "$SKILLS_DIR"/

echo "==> Installing templates..."
cp -r "$TMP"/templates/* "$TEMPLATES_DIR"/

echo "==> Cleaning up..."
rm -rf "$TMP"

echo ""
echo "Done. Installed skills:"
ls -1 "$SKILLS_DIR" | sed 's/^/  - /'
echo ""
echo "Restart Claude, then try:"
echo "  'Use yt-viral to find 10 video ideas for my channel.'"
