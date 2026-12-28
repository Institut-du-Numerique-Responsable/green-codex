---
ref: languages
order: 6
section: users
nav: "Languages"
title: "Eco-design rules by language and framework"
description: "Java, Python, JavaScript, SQL, React, Rust and 23 others: the Green Codex rule families for your languages and frameworks."
---

Green Codex covers 29 languages and frameworks. Codex identifies them from extensions, manifests and configuration, then reads the matching rules.

## Programming languages

| Language | Identifiers | Rules |
| --- | --- | --- |
| Java | `LANG-JAVA-*` | 7 |
| Kotlin | `LANG-KOTLIN-*` | 2 |
| Scala | `LANG-SCALA-*` | 3 |
| Rust | `LANG-RUST-*` | 5 |
| C | `LANG-C-*` | 5 |
| C++ | `LANG-CPP-*` | 4 |
| C# | `LANG-CSHARP-*` | 7 |
| Swift | `LANG-SWIFT-*` | 5 |
| Go | `LANG-GO-*` | 6 |
| Python | `LANG-PYTHON-*` | 6 |
| PHP | `LANG-PHP-*` | 3 |
| Ruby | `LANG-RUBY-*` | 3 |
| Julia | `LANG-JULIA-*` | 2 |
| Nim | `LANG-NIM-*` | 2 |
| Zig | `LANG-ZIG-*` | 3 |
| Shell | `LANG-SHELL-*` | 7 |
| SQL | `LANG-SQL-*` | 7 |
| PL/SQL | `LANG-PLSQL-*` | 3 |

## Web and frameworks

| Technology | Identifiers | Rules |
| --- | --- | --- |
| JavaScript, TypeScript | `LANG-JS-*` | 9 |
| HTML | `LANG-HTML-*` | 4 |
| CSS | `LANG-CSS-*` | 4 |
| React | `LANG-REACT-*` | 4 |
| Vue | `LANG-VUE-*` | 3 |
| Angular | `LANG-ANGULAR-*` | 3 |
| Svelte | `LANG-SVELTE-*` | 3 |
| Preact | `LANG-PREACT-*` | 3 |
| Astro | `LANG-ASTRO-*` | 3 |
| Solid | `LANG-SOLID-*` | 4 |

The [technical catalogue](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md) gives the text of each rule.

## Examples

| Rule | What it requires |
| --- | --- |
| `LANG-JAVA-006` | In JPA, load the associations a loop walks with `JOIN FETCH` or `@EntityGraph` |
| `DB-EFF-001` | Name the useful columns instead of `SELECT *` |
| `CODE-EFF-004` | Read a large file as a stream or in pages |

## Architectures

`ARCH-*` rules also cover serverless, edge, offline mobile, IoT, embedded, distributed systems, NoSQL and data platforms.

## Your language is not listed

Codex applies the general `CODE-*`, `API-*` and `DB-*` rules, and states this limit. You can also [propose a rule family](write-a-rule.md).

Identifying a technology does not make all its rules applicable. A DOM rule does not concern a Node.js service without an interface.
