---
ref: contributing
order: 10
section: contributors
nav: "Contribuer"
title: "Contribuer à Green Codex : par où commencer"
description: "Signaler un faux positif, corriger une page ou proposer une règle Green Codex : préparer votre poste, lancer les tests et ouvrir la pull request."
---

Il y a plusieurs façons de contribuer à Green Codex, et la plus utile est parfois de nous signaler un constat qui se trompe. Pour cela, une issue suffit. Si vous voulez modifier une règle, une page ou une traduction, il vous faudra Git, Python et quelques minutes pour lancer les tests.

## Signaler ou proposer

Pour un constat injustifié ou un bug, [ouvrez une issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) avec le plus petit exemple qui le reproduit. Passez aussi par une issue pour une idée de règle avant de la rédiger : quelqu'un connaît peut-être déjà une règle voisine. La page [Écrire une règle](ecrire-une-regle.md) prend ensuite le relais.

Une erreur dans ce guide se corrige directement dans `docs/guide/`. En revanche, ne publiez pas une faille de sécurité dans une issue ; la [politique de sécurité](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md) indique comment nous prévenir.

## Préparer votre poste

Vous avez besoin de Git et de Python 3.10 ou plus récent. Il n'y a pas de dépendance à installer : les tests du paquet n'utilisent que la bibliothèque standard. Créez votre fork sur GitHub, puis :

```bash
git clone https://github.com/VOTRE-COMPTE/green-codex.git
cd green-codex
git checkout -b ma-contribution
```

## Lancer les tests

```bash
python3 green-codex/scripts/test_skill.py
python3 green-codex/scripts/test_sobriety.py
python3 green-codex/scripts/test_nr_summary.py
python3 green-codex/scripts/test_nr_hook.py
python3 green-codex/scripts/test_reference_catalog.py
python3 green-codex/scripts/test_green_claude_mapping.py
python3 green-codex/scripts/test_evals.py
python3 green-codex/scripts/test_eval_review.py
python3 green-codex/scripts/check_sobriety.py --path .
python3 scripts/test_guide.py
bash scripts/test-release-version.sh
```

La CI relance ces contrôles sur votre pull request. Elle vérifie en plus l'orthographe et les liens Markdown.

## Ouvrir la pull request

1. Limitez-vous à un seul sujet, pour que la relecture reste rapide.
2. Expliquez le problème, le résultat obtenu, ce que vous avez vérifié et ce que vous n'avez pas pu vérifier.
3. Ajoutez une ligne sous `Unreleased` dans `CHANGELOG.md`.
4. Attendez la CI et la relecture d'un responsable du code.

Le projet a ses [règles d'expression](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/expression.md), qui valent pour tous les textes, messages de commit compris.

## Modifier ou traduire

Plusieurs textes existent en plusieurs langues et doivent rester cohérents. Si vous en modifiez un, pensez aux autres :

| Texte | Fichiers à garder alignés |
| --- | --- |
| README | `README.md` (source), `README.fr.md`, `README.de.md`, `README.es.md` |
| Page d'accueil | `docs/index.html`, `docs/en/index.html` |
| Ce guide | `docs/guide/fr/`, `docs/guide/en/` |

Dans le guide, les deux versions d'une page se reconnaissent à leur `ref`, identique dans l'en-tête. Pour voir le résultat dans un navigateur, lancez `python3 scripts/build_guide.py`, puis ouvrez `docs/guide/fr/index.html`. Si vous ajoutez une page, complétez aussi `docs/sitemap.xml` : `test_guide.py` vous donne l'adresse qui manque.

Le wiki GitHub est une copie du guide. Un mainteneur la met à jour avec `python3 scripts/publish-wiki.py --push`, ce qui efface les modifications faites en ligne. Corrigez donc toujours la page dans le dépôt.

Le [guide de contribution](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/CONTRIBUTING.md), en anglais, donne les détails qui manquent ici.
