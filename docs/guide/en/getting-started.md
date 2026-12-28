---
ref: start
order: 2
section: users
nav: "Getting started"
title: "Install Green Codex in OpenAI Codex"
description: "Copy the Green Codex skill into your personal folder, have Codex review a pull request, then learn how to update the skill or remove it cleanly."
---

You install Green Codex by copying a folder into `~/.agents/skills/`, where Codex looks for your personal skills. It is then available in all your projects. Write `$green-codex` at the start of a request and Codex applies the responsible digital rules to that task.

## 1. Install

You need Git and Codex, on macOS or Linux. If you already have a `~/.agents/skills/green-codex` folder, go straight to [Update](#update): copying again would put the new folder inside the old one.

```bash
git clone https://github.com/Institut-du-Numerique-Responsable/green-codex.git
cd green-codex
mkdir -p ~/.agents/skills
cp -R green-codex ~/.agents/skills/green-codex
```

To check that the copy landed in the right place, run this. It should print the path of the file:

```bash
ls ~/.agents/skills/green-codex/SKILL.md
```

There is also an [installation walkthrough](https://institut-du-numerique-responsable.github.io/green-codex/en/#installation-video). It lasts 50 seconds, has no sound and comes with a transcript.

## 2. Make a first request

Open your project in Codex CLI or in the extension for your editor. An open pull request is a good first test, because you already know the code and can judge the answer:

```text
$green-codex
Review this pull request against responsible digital practices. Cite the files,
the evidence and the checks that remain.
```

Codex can also pick the skill on its own, based on what you ask. It will not do so every time, so writing `$green-codex` removes the doubt. If the skill does not appear, restart Codex.

The answer contains findings with a status: `PASS`, `FAIL` or `REVIEW_REQUIRED`. [Read a finding](read-a-finding.md) explains what they mean.

## Update

Updating replaces the installed folder. If you have edited the skill, your changes stay in the backup made by the second command. Run these from the cloned repository, with a backup name that is not taken:

```bash
git pull
mv ~/.agents/skills/green-codex ~/green-codex-backup
cp -R green-codex ~/.agents/skills/green-codex
```

Bring your own changes back from the backup if you had any, then restart Codex.

## Remove

The skill leaves nothing outside its folder unless you enabled the optional hook. If you did, deal with the hook first. Otherwise Codex would try to run a script that is gone.

1. If you installed the hook, disable its two `nr_hook.py` entries in `/hooks`, then remove them from `~/.codex/hooks.json`.
2. Delete the `~/.agents/skills/green-codex` folder.
3. Restart Codex.
