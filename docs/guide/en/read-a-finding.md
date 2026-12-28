---
ref: read
order: 4
section: users
nav: "Read a finding"
title: "Read a Green Codex finding and decide what to do"
description: "What PASS, FAIL and REVIEW_REQUIRED mean in a Green Codex review, which findings to handle first, and how to read the NR summary that ends a task."
---

A Green Codex finding ties a rule to a precise place in the project and gives it a status: `PASS`, `FAIL` or `REVIEW_REQUIRED`. Codex adds what it observed, the change it suggests and how to verify it, so you have what you need to disagree as well as to follow.

## An annotated example

```text
REVIEW_REQUIRED SERVICE-EFF-001 at docs/specs/dashboard.md:12
No evidence that users need figures refreshed every 5 seconds.
Action: confirm the need, then update on a server event instead of polling (CODE-EFF-017).
Verification: usage tally on the current page, then request count before and after.
```

| Element | Meaning |
| --- | --- |
| `REVIEW_REQUIRED` | The status of the finding |
| `SERVICE-EFF-001` | The rule assessed |
| `docs/specs/dashboard.md:12` | The file and line, or evidence about the service |
| Second line | What Codex observed |
| `Action` | The change it suggests |
| `Verification` | How to check the result |

Here, Codex read in a specification that the figures refresh every five seconds. Nothing shows that users need this, and nothing shows that they don't, so it hands the question back to you.

## What the statuses say

- `PASS`: the evidence is sufficient, within the scope Codex states.
- `FAIL`: Codex found a violation and can show it to you.
- `REVIEW_REQUIRED`: evidence, a test or a decision is missing.

Missing evidence does not establish a fault. With `REVIEW_REQUIRED`, Codex is flagging something it cannot settle alone. As for a rule that has nothing to do with your project, it does not get a `PASS`, which would flatter the result. Codex leaves it out and, in a full audit, explains why.

## Where to start

Begin with the `FAIL` findings: open the lines cited and make sure the problem is real. For each `REVIEW_REQUIRED`, ask yourself who has the missing information. It may be in your usage statistics, or with the person who asked for the feature.

If the list is long, put the busiest user journeys and the changes that are easy to undo at the top. After a fix, run the verification given in the finding again.

## The NR summary

NR stands for "numérique responsable", French for responsible digital practices. When a task has applied or assessed at least one rule, Codex ends with a short summary, so a colleague can understand what was done without rereading the conversation.

| Field | Content |
| --- | --- |
| Action | What Codex did, with the rule identifiers |
| Benefit | What your users gain |
| Evidence | The test or observation that supports the action |
| Limits | What remains unknown or unmeasured |

A simple answer needs no summary.

## Before you claim a gain

Fixing a finding does not tell you how much you saved. To say so, compare the same task before and after, under the same conditions, and record the method, the workload and the uncertainty. Beware of shortcuts too: a token count, a latency figure or a bill is not a carbon measurement. The [measurement protocol](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/measurement.md) goes through each step.
