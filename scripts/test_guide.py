#!/usr/bin/env python3
"""Check docs/guide/: translations, links, counts, metadata, sitemap and wiki copy."""
import importlib
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "green-codex/scripts")]
from build_guide import SECTIONS, SITE, inline, load, page_html, render
from nr_summary import known_rules


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.hrefs = [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.append(attributes["id"])
        self.hrefs += [attributes[key] for key in ("href", "src") if key in attributes]


def check_translations(pages):
    by_ref = {}
    for page in pages:
        by_ref.setdefault(page["ref"], {})[page["lang"]] = page
    for ref, versions in by_ref.items():
        assert set(versions) == set(SECTIONS), f"{ref}: missing translation, found {sorted(versions)}"
        french, english = versions["fr"], versions["en"]
        for key in ("order", "section"):
            assert french[key] == english[key], f"{ref}: `{key}` differs between languages"
        shape = [[line[:2] if line[:1] in "#|-" else line[:1].isdigit() for line in page["body"].splitlines()
                  if re.match(r"#|\||- |\d+\. |```", line)] for page in (french, english)]
        assert shape[0] == shape[1], f"{ref}: headings, tables or lists differ between languages"
    for key in ("title", "description"):
        values = [page[key] for page in pages]
        assert len(set(values)) == len(values), f"Two pages share the same {key}"


def check_links(pages):
    built = {page["path"].with_suffix(".html"): Page(page_html(page, pages)) for page in pages}
    homes = {path: Page(path.read_text(encoding="utf-8")) for path in
             (ROOT / "docs/index.html", ROOT / "docs/en/index.html")}
    for path, page in {**built, **homes}.items():
        assert len(page.ids) == len(set(page.ids)), f"{path.name}: duplicate anchor"
        for href in page.hrefs:
            if href.startswith("https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/"):
                assert (ROOT / href.split("/blob/main/")[1].split("#")[0]).is_file(), f"{path.name}: missing file {href}"
            if href.startswith("http"):
                continue
            target, _, anchor = href.partition("#")
            file = (path.parent / target).resolve() if target else path
            file = file / "index.html" if file.is_dir() else file
            assert file in built or file.is_file(), f"{path.name}: broken link {href}"
            if anchor:
                ids = built[file].ids if file in built else Page(file.read_text(encoding="utf-8")).ids
                assert unquote(anchor) in ids, f"{path.name}: missing anchor {href}"


def check_counts(pages):
    rules = Counter(re.match(r"LANG-[A-Z]+|NR-TOK|USAGE-CODEX|AI-CHARTER|NR-CHARTER|[A-Z]+", rule)[0]
                    for rule in known_rules())
    named = ("NR-TOK", "USAGE-CODEX", "AI-CHARTER", "NR-CHARTER", "AIR", "STAKE", "RIA")
    technical = sum(rules.values()) - sum(rules[name] for name in named)
    cases = len(json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8")))
    # JavaScript and TypeScript share one family.
    languages = sum(name.startswith("LANG-") for name in rules) + 1
    for page in pages:
        body, where = page["body"], page["path"].relative_to(ROOT)
        if page["ref"] == "how":
            totals = [int(n) for n in re.findall(r"\| (\d+) \|$", body, re.M)]
            expected = [technical] + [rules[name] for name in named] + [sum(rules.values())]
            assert totals == expected, f"{where}: rule counts {totals}, catalogue has {expected}"
        if page["ref"] == "languages":
            stated = {name: int(n) for name, n in re.findall(r"`(LANG-[A-Z]+)-\*` \| (\d+) \|", body)}
            actual = {name: n for name, n in rules.items() if name.startswith("LANG-")}
            assert stated == actual, f"{where}: language counts differ: {set(stated.items()) ^ set(actual.items())}"
            assert f" {languages} " in body, f"{where}: {languages} languages expected"
        if page["ref"] == "tokens":
            assert f" {rules['NR-TOK']} " in body and f" {rules['USAGE-CODEX']} " in body, f"{where}: stale count"
        if page["ref"] == "architecture":
            assert f" {cases} sc" in body, f"{where}: {cases} scenarios expected"
        for rule in re.findall(r"`([A-Z][A-Z0-9-]+-\d{2,3})`", body):
            assert rule in known_rules() or rule == "LANG-JAVA-008", f"{where}: unknown rule {rule}"


def main():
    pages = load()
    check_translations(pages)
    check_links(pages)
    check_counts(pages)
    sitemap = (ROOT / "docs/sitemap.xml").read_text(encoding="utf-8")
    listed = set(re.findall(rf"<loc>({re.escape(SITE)}guide/[^<]*)</loc>", sitemap))
    urls = {page["url"] for page in pages}
    assert listed == urls, f"docs/sitemap.xml differs from the guide: {sorted(listed ^ urls)}"
    assert inline("**a** `<b>` [c](d.md#e)") == \
        '<strong>a</strong> <code>&lt;b&gt;</code> <a href="d.html#e">c</a>'
    assert render("```text\n## x\n\ny\n```\n\n## Z\n", "") == \
        '<pre><code>## x\n\ny</code></pre>\n<h2 id="z">Z</h2>'
    wiki = importlib.import_module("publish-wiki").build()
    assert len(wiki) == len(pages) + 2 and not re.search(r"\]\([\w-]+\.md", "".join(wiki.values()))
    print(f"Guide checks passed ({len(pages)} pages)")


if __name__ == "__main__":
    main()
