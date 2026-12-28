---
ref: rule
order: 11
section: contributors
nav: "Write a rule"
title: "Write an eco-design rule for Green Codex"
description: "Choose the source, write the rule, register it, evaluate it and run the tests: add a rule to the Green Codex catalogue."
---

A Green Codex rule is an identifier and an instruction in English, in `references/rules.md`. It says when to act, what to change and how to prove it.

## 1. Check the need

First look for a similar rule in the [catalogue](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md). Extend it rather than creating a second one for the same requirement.

Cite a public source if the rule relies on a framework or a guide. Before reusing a text, read the [reuse rights](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/reuse-rights.md).

## 2. Write

Add the rule to the right section of `green-codex/references/rules.md`, in English. Existing example:

```markdown
- **LANG-JAVA-005:** batch JDBC writes with a bounded transaction and fetch size; avoid one commit
  or network round trip per row.
```

A useful rule states:

| Element | Question |
| --- | --- |
| Trigger | In which case must Codex apply it? |
| Action | What must it change or confirm? |
| Evidence | Which test, measurement or document shows it? |

Do not write a percentage gain. A figure depends on the workload and the environment.

## 3. Choose the identifier

Take the next number in the family, for example `LANG-JAVA-008`. Do not reuse an old number. Write the identifier in bold: the scripts recognise rules by this form.

## 4. Update the counts

The number of rules appears in several files:

- `docs/guide/fr/` and `docs/guide/en/`, "How it works" and "Languages" pages;
- the four READMEs;
- `docs/index.html` and `docs/en/index.html`.

`python3 scripts/test_guide.py` reports stale counts in the guide. Check the others by hand.

## 5. Evaluate the effect

Add a scenario to `evals/cases.json` if the rule changes Codex decisions. The [Architecture and evaluations](architecture-and-evaluations.md#the-evaluations) page explains the next steps.

## 6. Run the tests

Start with these commands, then run [the full list](contributing.md#run-the-tests):

```bash
python3 green-codex/scripts/test_reference_catalog.py
python3 green-codex/scripts/test_evals.py
python3 scripts/test_guide.py
```

## Add a static check

`check_sobriety.py` is limited to patterns detected with high confidence. A new check needs a faulty case, a correct case and a test in `test_sobriety.py`.
