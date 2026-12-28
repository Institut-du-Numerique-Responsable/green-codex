#!/usr/bin/env python3
"""Copy docs/guide/ to the GitHub wiki. docs/guide/ stays the source.

Usage: publish-wiki.py [--push]   (without --push: print the pages it would write)
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from build_guide import LANGS, REPO, ROOT, SECTIONS, SITE, load


def wiki_name(page):
    # The wiki has one flat namespace: its page names come from `nav`.
    if page["ref"] == "home":
        return "Home" if page["lang"] == "fr" else "English"
    return page["nav"].replace(" ", "-")


def build():
    pages = load()
    for page in pages:
        page["wiki"] = wiki_name(page)
    names = {(p["lang"], p["path"].name): p["wiki"] for p in pages}
    # `nav` becomes a file name: refuse path separators and the reserved `_` prefix.
    if bad := [name for name in names.values() if not re.fullmatch(r"[^\W_][\w'’-]*", name)]:
        raise ValueError(f"Invalid wiki names: {bad}")
    if len({name.lower() for name in names.values()}) != len(pages):
        raise ValueError("Two guide pages share the same wiki name")
    files = {}
    for page in pages:
        body = re.sub(r"\]\(([\w-]+\.md)(#[^)]*)?\)",
                      lambda m: f"]({names[page['lang'], m[1]]}{m[2] or ''})", page["body"])
        others = [p for p in pages if p["ref"] == page["ref"] and p is not page]
        switch = " · ".join(f"[{LANGS[p['lang']]}]({p['wiki']})" for p in others)
        files[page["wiki"] + ".md"] = f"*{switch}*\n\n{body}"
    menu = []
    for lang, sections in SECTIONS.items():
        menu.append(f"### {LANGS[lang]}")
        for key, label in sections.items():
            links = [f"- [{p['nav']}]({p['wiki']})" for p in pages if p["lang"] == lang and p["section"] == key]
            menu.append(f"**{label}**\n\n" + "\n".join(links))
    files["_Sidebar.md"] = "\n\n".join(menu) + "\n"
    files["_Footer.md"] = (f"[Institut du Numérique Responsable](https://institutnr.org/) · [GitHub]({REPO}) · "
                           f"[Site]({SITE}) · [Source]({REPO}/tree/main/docs/guide) · CC BY 4.0\n")
    return files


def main():
    files = build()
    if "--push" not in sys.argv:
        print("\n".join(files))
        return
    with tempfile.TemporaryDirectory() as tmp:
        def git(*args):
            return subprocess.run(["git", "-C", tmp, *args], check=True, capture_output=True, text=True).stdout
        subprocess.run(["git", "clone", "-q", REPO + ".wiki.git", tmp], check=True)
        for old in Path(tmp).glob("*.md"):
            old.unlink()
        for name, text in files.items():
            (Path(tmp) / name).write_text(text, encoding="utf-8")
        git("add", "-A")
        if not git("status", "--porcelain"):
            print("OK - wiki already up to date")
            return
        for key in ("user.name", "user.email"):
            git("config", key, subprocess.run(["git", "-C", str(ROOT), "config", key], check=True,
                                              capture_output=True, text=True).stdout.strip())
        git("commit", "-q", "-m", "Update from docs/guide")
        git("push", "-q")
        print(f"OK - {len(files)} files pushed to the wiki")


if __name__ == "__main__":
    main()
