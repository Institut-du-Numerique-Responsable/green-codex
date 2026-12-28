---
ref: tokens
order: 8
section: users
nav: "Token sobriety"
title: "Use fewer tokens with Codex"
description: "Where the tokens of a Codex session go, the habits that save them and the 30 NR-TOK rules that Green Codex asks the model to follow."
---

At each exchange, Codex processes your request, the files it reads, the output of commands and its own answers. As a session drags on, much of what it handles is no longer useful. Green Codex contains 30 NR-TOK rules for the model, and 15 practices on how to use Codex well.

## What you can do

Often, the best thing you can do is spare Codex a search. If you know which file is involved, name it in the request. Give the acceptance criteria and the test command as well: Codex will know when to stop, and you will go back and forth less.

Then consider how long your conversations get. When you turn to an unrelated topic, open a new task so that the old discussion is not processed again. Before you explore a risky idea, branch the conversation; if it leads nowhere, you return to where you were.

An instruction you repeat from one session to the next belongs in `AGENTS.md`. And a simple task does not need the most powerful model or the highest reasoning level.

## The rules Codex follows

| Family | Rules | Example |
| --- | --- | --- |
| Answers | NR-TOK-001 to 006 | Answer directly |
| Context | NR-TOK-007 to 014 | Search before reading a whole file |
| Operations | NR-TOK-015 to 022 | Find the cause before fixing |
| Models | NR-TOK-023 to 026 | Match the model to the task |
| Quality and measurement | NR-TOK-027 to 030 | Put quality before savings |

Seven of these rules are mandatory whenever their case arises: 007, 011, 015, 016, 022, 027 and 030. The others are recommendations, and some depend on what your version of Codex allows.

## What a saving proves

A percentage only makes sense if you compare the same task, at equal quality, and count the retries. A short answer that you had to ask for three times saved nothing.

It does not let you claim a carbon gain either. The model, the infrastructure and the usage all matter, and a token count tells you about none of them.

## Read the details

The [NR-TOK rules](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/token-sobriety.md) are published in French, along with a [guide for applying them in Codex](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/codex-token-sobriety.md). The [usage practices](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/usage-practices.md) are in English.
