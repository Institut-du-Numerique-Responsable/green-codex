---
ref: languages
order: 6
section: users
nav: "Langages"
title: "Écoconception : les 29 langages et frameworks couverts"
description: "Java, Python, JavaScript, SQL, React, Rust et d'autres : les règles d'écoconception que Green Codex applique à votre langage, avec des exemples."
---

Green Codex a des règles propres à 29 langages et frameworks, de Java et Python à React ou Rust. Vous n'avez rien à configurer : Codex reconnaît les technologies de votre projet grâce aux extensions de fichiers, aux manifestes et à la configuration, puis lit les règles correspondantes.

## Trois exemples de règles

Chaque règle porte sur une habitude coûteuse, connue dans l'écosystème concerné. En voici trois, telles que Codex peut vous les citer :

| Règle | Ce qu'elle demande |
| --- | --- |
| `LANG-JAVA-006` | En JPA, charger les associations parcourues par une boucle avec `JOIN FETCH` ou `@EntityGraph` |
| `DB-EFF-001` | Nommer les colonnes utiles à la place de `SELECT *` |
| `CODE-EFF-004` | Lire un gros fichier en flux ou par pages |

La première est propre à Java. Les deux autres font partie des règles générales, qui s'appliquent quel que soit le langage. Le texte complet se trouve dans le [catalogue technique](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md), en anglais.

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

Le nombre de règles ne dit rien de la qualité d'un langage. Il reflète ce que le projet a documenté jusqu'ici.

Repérer une technologie ne rend pas non plus toutes ses règles applicables. Un service Node.js sans interface utilise JavaScript, mais une règle sur le DOM ne le concerne pas, et Codex doit l'écarter.

## Architectures

Certains contextes ont des contraintes qui dépassent le langage. Les règles `ARCH-*` traitent le serverless, l'edge, le mobile hors ligne, l'IoT, l'embarqué, les systèmes distribués, le NoSQL et les plateformes de données.

## Votre langage n'est pas dans la liste

Codex peut quand même vous aider. Il applique les règles générales `CODE-*`, `API-*` et `DB-*`, et vous signale qu'il n'a rien de plus précis. Si vous connaissez bien ce langage, vous pouvez [proposer une famille de règles](ecrire-une-regle.md).
