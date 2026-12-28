---
ref: languages
order: 6
section: users
nav: "Langages"
title: "Règles d'écoconception par langage et framework"
description: "Java, Python, JavaScript, SQL, React, Rust et 23 autres : les familles de règles Green Codex pour vos langages et frameworks."
---

Green Codex couvre 29 langages et frameworks. Codex les repère grâce aux extensions, aux manifestes et à la configuration, puis lit les règles correspondantes.

## Langages

| Langage | Identifiants | Règles |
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

## Web et frameworks

| Technologie | Identifiants | Règles |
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

Le [catalogue technique](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md) (en anglais) donne le texte de chaque règle.

## Exemples

| Règle | Ce qu'elle demande |
| --- | --- |
| `LANG-JAVA-006` | En JPA, charger les associations parcourues par une boucle avec `JOIN FETCH` ou `@EntityGraph` |
| `DB-EFF-001` | Nommer les colonnes utiles à la place de `SELECT *` |
| `CODE-EFF-004` | Lire un gros fichier en flux ou par pages |

## Architectures

Des règles `ARCH-*` traitent aussi le serverless, l'edge, le mobile hors ligne, l'IoT, l'embarqué, les systèmes distribués, le NoSQL et les plateformes de données.

## Votre langage n'est pas dans la liste

Codex applique les règles générales `CODE-*`, `API-*` et `DB-*`, et signale cette limite. Vous pouvez aussi [proposer une famille de règles](ecrire-une-regle.md).

Repérer une technologie ne rend pas toutes ses règles applicables. Une règle sur le DOM ne concerne pas un service Node.js sans interface.
