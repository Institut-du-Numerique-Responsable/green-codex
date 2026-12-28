---
ref: contributing
order: 10
section: contributors
nav: "Contributing"
title: "Contribute to Green Codex: where to start"
description: "Report a false positive, fix a page or propose a Green Codex rule: how to set up your machine, run the tests and open the pull request."
---

There are several ways to contribute to Green Codex, and sometimes the most useful one is to tell us about a finding that got it wrong. An issue is enough for that. To change a rule, a page or a translation, you will need Git, Python and a few minutes to run the tests.

## Report or propose

For an unjustified finding or a bug, [open an issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) with the smallest example that reproduces it. Open one for a rule idea too, before you write anything, as someone may know of a similar rule. [Write a rule](write-a-rule.md) takes over from there.

You can fix an error in this guide directly in `docs/guide/`. Do not describe a security flaw in an issue, though; the [security policy](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md) explains how to tell us.

## Prepare your machine

You need Git and Python 3.10 or later. There are no dependencies to install, since the package tests use only the standard library. Create your fork on GitHub, then:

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

CI runs these checks again on your pull request. It also checks spelling and the Markdown links.

## Open the pull request

1. Stick to one topic, so that the review stays quick.
2. Explain the problem, the result, what you checked and what you could not check.
3. Add a line under `Unreleased` in `CHANGELOG.md`.
4. Wait for CI and the review of a code owner.

The project has its own [expression rules](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/expression.md), which apply to all its texts, commit messages included.

## Edit or translate

Several texts exist in more than one language and have to stay consistent. If you change one, think of the others:

| Text | Files to keep aligned |
| --- | --- |
| README | `README.md` (source), `README.fr.md`, `README.de.md`, `README.es.md` |
| Home page | `docs/index.html`, `docs/en/index.html` |
| This guide | `docs/guide/fr/`, `docs/guide/en/` |

In the guide, the two versions of a page share the same `ref` in their header. To see the result in a browser, run `python3 scripts/build_guide.py`, then open `docs/guide/en/index.html`. If you add a page, complete `docs/sitemap.xml` as well: `test_guide.py` prints the address that is missing.

The GitHub wiki is a copy of the guide. A maintainer updates it with `python3 scripts/publish-wiki.py --push`, which wipes any change made online, so always fix the page in the repository.

The [contribution guide](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/CONTRIBUTING.md) has the details that are not covered here.
