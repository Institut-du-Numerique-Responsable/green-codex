---
ref: rule
order: 11
section: contributors
nav: "Write a rule"
title: "Write an eco-design rule for Green Codex"
description: "Find the source, write an instruction that can be verified, pick the identifier, update the counts and test: the path of a Green Codex rule."
---

A Green Codex rule is an instruction in English, preceded by an identifier, in `green-codex/references/rules.md`. To be of any use, it has to answer three questions for Codex: when to apply it, what to change, and how to show that the change is a good one.

## 1. Check the need

Look for a similar rule in the [catalogue](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md) first. If there is one, extend it: two rules for the same requirement make Codex read the same thing twice, and they end up contradicting each other.

If your rule relies on a framework or a guide, cite a public source. And before you reuse a text, consult the [reuse rights](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/reuse-rights.md), because not all sources allow it.

## 2. Write

Add the rule to the right section of `green-codex/references/rules.md`. Here is an existing one whose form you can borrow:

```markdown
- **LANG-JAVA-005:** batch JDBC writes with a bounded transaction and fetch size; avoid one commit
  or network round trip per row.
```

It contains the three things we expect:

- the trigger, meaning the case in which Codex must apply it, here JDBC writes;
- the action, or what it must change or confirm;
- something to verify: a test, a measurement or a document. Here, you can count commits and network round trips.

Do not announce a percentage gain. It would depend on the workload and the environment, and would be wrong for most readers.

## 3. Choose the identifier

Take the number after the last one in the family, for example `LANG-JAVA-008`. Never reuse a retired number, because older reports may still cite it. Write the identifier in bold: that is how the scripts recognise a rule.

## 4. Update the counts

The number of rules is written in several places:

- in this guide, on the "How it works" and "Languages" pages, in French and in English;
- in the four READMEs;
- in `docs/index.html` and `docs/en/index.html`.

The command `python3 scripts/test_guide.py` reports stale counts in the guide, but not the others. Check those by hand.

## 5. Evaluate the effect

A well-written rule does not necessarily change what Codex does. If yours is meant to affect its decisions, add a scenario to `evals/cases.json`. The section on [evaluations](architecture-and-evaluations.md#the-evaluations) explains how to compare the answers.

## 6. Run the tests

These three commands catch the most likely mistakes. Once they pass, run [the full list](contributing.md#run-the-tests):

```bash
python3 green-codex/scripts/test_reference_catalog.py
python3 green-codex/scripts/test_evals.py
python3 scripts/test_guide.py
```

## Add a static check

Would you like `check_sobriety.py` to spot the defect without a model? That is possible if the pattern can be recognised with high confidence. You then need to supply a faulty case, a correct case and a test in `test_sobriety.py`.
