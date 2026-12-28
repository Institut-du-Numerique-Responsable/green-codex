#!/usr/bin/env python3
"""Write the HTML pages of docs/guide/ next to their Markdown sources.

GitHub Pages serves docs/ without a Markdown engine, so pages.yml runs this script before upload.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs/guide"
REPO = "https://github.com/Institut-du-Numerique-Responsable/green-codex"
SITE = "https://institut-du-numerique-responsable.github.io/green-codex/"
SECTIONS = {"fr": {"users": "Utiliser", "contributors": "Contribuer"},
            "en": {"users": "Use", "contributors": "Contribute"}}
LANGS = {"fr": "Français", "en": "English"}
HOME = {"fr": "../../", "en": "../../en/"}
TEXT = {
    "fr": {"skip": "Aller au contenu", "tool": "Un outil libre de l’Institut du Numérique Responsable",
           "inr": "Découvrir l’INR", "logo": "Institut du Numérique Responsable, site officiel",
           "main": "Navigation principale", "site": "Présentation", "guide": "Guide", "table": "Tableau",
           "pages": "Pages du guide", "edit": "Modifier cette page", "foot": "Liens de pied de page",
           "inr_site": "Le site de l’INR", "code": "Code source"},
    "en": {"skip": "Skip to content", "tool": "A free tool from the Institut du Numérique Responsable",
           "inr": "Discover the INR", "logo": "Institut du Numérique Responsable, official website",
           "main": "Main navigation", "site": "Overview", "guide": "Guide", "table": "Table",
           "pages": "Guide pages", "edit": "Edit this page", "foot": "Footer links",
           "inr_site": "The INR website", "code": "Source code"},
}


def load():
    pages = []
    for path in sorted(GUIDE.glob("*/*.md")):
        _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
        page = {key: value.strip().strip('"') for key, value in (line.split(":", 1) for line in head.splitlines())}
        name = "" if path.stem == "index" else path.stem + ".html"
        page.update(path=path, lang=path.parent.name, body=body.lstrip(),
                    url=f"{SITE}guide/{path.parent.name}/{name}")
        pages.append(page)
    return sorted(pages, key=lambda page: (page["lang"] != "fr", int(page["order"])))


def slug(heading):
    # Same anchors as GitHub, so one link works on the site and in the wiki.
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def inline(text):
    parts = re.split(r"(`[^`]+`)", text)
    for i, part in enumerate(parts):
        if i % 2:
            parts[i] = f"<code>{html.escape(part[1:-1])}</code>"
        else:
            parts[i] = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(part, quote=False))
    # Links come last because their text can hold code.
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, "".join(parts))


def link(match):
    target = match[2]
    if not target.startswith("http"):
        target = re.sub(r"\.md(?=#|$)", ".html", target)
    return f'<a href="{html.escape(target)}">{match[1]}</a>'


def render(body, table_label):
    # shortcut: handles only the Markdown this guide uses, extend it when a page needs more.
    out, title = [], ""
    for block in re.findall(r"^```.*?^```$|^\S.*?(?=\n\n|\n*\Z)", body, re.M | re.S):
        lines = block.splitlines()
        if block.startswith("```"):
            out.append("<pre><code>" + html.escape("\n".join(lines[1:-1]), quote=False) + "</code></pre>")
        elif found := re.fullmatch(r"(#{2,3}) (.+)", block):
            title, level = found[2], len(found[1])
            out.append(f'<h{level} id="{slug(title)}">{inline(title)}</h{level}>')
        elif block.startswith("| "):
            rows = [[inline(cell.strip()) for cell in line.strip("|").split("|")] for line in lines]
            head = "".join(f'<th scope="col">{cell}</th>' for cell in rows[0])
            cells = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>\n" for row in rows[2:])
            label = html.escape(f"{table_label}: {title}")
            out.append(f'<div class="table-scroll" role="region" aria-label="{label}" tabindex="0">'
                       f'<table class="catalogue">\n<thead><tr>{head}</tr></thead>\n<tbody>\n{cells}</tbody></table></div>')
        elif re.match(r"(- |\d+\. )", block):
            tag = "ul" if block.startswith("- ") else "ol"
            items = "".join(f"<li>{inline(re.sub(r'^(- |[0-9]+[.] )', '', line))}</li>\n" for line in lines)
            out.append(f"<{tag}>\n{items}</{tag}>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)


def structured_data(page, home):
    publisher = {"@type": "Organization", "name": "Institut du Numérique Responsable", "url": "https://institutnr.org/"}
    trail = [("Green Codex", SITE), ("Guide", home["url"])] + ([] if page is home else [(page["nav"], page["url"])])
    graph = [
        {"@type": "TechArticle", "headline": page["title"], "description": page["description"], "url": page["url"],
         "inLanguage": page["lang"], "publisher": publisher},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": url} for i, (name, url) in enumerate(trail, 1)]},
    ]
    text = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return text.replace("<", "\\u003c")


def page_html(page, pages):
    lang, text = page["lang"], TEXT[page["lang"]]
    same = {other["lang"]: other for other in pages if other["ref"] == page["ref"]}
    other = same["en" if lang == "fr" else "fr"]
    title, description = html.escape(page["title"]), html.escape(page["description"])
    alternates = "\n".join(f'  <link rel="alternate" hreflang="{code}" href="{same[key]["url"]}">'
                           for code, key in (("fr", "fr"), ("en", "en"), ("x-default", "fr")))
    menu, current = "", ' aria-current="page"'
    for section, label in SECTIONS[lang].items():
        items = "".join(
            f'<li><a href="{item["path"].stem}.html"{current if item is page else ""}>'
            f'{html.escape(item["nav"])}</a></li>'
            for item in pages if item["lang"] == lang and item["section"] == section)
        menu += f"<p>{label}</p><ul>{items}</ul>"
    source = page["path"].relative_to(ROOT).as_posix()
    home = next(item for item in pages if item["lang"] == lang and item["ref"] == "home")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | Green Codex</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index,follow">
  <link rel="canonical" href="{page["url"]}">
{alternates}
  <link rel="icon" type="image/svg+xml" href="../../favicon.svg">
  <meta name="theme-color" content="#0d3280">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="{page["url"]}">
  <meta property="og:image" content="{SITE}images/og-image.svg">
  <link rel="stylesheet" href="../../styles.css">
  <script type="application/ld+json">{structured_data(page, home)}</script>
</head>
<body>
<a class="skip-link" href="#content">{text["skip"]}</a>
<div class="institution-bar"><div class="wrap"><span>{text["tool"]}</span><span class="bar-links"><a href="../{other["lang"]}/{other["path"].stem}.html" hreflang="{other["lang"]}" lang="{other["lang"]}">{LANGS[other["lang"]]}</a><a href="https://institutnr.org/">{text["inr"]}</a></span></div></div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="https://institutnr.org/" aria-label="{text["logo"]}"><img src="../../images/inr-logo.webp" width="360" height="114" alt="Institut du Numérique Responsable"></a>
    <nav aria-label="{text["main"]}"><a href="{HOME[lang]}">{text["site"]}</a><a href="index.html">{text["guide"]}</a><a class="nav-repo" href="{REPO}">GitHub</a></nav>
  </div>
</header>
<div class="wrap guide">
<nav class="guide-nav" aria-label="{text["pages"]}">{menu}</nav>
<main id="content" tabindex="-1">
<h1>{title}</h1>
{render(page["body"], text["table"])}
<p class="small"><a href="{REPO}/edit/main/{source}">{text["edit"]}</a></p>
</main>
</div>
<footer class="site-footer"><div class="wrap"><p><strong>Green Codex</strong><br>Institut du Numérique Responsable</p><nav aria-label="{text["foot"]}"><a href="https://institutnr.org/">{text["inr_site"]}</a><a href="{REPO}">{text["code"]}</a></nav></div></footer>
</body>
</html>
"""


def main():
    pages = load()
    for page in pages:
        page["path"].with_suffix(".html").write_text(page_html(page, pages), encoding="utf-8")
    print(f"{len(pages)} guide pages written")


if __name__ == "__main__":
    main()
