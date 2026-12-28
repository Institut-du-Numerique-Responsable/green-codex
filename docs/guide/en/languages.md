---
ref: languages
order: 6
section: users
nav: "Languages"
title: "Eco-design rules for 29 languages and frameworks"
description: "Java, Python, JavaScript, SQL, React, Rust and more: the eco-design rules Green Codex applies to your language or framework, with a few examples."
---

Green Codex has dedicated rules for 29 languages and frameworks, from Java and Python to React and Rust. There is nothing to configure: Codex recognises the technologies in your project from file extensions, manifests and configuration files, then reads the rules that match them.

## Three sample rules

Each rule targets a habit that is known to be costly in its ecosystem. Here are three that Codex might cite:

| Rule | What it asks for |
| --- | --- |
| `LANG-JAVA-006` | In JPA, load associations used in a loop with `JOIN FETCH` or `@EntityGraph` |
| `DB-EFF-001` | Name the columns you need instead of `SELECT *` |
| `CODE-EFF-004` | Read a large file as a stream or by pages |

The first is specific to Java. The other two belong to the general rules, which apply whatever the language. You can read the full text in the [technical catalogue](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md).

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

The number of rules says nothing about the quality of a language. It reflects what the project has documented so far.

Nor does spotting a technology make all its rules relevant. A Node.js service with no interface uses JavaScript, but a rule about the DOM does not concern it, and Codex should leave it out.

## Architectures

Some environments bring constraints that go beyond the language. The `ARCH-*` rules deal with serverless, edge, offline mobile, IoT, embedded systems, distributed systems, NoSQL and data platforms.

## Your language is not listed

Codex can still help. It applies the general `CODE-*`, `API-*` and `DB-*` rules and tells you that it has nothing more specific. If you know the language well, you can [propose a rule family](write-a-rule.md).
