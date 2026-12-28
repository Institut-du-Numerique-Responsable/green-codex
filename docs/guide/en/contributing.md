---
ref: contributing
order: 10
section: contributors
nav: "Contributing"
title: "Contribute to Green Codex: issues, tests and pull requests"
description: "Fix a Green Codex rule, page or translation: prepare your machine, run the tests and open a pull request."
---

You can help Green Codex by reporting an unjustified finding, proposing a rule or fixing this guide. This page gives the tests to run and the steps of the pull request.

## Choose a contribution

| You have | Do this |
| --- | --- |
| An unjustified finding or a bug | [Open an issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) with a minimal example |
| An idea for a rule | Open an issue, then read [Write a rule](write-a-rule.md) |
| An error in this guide | Fix the page in `docs/guide/` |
| A security flaw | Follow the [security policy](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md) |

## Prepare your machine

You need Git and Python 3.10 or later. The package tests use only the standard library.

```bash
git clone https://github.com/YOUR-ACCOUNT/green-codex.git
cd green-codex
git checkout -b my-contribution
```

## Run the tests

```bash
python3 green-codex/scripts/test_skill.py
python3 green-codex/scripts/test_sobriety.py
python3 green-codex/scripts/test_nr_summary.py
python3 green-codex/scripts/test_nr_hook.py
python3 green-codex/scripts/test_reference_catalog.py
python3 green-codex/scripts/test_green_claude_mapping.py
python3 green-codex/scripts/test_evals.py
python3 green-codex/scripts/test_eval_review.py
python3 green-codex/scripts/check_sobriety.py --path .
python3 scripts/test_guide.py
bash scripts/test-release-version.sh
```

CI runs these checks again, checks spelling and tests the Markdown links.

## Open the pull request

1. Handle one topic.
2. Explain the problem, the result, your checks and their limits.
3. Add a line under `Unreleased` in `CHANGELOG.md`.
4. Wait for CI and the review of a code owner.

Texts follow the project's [expression rules](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/expression.md), commit messages included.

## Edit or translate

| Text | Files to keep aligned |
| --- | --- |
| README | `README.md` (source), `README.fr.md`, `README.de.md`, `README.es.md` |
| Home page | `docs/index.html`, `docs/en/index.html` |
| This guide | `docs/guide/fr/`, `docs/guide/en/` |

Both versions of a guide page carry the same `ref` in their header. To read the result in a browser, run `python3 scripts/build_guide.py`, then open `docs/guide/en/index.html`.

After adding a page, complete `docs/sitemap.xml`: `test_guide.py` prints the missing address.

A maintainer copies the guide to the GitHub wiki with `python3 scripts/publish-wiki.py --push`. This copy overwrites changes made online in the wiki.

The [contribution guide](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/CONTRIBUTING.md) completes this page.
