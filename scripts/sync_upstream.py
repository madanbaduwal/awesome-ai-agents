#!/usr/bin/env python3
"""Pull the latest e2b-dev/awesome-ai-agents list into this repo without touching your own folders.

What it does:
  1. Fetches upstream (shallow git clone into a temp dir, or --upstream-dir to use a local copy).
  2. Saves the untouched upstream README to .upstream/README.md and the commit hash to .upstream/COMMIT.
  3. Copies upstream images into assets/ (root-level images like image.png are moved into assets/ too).
  4. Rebuilds README.md = templates/README.header.md (yours) + the upstream list.
  5. Logs newly added upstream sections to UPSTREAM_CHANGES.md.
  6. Runs scripts/localize_images.py so every remote image is downloaded into assets/external/.

Your folders (agent-ecosystem/, my-collections/, templates/) are never overwritten.

Usage (from the repo root):
  python3 scripts/sync_upstream.py
  python3 scripts/sync_upstream.py --no-download      # skip image downloading
  python3 scripts/sync_upstream.py --upstream-dir ../e2b-awesome-ai-agents
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
UPSTREAM_URL = "https://github.com/e2b-dev/awesome-ai-agents"
SNAP = REPO / ".upstream"
HEADER = REPO / "templates" / "README.header.md"
CHANGES = REPO / "UPSTREAM_CHANGES.md"
IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
# Upstream files copied verbatim to the repo root.
ROOT_FILES = ["LICENSE.md", "CODEOWNERS"]


def git(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def headings(md: str) -> list[str]:
    return [m.group(1).strip() for m in re.finditer(r"^#{2,3}\s+(.+)$", md, re.M)]


def sync(src: Path, download: bool) -> None:
    upstream = (src / "README.md").read_text(encoding="utf-8")
    try:
        commit = git("rev-parse", "HEAD", cwd=src)
    except Exception:  # noqa: BLE001
        commit = "unknown"

    # 1. snapshot + change log
    old = (SNAP / "README.md").read_text(encoding="utf-8") if (SNAP / "README.md").exists() else ""
    old_commit = (SNAP / "COMMIT").read_text().strip() if (SNAP / "COMMIT").exists() else ""
    SNAP.mkdir(exist_ok=True)
    (SNAP / "README.md").write_text(upstream, encoding="utf-8")
    (SNAP / "COMMIT").write_text(commit + "\n")
    if old and commit != old_commit:
        added = [h for h in headings(upstream) if h not in set(headings(old))]
        removed = [h for h in headings(old) if h not in set(headings(upstream))]
        if added or removed:
            entry = [f"\n## {dt.date.today().isoformat()} — upstream {commit[:7]}\n"]
            entry += [f"- ➕ {h}" for h in added] + [f"- ➖ {h}" for h in removed]
            if not CHANGES.exists():
                CHANGES.write_text("# Upstream changes\n\nEntries added or removed in e2b-dev/awesome-ai-agents, logged by `scripts/sync_upstream.py`.\n")
            with CHANGES.open("a", encoding="utf-8") as f:
                f.write("\n".join(entry) + "\n")
            print(f"Logged {len(added)} added / {len(removed)} removed section(s) to UPSTREAM_CHANGES.md")

    # 2. images: upstream assets/ + stray root images -> assets/
    assets = REPO / "assets"
    assets.mkdir(exist_ok=True)
    for p in list((src / "assets").glob("*")) + [p for p in src.glob("*") if p.suffix.lower() in IMG_EXT]:
        if p.is_file() and p.suffix.lower() in IMG_EXT:
            shutil.copy2(p, assets / p.name)
    for name in ROOT_FILES:
        if (src / name).exists():
            shutil.copy2(src / name, REPO / name)

    # 3. compose README: your header + upstream list (with local asset paths normalised)
    body = re.sub(r'(src=["\'])/assets/', r"\1assets/", upstream)
    body = re.sub(r"\]\(/assets/", "](assets/", body)
    header = HEADER.read_text(encoding="utf-8").rstrip() + "\n\n" if HEADER.exists() else ""
    (REPO / "README.md").write_text(header + body, encoding="utf-8")
    print(f"README.md rebuilt from upstream {commit[:7]}")

    # 4. download remote images
    if download:
        subprocess.run([sys.executable, str(REPO / "scripts" / "localize_images.py")], check=True, cwd=REPO)
    else:
        # still reuse images downloaded earlier, without fetching anything new
        print("Skipping downloads (--no-download).")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--upstream-dir", type=Path, help="use an existing local clone instead of cloning")
    ap.add_argument("--no-download", action="store_true", help="don't download remote images")
    args = ap.parse_args()

    if args.upstream_dir:
        sync(args.upstream_dir.resolve(), not args.no_download)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "upstream"
            git("clone", "--depth", "1", "--quiet", UPSTREAM_URL, str(dest))
            sync(dest, not args.no_download)
    return 0


if __name__ == "__main__":
    sys.exit(main())
