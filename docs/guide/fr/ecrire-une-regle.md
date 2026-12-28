---
ref: rule
order: 11
section: contributors
nav: "Écrire une règle"
title: "Écrire une règle d'écoconception pour Green Codex"
description: "Trouver la source, rédiger une consigne vérifiable, choisir l'identifiant, mettre à jour les compteurs et tester : le parcours d'une règle Green Codex."
---

Une règle Green Codex est une consigne en anglais, précédée d'un identifiant, dans `green-codex/references/rules.md`. Pour qu'elle serve, Codex doit pouvoir répondre à trois questions en la lisant : quand l'appliquer, que changer et comment montrer que le changement est bon.

## 1. Vérifier le besoin

Cherchez d'abord une règle proche dans le [catalogue](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md). S'il en existe une, complétez-la : deux règles pour la même exigence obligent Codex à lire deux fois la même chose, et finissent par se contredire.

Si votre règle s'appuie sur un référentiel ou un guide, citez une source publique. Et avant de reprendre un texte, consultez les [droits de réutilisation](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/reuse-rights.md), car toutes les sources ne le permettent pas.

## 2. Rédiger

Ajoutez la règle à la bonne section de `green-codex/references/rules.md`. Voici une règle existante, dont vous pouvez reprendre la forme :

```markdown
- **LANG-JAVA-005:** batch JDBC writes with a bounded transaction and fetch size; avoid one commit
  or network round trip per row.
```

On y trouve les trois éléments attendus :

- le déclencheur, c'est-à-dire le cas où Codex doit l'appliquer, ici des écritures JDBC ;
- l'action, donc ce qu'il doit changer ou confirmer ;
- de quoi vérifier : un test, une mesure ou un document. Ici, on peut compter les commits et les allers-retours réseau.

N'annoncez pas de pourcentage de gain. Il dépendrait de la charge et de l'environnement, et serait faux pour la plupart des lecteurs.

## 3. Choisir l'identifiant

Prenez le numéro qui suit le dernier de la famille, par exemple `LANG-JAVA-008`. Un numéro abandonné ne se réutilise pas, parce que d'anciens rapports peuvent encore le citer. Écrivez l'identifiant en gras : c'est à cette forme que les scripts reconnaissent une règle.

## 4. Mettre à jour les compteurs

Le nombre de règles est écrit à plusieurs endroits :

- dans ce guide, pages « Comment ça marche » et « Langages », en français et en anglais ;
- dans les quatre README ;
- dans `docs/index.html` et `docs/en/index.html`.

La commande `python3 scripts/test_guide.py` signale les compteurs périmés du guide, mais pas les autres. Ceux-là se vérifient à la main.

## 5. Évaluer l'effet

Une règle bien rédigée ne change pas forcément le comportement de Codex. Si la vôtre est censée modifier ses décisions, ajoutez un scénario à `evals/cases.json`. La section [Les évaluations](architecture-et-evaluations.md#les-évaluations) explique comment comparer les réponses.

## 6. Lancer les tests

Ces trois commandes repèrent les erreurs les plus probables. Quand elles passent, lancez [toute la liste](contribuer.md#lancer-les-tests) :

```bash
python3 green-codex/scripts/test_reference_catalog.py
python3 green-codex/scripts/test_evals.py
python3 scripts/test_guide.py
```

## Ajouter un contrôle statique

Vous aimeriez que `check_sobriety.py` repère le défaut sans modèle ? C'est possible si le motif se reconnaît avec une forte confiance. Il faut alors fournir un cas fautif, un cas correct et un test dans `test_sobriety.py`.
