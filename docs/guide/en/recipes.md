---
ref: recipes
order: 5
section: users
nav: "Recipes"
title: "Green Codex requests and commands to copy"
description: "Review a PR, audit a service, run the static check, add it to GitHub Actions or enable the NR summary hook."
---

Use these Green Codex requests and commands to review a change, audit a service or check a project without calling a model. Copy the one that fits your need.

## Requests to Codex

Start each request with `$green-codex`.

| Your goal | Your request |
| --- | --- |
| Review a change | Review this change. |
| Audit a service | Audit the eco-design of this service. |
| Add a feature | Add a dashboard that shows today's sales. |
| Assess an AI agent | Review this AI support agent against the responsible AI charter. |
| Compare two options | Compare these two image formats for our pages. |

Give the need, the constraints and the test command. Codex will spend less time searching.

## Check a project without a model

You need Python 3.10 or later. From the project root:

```bash
python3 ~/.agents/skills/green-codex/scripts/check_sobriety.py --path .
```

Add `--format json` to process the output with a program.

| Exit code | Meaning |
| --- | --- |
| `0` | No `FAIL`. Some `REVIEW_REQUIRED` may remain |
| `1` | At least one `FAIL` |
| `2` | Incomplete check, for example a missing path |

The script checks three patterns. An empty result does not prove compliance.

## Add the check to GitHub Actions

This workflow fails when the script finds a `FAIL`. It calls no model and needs no key.

```yaml
name: Sobriety check
on: [pull_request]
permissions:
  contents: read
jobs:
  sobriety:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v4
      - name: Fetch Green Codex
        run: git clone --depth 1 --branch v1.1.0 https://github.com/Institut-du-Numerique-Responsable/green-codex.git "$RUNNER_TEMP/green-codex"
      - name: Check the project
        run: python3 "$RUNNER_TEMP/green-codex/green-codex/scripts/check_sobriety.py" --path .
```

`--branch v1.1.0` pins the version: the result does not change without your approval.

## Enable the summary hook

This optional hook checks that the NR summary contains its fields. It requests at most one correction and does not judge whether the evidence is true.

```bash
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py --apply
```

The first command prints the configuration. The second writes it to `~/.codex/hooks.json`, after backing up the existing file. Then open `/hooks` in Codex to review and trust both entries. Without your approval, Codex does not run them.

## Produce a verifiable summary

For automation, the `nr_summary.py` script validates a task record and reruns the static check. The [summary guide](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/closing-summary.md) gives the JSON format, the command and its limits. The script prints its summary in French.
