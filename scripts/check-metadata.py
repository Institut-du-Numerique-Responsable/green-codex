"""Validate repository metadata and static-site navigation before publishing."""

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from ruamel.yaml import YAML


ROOT = Path(__file__).resolve().parents[1]
SITE = "https://institut-du-numerique-responsable.github.io/green-codex/"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])


TRANSLATIONS = {"fr": "Français", "de": "Deutsch", "es": "Español"}


def check_readme_translation():
    # Each translated README must keep the sections, local links and commands of the English
    # one. These checks catch an addition forgotten in one language. They do not check wording.
    english = (ROOT / "README.md").read_text(encoding="utf-8")

    def outline(text):
        headings = re.findall(r"^#{1,3} ", text, re.M)
        local = {
            # The example image is localised, so its file name differs by design.
            re.sub(r"readme-examples\.[a-z]+\.svg", "readme-examples.svg", target)
            for target in re.findall(r"\]\(([^)#]+)[^)]*\)", text)
            if not target.startswith("http") and not target.startswith("README")
        }
        code = re.findall(r"```[a-z]*\n(.*?)```", text, re.S)
        return headings, local, code

    en_headings, en_links, en_code = outline(english)
    for code, name in TRANSLATIONS.items():
        file = f"README.{code}.md"
        translated = (ROOT / file).read_text(encoding="utf-8")
        assert f"[{name}]({file})" in english, f"README.md lacks the link to {file}"
        assert "[English](README.md)" in translated, f"{file} lacks the English link"
        for other_code, other_name in TRANSLATIONS.items():
            if other_code != code:
                link = f"[{other_name}](README.{other_code}.md)"
                assert link in translated, f"{file} lacks the link to README.{other_code}.md"
        assert (ROOT / f"docs/images/readme-examples.{code}.svg").is_file(), f"Missing image: {code}"
        assert f"docs/images/readme-examples.{code}.svg" in translated, f"{file} lacks its image"
        headings, links, blocks = outline(translated)
        assert en_headings == headings, f"README.md and {file} have different sections"
        assert en_links == links, f"Local links differ in {file}: {sorted(en_links ^ links)}"
        # The first request is written in the reader's language; every command stays identical.
        commands = lambda items: [item for item in items if not item.startswith("$green-codex")]
        assert commands(en_code) == commands(blocks), f"README.md and {file} have different commands"
        assert len(en_code) == len(blocks), f"README.md and {file} have different code blocks"


def main():
    check_readme_translation()
    yaml = YAML(typ="safe")
    for path in sorted((ROOT / ".github/workflows").glob("*.yml")):
        workflow = yaml.load(path.read_text())
        assert isinstance(workflow.get("jobs"), dict), f"Missing jobs: {path}"
    yaml.load((ROOT / ".github/dependabot.yml").read_text())

    manifest = json.loads((ROOT / "docs/manifest.json").read_text())
    assert manifest["scope"] == "/green-codex/"
    assert "share_target" not in manifest, "Static site has no sharing endpoint"
    assert "protocol_handlers" not in manifest, "Static site has no protocol handler"
    urls = [manifest["start_url"]]
    urls += [shortcut["url"] for shortcut in manifest.get("shortcuts", [])]
    urls += [icon["src"] for icon in manifest.get("icons", [])]
    for value in urls:
        url = urlsplit(urljoin(SITE + "manifest.json", value))
        assert url.netloc == urlsplit(SITE).netloc
        assert url.path.startswith("/green-codex/"), f"Outside site: {value}"
        relative = unquote(url.path.removeprefix("/green-codex/")) or "index.html"
        target = (ROOT / "docs" / relative).resolve()
        assert target.is_relative_to((ROOT / "docs").resolve())
        assert target.is_file(), f"Missing destination: {value}"
        if url.fragment:
            page = Page()
            page.feed(target.read_text())
            assert unquote(url.fragment) in page.ids, f"Missing anchor: {value}"
    print("Workflow YAML and static-site navigation verified")


if __name__ == "__main__":
    main()
