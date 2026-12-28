---
ref: home
order: 1
section: users
nav: "Home"
title: "Green Codex guide: eco-design with OpenAI Codex"
description: "The guide to Green Codex, the INR skill that helps OpenAI Codex design leaner software: installation, reviews, rules by language and contributing."
---

Green Codex is a skill for OpenAI Codex: a folder of instructions that Codex consults when the task calls for it. It helps Codex think about responsible digital practices while it designs, writes or reviews software, including resource use, accessibility and whether a feature is needed at all. The Institut du Numérique Responsable (INR), a French institute, maintains it.

Suppose you ask for a dashboard that refreshes every five seconds. Codex can write that. With Green Codex, it also checks whether anyone needs figures that fresh, suggests something lighter if nothing shows they do, and tells you how to verify the result.

## Use Green Codex

Installing the skill means copying one folder, and [Getting started](getting-started.md) takes you from there to a first request. If you would rather know what to expect first, [How it works](how-it-works.md) describes the method Codex follows and where it stops.

Codex reports what it sees in a set format, with a status and evidence. [Read a finding](read-a-finding.md) explains how to interpret that and where to begin. Later on, the [recipes](recipes.md) offer sample requests, a check that runs without an AI model, and a way to add it to GitHub Actions.

The other pages depend on what you are looking for:

- the rules written for your [language or framework](languages.md);
- what RGESN, GR491, Opquast, RGAA and the INR charters contribute, in [Frameworks](frameworks.md);
- ways to reduce the [tokens Codex consumes](token-sobriety.md);
- the [FAQ](faq.md), when something is not working.

## Contribute to the project

We welcome fixes, translations and reports of findings that were wrong. [Contributing](contributing.md) covers the steps, [Write a rule](write-a-rule.md) shows how a rule joins the catalogue, and [Architecture and evaluations](architecture-and-evaluations.md) presents the scripts, the site and how we evaluate what Codex answers.

## Reference documentation

The [README](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/README.md) covers the whole project. To see exactly what Codex reads, open the [skill instructions](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/SKILL.md). The [changelog](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/CHANGELOG.md) lists what changes in each version.
