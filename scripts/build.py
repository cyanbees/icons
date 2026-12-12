#!/usr/bin/env python3
"""Scan Logo/ in cyanbees/icons and generate rexicon.json + Logo.json.

Layout: Logo/<图标名>.png  ->  {"name": "<图标名>", "url": "https://raw.../Logo/<图标名>.png"}
Also accepts nested folders. Edit config.json, then run: python3 scripts/build.py
"""
import hashlib
import json
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
EXTS = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
PNG_SIG = b"\x89PNG\r\n\x1a\n"
# Known placeholder files found in this repo (2026-12-12 scan):
#  - 199-byte "429: Too Many Requests" text saved as .png
#  - "NOW PRINTING" placeholder image
INVALID_SHA256 = {
    "6850b0e5d07b",  # prefix match, see is_valid()
    "a7de63db8ffe",
}


def is_valid(path):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest()[:12] in INVALID_SHA256:
        return False
    if path.suffix.lower() == ".png" and not data.startswith(PNG_SIG):
        return False
    return len(data) > 500


def base_url(cfg):
    if cfg.get("custom_base_url"):
        return cfg["custom_base_url"].rstrip("/")
    owner, repo, branch = cfg["github_owner"], cfg["github_repo"], cfg.get("branch", "main")
    if cfg.get("cdn") == "jsdelivr":
        return f"https://cdn.jsdelivr.net/gh/{owner}/{repo}@{branch}"
    if cfg.get("cdn") == "github-pages":
        return f"https://{owner}.github.io/{repo}"
    return f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}"


def main():
    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    icon_dir = ROOT / cfg.get("icon_dir", "icon")
    prefix = cfg.get("style_prefix", {})
    base = base_url(cfg)

    icons = []
    for path in sorted(icon_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in EXTS:
            continue
        if not is_valid(path):
            print(f"skip invalid: {path.relative_to(ROOT)}")
            continue
        rel = path.relative_to(ROOT)                 # icon/珠光版/AVDB/A字·鸢尾紫.png
        parts = list(path.relative_to(icon_dir).parts)  # [珠光版, AVDB, A字·鸢尾紫.png]
        stem = path.stem
        if len(parts) >= 3:
            style, category = parts[0], parts[1]
            name = f"{prefix.get(style, style)}·{category}·{stem}"
        elif len(parts) == 2:
            name = f"{parts[0]}·{stem}"
        else:
            name = stem
        url = base + "/" + "/".join(quote(p) for p in rel.parts)
        icons.append({"name": name, "url": url})

    icons.sort(key=lambda x: x["name"])
    data = {
        "name": cfg["name"],
        "description": f"{cfg['description']} · 共{len(icons)}个图标 by {cfg.get('author','')} | 更新日期：{date.today().isoformat()}",
        "icons": icons,
    }
    out = ROOT / cfg.get("output", "rexicon.json")
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Keep the legacy Logo.json in sync (same icons, original library name).
    legacy = dict(data, name="PDBLogo")
    (ROOT / "Logo.json").write_text(
        json.dumps(legacy, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{out.name} + Logo.json: {len(icons)} icons")


if __name__ == "__main__":
    main()
