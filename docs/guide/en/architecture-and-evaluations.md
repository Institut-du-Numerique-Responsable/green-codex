---
ref: architecture
order: 12
section: contributors
nav: "Architecture and evaluations"
title: "Green Codex architecture and skill evaluation"
description: "How the Green Codex repository is organised, what each script and the hook do, and how to compare Codex answers before and after a change."
---

Green Codex consists of Markdown files that Codex reads, plus a few Python scripts with no dependencies. The hard part of such a project is knowing whether a change really improves the model's answers, so 37 evaluation scenarios let you compare them before and after.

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

Codex loads all of `SKILL.md` as soon as the skill is called, which is a good reason to keep it short. That file then points Codex to the sections of `references/` that the task needs.

## The skill scripts

| Script | Role |
| --- | --- |
| `check_sobriety.py` | Looks for three patterns: SQL, automatic playback, polling |
| `nr_summary.py` | Validates a task record and prints the NR summary |
| `nr_hook.py` | Checks the structure of the summary in Codex |
| `install_nr_hook.py` | Adds the hook to the Codex configuration |
| `run_evals.py` | Checks recorded responses |

They all make do with the Python standard library. `nr_summary.py` finds the identifiers directly in `references/`, so a rule in the right format is recognised without being declared anywhere else.

## The hook

The hook responds to two Codex events. When you send a request (`UserPromptSubmit`), it detects `$green-codex` and recalls the fields of the summary. When Codex finishes its answer (`Stop`), it looks for those fields and asks for one correction at most.

In between, it has to remember the current turn. For that it keeps an identifier in `~/.codex/green-codex-hook-state`, and stores neither your request nor the answer.

## The evaluations

The file `evals/cases.json` contains 37 scenarios. Each one asks Codex a question and describes what a good answer should contain. The existence of a scenario does not prove that Codex answers it well; for that, someone has to collect real answers and have them read.

Three levels of checking complement each other:

- the catalogue tests verify that the scenarios are well formed and cite rules that exist;
- the `FORMAT` level verifies that an answer contains the expected identifiers and terms;
- the `SEMANTIC` level means that a person has reviewed the reasoning of that particular answer.

To evaluate a change:

1. Ask Codex the same question with the old version of the skill, then the new one, each time in a fresh session.
2. Record the answers as they are, with the model, the date and the settings.
3. Have someone else review them.
4. Run `run_evals.py`.

The [full procedure](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/evals/README.md) gives the command and the file format.

## The site and the wiki

The home page of the site is written by hand, in `docs/index.html` and `docs/en/index.html`. The pages of this guide start from the Markdown in `docs/guide/`: `scripts/build_guide.py` turns them into HTML at deployment, and `scripts/publish-wiki.py` copies them to the GitHub wiki. That is why the generated HTML is not in the repository.

The `pages.yml` workflow publishes the site whenever `docs/` changes on `main`.

## Publish a version

The number in `VERSION` must match the `vX.Y.Z` tag. In CI, `scripts/verify-version-release.sh` rejects the release if they differ.
