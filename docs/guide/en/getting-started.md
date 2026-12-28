---
ref: start
order: 2
section: users
nav: "Getting started"
title: "Install Green Codex in Codex"
description: "Copy the Green Codex skill into your personal folder, make a first request, then update or remove it."
---

To install Green Codex, copy its folder into `~/.agents/skills/`. Then write `$green-codex` at the start of a request so that Codex applies its responsible digital rules.

## 1. Install

You need Git and Codex, on macOS or Linux.

```bash
git clone https://github.com/Institut-du-Numerique-Responsable/green-codex.git
cd green-codex
mkdir -p ~/.agents/skills
cp -R green-codex ~/.agents/skills/green-codex
```

If `~/.agents/skills/green-codex` already exists, follow the update steps below instead.

Check the copy:

```bash
ls ~/.agents/skills/green-codex/SKILL.md
```

The [installation walkthrough](https://institut-du-numerique-responsable.github.io/green-codex/en/#installation-video) lasts 50 seconds, without sound, and has a transcript.

## 2. Make a first request

Open your project in Codex CLI or in the IDE extension, then write:

```text
$green-codex
Review this pull request against responsible digital practices. Cite the files,
the evidence and the checks that remain.
```

Codex can also select the skill when you do not name it. Writing `$green-codex` always loads it. If the skill does not appear, restart Codex.

## Update

From the cloned repository folder, choose a backup name that is free:

```bash
git pull
mv ~/.agents/skills/green-codex ~/green-codex-backup
cp -R green-codex ~/.agents/skills/green-codex
```

Carry your local changes over from the backup, then restart Codex.

## Remove

1. If you installed the optional hook, disable its two `nr_hook.py` entries in `/hooks`, then remove them from `~/.codex/hooks.json`.
2. Delete the `~/.agents/skills/green-codex` folder.
3. Restart Codex.

## Next

- [Read a finding](read-a-finding.md)
- [Recipes](recipes.md): sample requests, static check, hook
