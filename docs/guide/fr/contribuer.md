---
ref: contributing
order: 10
section: contributors
nav: "Contribuer"
title: "Contribuer à Green Codex : issues, tests et pull requests"
description: "Corriger une règle, une page ou une traduction de Green Codex : préparer son poste, lancer les tests et ouvrir une pull request."
---

Vous pouvez aider Green Codex en signalant un constat injustifié, en proposant une règle ou en corrigeant ce guide. Cette page donne les tests à lancer et les étapes de la pull request.

## Choisir une contribution

| Vous avez | Faites |
| --- | --- |
| Un constat injustifié ou un bug | [Ouvrez une issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) avec un exemple minimal |
| Une idée de règle | Ouvrez une issue, puis lisez [Écrire une règle](ecrire-une-regle.md) |
| Une erreur dans ce guide | Corrigez la page dans `docs/guide/` |
| Une faille de sécurité | Suivez la [politique de sécurité](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md) |

## Préparer votre poste

Il vous faut Git et Python 3.10 ou plus récent. Les tests du paquet n'utilisent que la bibliothèque standard.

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

La CI relance ces contrôles, vérifie l'orthographe et teste les liens Markdown.

## Ouvrir la pull request

1. Traitez un seul sujet.
2. Expliquez le problème, le résultat obtenu, vos vérifications et leurs limites.
3. Ajoutez une ligne sous `Unreleased` dans `CHANGELOG.md`.
4. Attendez la CI et la relecture d'un responsable du code.

Les textes suivent les [règles d'expression](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/expression.md) du projet, messages de commit compris.

## Modifier ou traduire

| Texte | Fichiers à garder alignés |
| --- | --- |
| README | `README.md` (source), `README.fr.md`, `README.de.md`, `README.es.md` |
| Page d'accueil | `docs/index.html`, `docs/en/index.html` |
| Ce guide | `docs/guide/fr/`, `docs/guide/en/` |

Les deux versions d'une page du guide portent le même `ref` dans leur en-tête. Pour relire le résultat dans un navigateur, lancez `python3 scripts/build_guide.py`, puis ouvrez `docs/guide/fr/index.html`.

Après l'ajout d'une page, complétez `docs/sitemap.xml` : `test_guide.py` donne l'adresse manquante.

Un mainteneur recopie le guide dans le wiki GitHub avec `python3 scripts/publish-wiki.py --push`. Cette copie écrase les modifications faites en ligne dans le wiki.

Le [guide de contribution](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/CONTRIBUTING.md) (en anglais) complète cette page.
