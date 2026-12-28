---
ref: faq
order: 9
section: users
nav: "FAQ"
title: "Green Codex frequently asked questions"
description: "Skill not found, inactive hook, static check, compliance, privacy and licence: answers about Green Codex."
---

This page answers common questions about Green Codex: missing skill, rules not applied, silent hook, privacy, carbon and RGESN compliance.

## Why does Codex not find the skill?

Check that `~/.agents/skills/green-codex/SKILL.md` exists, then restart Codex. The copied folder must contain `SKILL.md` at its root.

## Why does Codex not apply the rules?

Codex selects the skill from your request. Write `$green-codex` to load it every time.

## Why does the hook not react?

Open `/hooks` in Codex and trust both entries. The hook acts after a `$green-codex` call or on an answer that contains an `NR summary` heading.

## What if the static check reports correct code?

The script looks for patterns and does not know your context. A `REVIEW_REQUIRED` asks for your judgement. For an unjustified `FAIL`, [open an issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) with a minimal example.

## Does my project comply with RGESN if the check finds nothing?

You cannot conclude that. The script checks three patterns, and RGESN also covers your needs, your content and your hosting.

## Does Green Codex measure carbon?

No. Without a comparable measurement, the gain remains unknown.

## Do the scripts send my code anywhere?

No. The static check, the summary and the hook run on your machine, without network calls. Codex sends your code to the OpenAI service, as in any session.

## What does the skill load into the context?

`SKILL.md`, about 11 KB. Codex then reads the reference sections the task needs.

## Can I use it for clients?

Yes, under the licence of each part:

| Content | Licence |
| --- | --- |
| Code and scripts | Apache-2.0 |
| Documentation and rules | CC BY 4.0 |
| BP-AIR, maturity and RIA31 adaptations | CC BY-SA 4.0 |
| Token rules adapted from Caveman | Apache-2.0 |

Keep the attributions. The [LICENSE](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/LICENSE) file states the scope.

## Is there a version for another assistant?

The INR maintains [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) for Claude Code and [Green Vibe](https://github.com/Institut-du-Numerique-Responsable/green-vibe) for Mistral Vibe.

## Where can I ask another question?

- [Open an issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) for a question, a bug or an idea.
- For a security flaw, follow the [security policy](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md), without a public issue.
