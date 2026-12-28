---
ref: read
order: 4
section: users
nav: "Read a finding"
title: "Read a Green Codex finding and closing summary"
description: "PASS, FAIL, REVIEW_REQUIRED: the meaning of each status, the format of a finding and the content of the NR summary."
---

A Green Codex finding links a rule, a file and a line to one of three statuses: `PASS`, `FAIL` or `REVIEW_REQUIRED`. It proposes an action and a way to check it.

## A finding, line by line

```text
REVIEW_REQUIRED SERVICE-EFF-001 at docs/specs/dashboard.md:12
No evidence that users need figures refreshed every 5 seconds.
Action: confirm the need, then update on a server event instead of polling (CODE-EFF-017).
Verification: usage tally on the current page, then request count before and after.
```

| Element | Meaning |
| --- | --- |
| `REVIEW_REQUIRED` | Status of the finding |
| `SERVICE-EFF-001` | Assessed rule |
| `docs/specs/dashboard.md:12` | File and line, or evidence about the service |
| Second line | What Codex observed |
| `Action` | The proposed change |
| `Verification` | How to check the result |

## The statuses

| Status | Meaning |
| --- | --- |
| `PASS` | The evidence is sufficient within the stated scope |
| `FAIL` | Codex found a violation and can show it |
| `REVIEW_REQUIRED` | Evidence, a test or a decision is missing |

Missing evidence does not establish a fault. A rule that does not apply does not get `PASS`: Codex excludes it and, in a full audit, explains why.

## Choose what to handle

1. Read the `FAIL` findings and open the cited lines.
2. For each `REVIEW_REQUIRED`, look for the missing evidence or decide who can provide it.
3. Start with the most used journeys and the reversible changes.
4. Run the stated verification again after the fix.

## The NR summary

NR stands for "numérique responsable", responsible digital practices. A task that applies or assesses a rule ends with a short summary:

| Field | Content |
| --- | --- |
| Action | What Codex did, with the rule identifiers |
| Benefit | What your users gain |
| Evidence | The test or observation that supports the action |
| Limits | What remains unknown or unmeasured |

A simple answer needs no summary.

## Claim a gain

Compare the same task before and after, under the same conditions. Record the method, the workload and the uncertainty. Token count, latency or cost do not give a carbon measurement. The [measurement protocol](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/measurement.md) details each step.
