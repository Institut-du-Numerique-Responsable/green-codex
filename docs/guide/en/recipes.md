---
ref: recipes
order: 5
section: users
nav: "Recipes"
title: "Green Codex recipes: prompts, CI check and hook"
description: "Prompts to copy for a review or an audit with Green Codex, the static check in GitHub Actions, and the hook that verifies the NR summary."
---

Here are the Green Codex requests and commands people need most often. The first ones are prompts for Codex, for a review or an audit. The others run scripts on your machine or in your continuous integration, and none of those scripts calls an AI model.

## Requests to Codex

Start with `$green-codex`, then ask the way you normally would. You can use these as they are:

| Your goal | Your request |
| --- | --- |
| Review a change | Review this change. |
| Audit a service | Audit the eco-design of this service. |
| Add a feature | Add a dashboard that shows today's sales. |
| Assess an AI agent | Review this AI support agent against the responsible AI charter. |
| Compare two options | Compare these two image formats for our pages. |

The answers get better when you add the need, the constraints and the test command, because Codex does not have to guess them or search the project to find them.

## Check a project without a model

The checking script needs Python 3.10 or later. Run it from the project root:

```bash
python3 ~/.agents/skills/green-codex/scripts/check_sobriety.py --path .
```

It prints its findings as text. If another program has to read them, add `--format json`. The exit code sums up the result:

| Exit code | Meaning |
| --- | --- |
| `0` | No `FAIL`. Some `REVIEW_REQUIRED` may remain |
| `1` | At least one `FAIL` |
| `2` | Incomplete check, for example a missing path |

Remember that this script looks for three patterns only, described in [How it works](how-it-works.md#the-static-check). An empty result does not prove compliance.

## Add the check to GitHub Actions

This workflow runs the same script on each pull request and fails as soon as it finds a `FAIL`. No model is involved, so you have no API key to provide.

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

The `--branch v1.1.0` option pins the version. Without it, a new rule could make your pull requests fail overnight; with it, you choose when to move to another version.

## Enable the summary hook

Codex may leave out a field of the [NR summary](read-a-finding.md#the-nr-summary). This optional hook checks for that and asks for one correction at most. It looks at whether the fields are present and does not judge whether the evidence is true.

```bash
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py --apply
```

The first command shows you the configuration and changes nothing. The second writes it to `~/.codex/hooks.json`, after backing up the existing file. One step remains: open `/hooks` in Codex, review the two entries and trust them. Codex does not run them without your approval.

## Produce a verifiable summary

If you automate tasks, the `nr_summary.py` script validates a record of what was done and reruns the static check, which leaves you a trace that someone can verify later. The [summary guide](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/closing-summary.md) gives the JSON format, the command and its limits. Note that the script prints its summary in French.
