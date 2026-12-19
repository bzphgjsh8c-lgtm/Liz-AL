#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
for tool in node npm git ffmpeg ffprobe blender uv pkg-config; do
    command -v "$tool" >/dev/null || { echo "Missing $tool. See README.md." >&2; exit 1; }
done
npm ci --no-audit --no-fund
if [[ -z "${CHROME_PATH:-}" && ! -x /usr/bin/chromium && ! -x /usr/bin/google-chrome ]]; then
    ./node_modules/.bin/playwright install chromium
fi
if [[ ! -e .agents/skills/remotion-best-practices/SKILL.md ]]; then
    DISABLE_TELEMETRY=1 npx --yes skills@1.11.0 install --frozen-lockfile -a codex
fi
node scripts/skills-check.mjs
bash scripts/setup-manim.sh
node scripts/check-config.mjs
