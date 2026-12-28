---
ref: faq
order: 9
section: users
nav: "FAQ"
title: "Green Codex FAQ: setup, privacy, compliance"
description: "Skill not found, silent hook, false positive, code privacy, RGESN compliance, licences: answers to common questions about Green Codex."
---

These are the questions that come up about Green Codex, the INR's eco-design skill for OpenAI Codex. The first few deal with common setup problems. After that come questions about what the tool proves, what happens to your code and which licences apply.

## Why does Codex not find the skill?

Usually, the folder is in the wrong place. The file `~/.agents/skills/green-codex/SKILL.md` must exist at that exact path; if it sits one level deeper, the copy went into a folder that was already there. Fix the location, then restart Codex.

## Why does Codex not apply the rules?

Because it chooses its own skills from your request, and a request that mentions neither performance nor eco-design may not bring this one to mind. Write `$green-codex` at the start to load it every time.

## Why does the hook not react?

It is probably waiting for your approval. Open `/hooks` in Codex and trust both entries. Note that it only acts in two cases: after a `$green-codex` call, or when the answer contains an `NR summary` heading.

## What if the static check reports correct code?

Look at the status first. The script searches for patterns without knowing your context, and a `REVIEW_REQUIRED` is asking you to decide: if the code is fine, you have nothing to change. An unjustified `FAIL`, on the other hand, is a defect in the script. [Open an issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) with a minimal example so that we can fix it.

## Does my project comply with RGESN if the check finds nothing?

Nothing lets you say so. The script checks three patterns in the code, while RGESN also covers your needs, your content and your hosting.

## Does Green Codex measure carbon?

No. It can help you remove unnecessary work, but without a comparable measurement before and after, the gain remains unknown.

## Do the scripts send my code anywhere?

No, the static check, the summary and the hook run on your machine and make no network calls. Codex itself sends your code to the OpenAI service, with or without Green Codex.

## What does the skill load into the context?

Codex first reads `SKILL.md`, which is about 11 KB. It then opens the reference sections the task needs, without loading the whole catalogue.

## Can I use it for clients?

Yes, as long as you keep the attributions. Each part of the project has its own licence, and the [LICENSE](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/LICENSE) file states what it covers:

| Content | Licence |
| --- | --- |
| Code and scripts | Apache-2.0 |
| Documentation and rules | CC BY 4.0 |
| BP-AIR, maturity and RIA31 adaptations | CC BY-SA 4.0 |
| Token rules adapted from Caveman | Apache-2.0 |

## Is there a version for another assistant?

Yes. The INR maintains [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) for Claude Code and [Green Vibe](https://github.com/Institut-du-Numerique-Responsable/green-vibe) for Mistral Vibe.

## Where can I ask another question?

On GitHub, by [opening an issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose), whether you have a question, a bug or an idea. Security flaws are the exception: keep them out of public issues and follow the [security policy](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md).
