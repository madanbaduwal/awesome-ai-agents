#!/usr/bin/env bash
# One-time setup. Run from the repo root:  bash scripts/setup.sh
set -euo pipefail
cd "$(dirname "$0")/.."

# 1. Remove the old root files that now live elsewhere (only if the new copy is identical / they're empty)
if [ -f Content-creations.md ] && cmp -s Content-creations.md my-collections/content-creation/Content-creations.md; then
  git rm -q --cached Content-creations.md 2>/dev/null || true; rm -f Content-creations.md
  echo "Moved Content-creations.md -> my-collections/content-creation/"
fi
for f in Readme.md tools-skills-funstions.md; do
  if [ -f "$f" ] && [ ! -s "$f" ]; then git rm -q --cached "$f" 2>/dev/null || true; rm -f "$f"; echo "Removed empty $f"; fi
done

# 2. Install the weekly GitHub Action (kept in scripts/ because it couldn't be written to .github/ directly)
mkdir -p .github/workflows
cp -n scripts/sync-upstream.workflow.yml .github/workflows/sync-upstream.yml && echo "Installed .github/workflows/sync-upstream.yml"

# 3. Track the original list as a git remote (handy for `git log upstream/main`)
git remote get-url upstream >/dev/null 2>&1 || git remote add upstream https://github.com/e2b-dev/awesome-ai-agents.git
git fetch -q upstream || echo "(could not fetch upstream remote; the sync script clones it anyway)"

# 4. Pull the latest list and download every remote image into assets/external/
python3 scripts/sync_upstream.py

echo
echo "Done. Review with 'git status', then:  git add -A && git commit -m 'Localize images, add agent-ecosystem' && git push"
