---
ref: architecture
order: 12
section: contributors
nav: "Architecture and evaluations"
title: "Green Codex architecture and evaluations"
description: "Repository layout, Python scripts, hook, site and behavioural evaluations of Green Codex, for contributors."
---

Green Codex is a Markdown skill with Python scripts that need no dependency. Evaluation scenarios let you compare Codex answers before and after a change.

## The repository

| Folder or file | Content |
| --- | --- |
| `green-codex/` | The skill the user copies |
| `green-codex/SKILL.md` | The method Codex reads first |
| `green-codex/references/` | The rules and guides, read by section |
| `green-codex/scripts/` | The static check, the summary, the hook and their tests |
| `evals/` | The evaluation scenarios and the archived responses |
| `docs/` | The site, including this guide |
| `scripts/` | The repository tools: site, version, images |

## The skill scripts

| Script | Role |
| --- | --- |
| `check_sobriety.py` | Looks for three patterns: SQL, automatic playback, polling |
| `nr_summary.py` | Validates a task record and prints the NR summary |
| `nr_hook.py` | Checks the structure of the summary in Codex |
| `install_nr_hook.py` | Adds the hook to the Codex configuration |
| `run_evals.py` | Checks recorded responses |

They use only the Python standard library. `nr_summary.py` reads the identifiers from `references/`: a well-formed rule is recognised without any other declaration.

## The hook

| Event | Effect |
| --- | --- |
| `UserPromptSubmit` | Detects `$green-codex` and recalls the summary fields |
| `Stop` | Looks for these fields in the answer and requests at most one correction |

The hook keeps a turn identifier in `~/.codex/green-codex-hook-state`. It stores neither your request nor the answer.

## The evaluations

The `evals/cases.json` catalogue contains 37 scenarios. A scenario asks Codex a question and describes what a good answer contains. Its presence does not prove that Codex answers it well.

| Level | What it shows |
| --- | --- |
| Catalogue tests | The scenarios are well formed and cite existing rules |
| `FORMAT` | The answer contains the expected identifiers and terms |
| `SEMANTIC` | A person reviewed the reasoning of this exact answer |

To evaluate a change:

1. Ask Codex the same question with the old and the new version of the skill, in a fresh session.
2. Record the actual answers, the model, the date and the settings.
3. Have another person review the answers.
4. Run `run_evals.py`.

The [full procedure](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/evals/README.md) gives the command and the file format.

## The site and the wiki

| Source | Result |
| --- | --- |
| `docs/index.html`, `docs/en/index.html` | Home page, written by hand |
| `docs/guide/*/*.md` | HTML pages of this guide, produced by `scripts/build_guide.py` at deployment |
| `docs/guide/*/*.md` | GitHub wiki, copied by `scripts/publish-wiki.py` |

The `pages.yml` workflow publishes the site at each change to `docs/` on `main`. The repository does not contain the HTML pages of the guide.

## Publish a version

`VERSION` must match the `vX.Y.Z` tag. `scripts/verify-version-release.sh` checks it in CI.
