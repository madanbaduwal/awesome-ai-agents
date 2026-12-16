#!/usr/bin/env python3
"""Download every remote image referenced in Markdown files into assets/external/
and rewrite the references to relative local paths.

Handles:
  ![alt](https://...)            ![alt](<https://... (with parens)>)
  ![alt](https://... "title")    <img src="https://..." ...>

Safe to run repeatedly: a URL -> file map is kept in assets/external/image-map.json,
so already-downloaded images are reused and only new ones are fetched.
Images that fail to download keep their remote URL and are listed in
assets/external/failed.txt so you can retry later.

Usage (from the repo root):
  python3 scripts/localize_images.py                 # default files (see DEFAULT_GLOBS)
  python3 scripts/localize_images.py path/to/file.md # specific files
  python3 scripts/localize_images.py --dry-run       # list what would change
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse, unquote

REPO = Path(__file__).resolve().parent.parent
EXTERNAL = REPO / "assets" / "external"
MAP_FILE = EXTERNAL / "image-map.json"
FAILED_FILE = EXTERNAL / "failed.txt"

# Markdown files whose images get localized by default.
DEFAULT_GLOBS = ["README.md", "agent-ecosystem/**/*.md", "my-collections/**/*.md"]

MD_IMG = re.compile(r'(!\[[^\]]*\]\()\s*(<[^>]+>|[^)\s]+)(\s+"[^"]*")?(\))')
HTML_IMG = re.compile(r'(<img\b[^>]*?\bsrc=)(["\'])([^"\']+)\2', re.IGNORECASE)

CT_EXT = {
    "image/png": ".png", "image/jpeg": ".jpg", "image/jpg": ".jpg", "image/gif": ".gif",
    "image/webp": ".webp", "image/svg+xml": ".svg", "image/avif": ".avif",
    "image/x-icon": ".ico", "image/vnd.microsoft.icon": ".ico", "image/bmp": ".bmp",
}
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0 Safari/537.36")


def is_remote(url: str) -> bool:
    return url.startswith(("http://", "https://", "//"))


def safe_name(url: str, ext: str) -> str:
    host = urlparse(url).netloc.lower().removeprefix("www.")
    host = re.sub(r"[^a-z0-9.-]", "-", host) or "img"
    digest = hashlib.sha1(url.encode()).hexdigest()[:10]
    return f"{host}-{digest}{ext}"


def guess_ext(url: str, content_type: str, data: bytes) -> str:
    ct = (content_type or "").split(";")[0].strip().lower()
    if ct in CT_EXT:
        return CT_EXT[ct]
    head = data[:16]
    if head.startswith(b"\x89PNG"): return ".png"
    if head[:3] == b"\xff\xd8\xff": return ".jpg"
    if head[:4] == b"GIF8": return ".gif"
    if head[:4] == b"RIFF" and data[8:12] == b"WEBP": return ".webp"
    if b"<svg" in data[:500].lower(): return ".svg"
    suffix = Path(unquote(urlparse(url).path)).suffix.lower()
    return suffix if suffix in set(CT_EXT.values()) | {".jpeg"} else ".img"


def download(url: str, timeout: int = 30, retries: int = 2) -> tuple[bytes, str]:
    full = "https:" + url if url.startswith("//") else url
    last = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(full, headers={"User-Agent": UA, "Accept": "image/*,*/*;q=0.8"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                ct = r.headers.get("Content-Type", "")
            if not data:
                raise ValueError("empty response")
            if ct.startswith("text/html") and b"<svg" not in data[:500].lower():
                raise ValueError("got an HTML page, not an image")
            return data, ct
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + attempt)
    raise RuntimeError(str(last))


def load_map() -> dict:
    if MAP_FILE.exists():
        return json.loads(MAP_FILE.read_text())
    return {}


def localize(url: str, mapping: dict, failed: dict, dry: bool) -> str | None:
    """Return repo-relative path (assets/external/...) for url, downloading if needed."""
    if url in mapping and (REPO / mapping[url]).exists():
        return mapping[url]
    if dry:
        return None
    try:
        data, ct = download(url)
    except Exception as e:  # noqa: BLE001
        failed[url] = str(e)
        return None
    name = safe_name(url, guess_ext(url, ct, data))
    EXTERNAL.mkdir(parents=True, exist_ok=True)
    (EXTERNAL / name).write_bytes(data)
    rel = f"assets/external/{name}"
    mapping[url] = rel
    return rel


def rel_from(md: Path, repo_rel: str) -> str:
    return Path(os.path.relpath(REPO / repo_rel, md.parent)).as_posix()


def process(md: Path, mapping: dict, failed: dict, dry: bool) -> int:
    text = md.read_text(encoding="utf-8")
    changes = 0

    def md_sub(m: re.Match) -> str:
        nonlocal changes
        raw = m.group(2)
        url = raw[1:-1] if raw.startswith("<") else raw
        if not is_remote(url):
            return m.group(0)
        local = localize(url, mapping, failed, dry)
        if dry:
            print(f"  would localize: {url}")
        if not local:
            return m.group(0)
        changes += 1
        return f"{m.group(1)}{rel_from(md, local)}{m.group(3) or ''}{m.group(4)}"

    def html_sub(m: re.Match) -> str:
        nonlocal changes
        url = m.group(3)
        if not is_remote(url):
            return m.group(0)
        local = localize(url, mapping, failed, dry)
        if dry:
            print(f"  would localize: {url}")
        if not local:
            return m.group(0)
        changes += 1
        return f"{m.group(1)}{m.group(2)}{rel_from(md, local)}{m.group(2)}"

    new = HTML_IMG.sub(html_sub, MD_IMG.sub(md_sub, text))
    if new != text and not dry:
        md.write_text(new, encoding="utf-8")
    return changes


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="Markdown files (default: %s)" % ", ".join(DEFAULT_GLOBS))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    files = [Path(f).resolve() for f in args.files] or sorted(
        {p for g in DEFAULT_GLOBS for p in REPO.glob(g) if p.is_file()})
    mapping, failed = load_map(), {}
    total = 0
    for md in files:
        n = process(md, mapping, failed, args.dry_run)
        total += n
        print(f"{md.relative_to(REPO)}: {n} image(s) localized")

    if not args.dry_run:
        EXTERNAL.mkdir(parents=True, exist_ok=True)
        MAP_FILE.write_text(json.dumps(dict(sorted(mapping.items())), indent=2) + "\n")
        if failed:
            FAILED_FILE.write_text("".join(f"{u}\t{e}\n" for u, e in sorted(failed.items())))
        elif FAILED_FILE.exists():
            FAILED_FILE.unlink()
    print(f"\nDone: {total} reference(s) now local, {len(failed)} failed"
          + (f" (see {FAILED_FILE.relative_to(REPO)})" if failed else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
