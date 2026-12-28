---
ref: how
order: 3
section: users
nav: "How it works"
title: "How Green Codex guides OpenAI Codex"
description: "What Codex does with Green Codex: scope the request, pick from 388 rules, suggest a change and back it with evidence. Includes what the skill cannot do."
---

Green Codex gives Codex a method and a catalogue of 388 rules. Codex works out the scope of your request, picks the rules that apply, suggests a change and shows how to verify it. It does this by reading your project, so apart from one small checking script, the judgement is the model's.

## The method

1. **Set the scope.** Codex tells a targeted change from a review or a full audit. Fixing a button should not trigger an examination of the whole service.
2. **Select the rules.** It reads the sections that match your files and technologies. Loading the entire catalogue for each task would waste tokens.
3. **Propose an action.** Each selected rule leads to a concrete change, or confirms that the current code is fine.
4. **Show the evidence.** Each assessed rule gets a status, with what supports it and a way to check it.
5. **Protect the rest.** An optimisation is not acceptable if it harms security, correctness, accessibility or privacy.

For a whole service, Codex starts with a broader question, known as the 3U: is the service useful, used and usable? Very fast code behind a feature nobody opens is still waste.

## The catalogue

| Family | Identifiers | Number |
| --- | --- | --- |
| [Technical rules](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md) | `SERVICE-*`, `CODE-*`, `WEB-*`, `DB-*`, `LANG-*` and others | 221 |
| [Token sobriety](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/token-sobriety.md) | `NR-TOK-*` | 30 |
| [Responsible use of Codex](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/usage-practices.md) | `USAGE-CODEX-*` | 15 |
| [Responsible AI charter](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/responsible-ai-charter.md) | `AI-CHARTER-*` | 10 |
| [Responsible digital charter](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/nr-charter.md) | `NR-CHARTER-*` | 5 |
| [Architecture, BP-AIR](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/air-practices.md) | `AIR-*` | 18 |
| [Stakeholder maturity](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/stakeholder-maturity.md) | `STAKE-*` | 48 |
| [Responsible AI, RIA31](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/ria31.md) | `RIA-*` | 41 |
| Total | | 388 |

These identifiers are the project's own and do not follow the official numbering of the frameworks. If you quote a finding in a formal document, trace it back to the original criterion.

## The static check

The skill also contains a script, `check_sobriety.py`, that calls no model. It gives the same answer on each run, which makes it handy in continuous integration. The price is that it knows only three patterns:

- an SQL query that asks for all the columns (`SELECT *`);
- audio or video that starts on its own;
- periodic polling in JavaScript.

All the other rules rely on Codex's judgement, based on your project and the evidence you give it.

## Limits

Green Codex measures neither energy nor carbon, and it does not certify compliance with RGESN, RGAA or the European AI regulation. Nor will you see it call a language, a framework or a host "green", since the effect of a technology depends on how it is used.

Some decisions stay with you. Codex can prepare the analysis behind a purchase, but it does not choose the supplier, train your teams or vouch that they have adopted a practice.

[Frameworks](frameworks.md) describes the texts behind the rules. To see how the project checks that the skill really changes the answers, read [Architecture and evaluations](architecture-and-evaluations.md).
