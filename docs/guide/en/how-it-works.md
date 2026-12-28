---
ref: how
order: 3
section: users
nav: "How it works"
title: "How Green Codex guides Codex towards leaner services"
description: "Method, rule families, statuses and limits: what the Green Codex skill does and what it leaves to your judgement."
---

Green Codex gives Codex a five-step method: scope the request, choose the useful rules, propose an action, prove it and preserve the quality of the service.

## The method

1. **Set the scope.** Codex identifies the request: a targeted change, a review or a full audit.
2. **Select the rules.** It reads the sections that match your files and technologies, without loading the whole catalogue.
3. **Propose an action.** Each selected rule leads to a concrete change or confirms the current code.
4. **Prove it.** Each assessed rule gets a status, with its evidence and a way to check it.
5. **Preserve.** No optimisation may reduce security, correctness, accessibility or privacy.

For a whole service, Codex starts with the 3U: useful, used, usable. Fast code for a useless feature is still waste.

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

These identifiers belong to the project. They do not reuse the official numbering of the frameworks.

## The static check

The `check_sobriety.py` script looks for three patterns in your files, without calling a model:

- an SQL projection that is too wide (`SELECT *`);
- media that plays automatically;
- periodic polling in JavaScript.

Codex assesses the other rules by reading your project and your evidence.

## What Green Codex does not do

- It does not measure energy or carbon.
- It does not certify compliance with RGESN, RGAA or the European AI regulation.
- It does not call any language, framework or host "green".
- It does not replace human decisions such as purchasing, training and adoption.

## Go further

- [Frameworks](frameworks.md)
- [Architecture and evaluations](architecture-and-evaluations.md), for contributors
