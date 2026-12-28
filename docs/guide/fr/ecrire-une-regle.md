---
ref: rule
order: 11
section: contributors
nav: "Écrire une règle"
title: "Écrire une règle d'écoconception pour Green Codex"
description: "Choisir la source, rédiger la règle, l'enregistrer, l'évaluer et lancer les tests : ajouter une règle au catalogue Green Codex."
---

Une règle Green Codex tient en un identifiant et une consigne en anglais, dans `references/rules.md`. Elle dit quand agir, quoi changer et comment le prouver.

## 1. Vérifier le besoin

Cherchez d'abord une règle voisine dans le [catalogue](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md). Complétez-la plutôt que d'en créer une seconde pour la même exigence.

Citez une source publique si la règle s'appuie sur un référentiel ou un guide. Avant de reprendre un texte, lisez les [droits de réutilisation](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/reuse-rights.md).

## 2. Rédiger

Ajoutez la règle à la bonne section de `green-codex/references/rules.md`, en anglais. Exemple existant :

```markdown
- **LANG-JAVA-005:** batch JDBC writes with a bounded transaction and fetch size; avoid one commit
  or network round trip per row.
```

Une règle utile précise :

| Élément | Question |
| --- | --- |
| Déclencheur | Dans quel cas Codex doit-il l'appliquer ? |
| Action | Que doit-il changer ou confirmer ? |
| Preuve | Quel test, quelle mesure ou quel document le montre ? |

N'écrivez pas de pourcentage de gain. Un chiffre dépend de la charge et de l'environnement.

## 3. Choisir l'identifiant

Prenez le numéro suivant de la famille, par exemple `LANG-JAVA-008`. Ne réutilisez pas un ancien numéro. Écrivez l'identifiant en gras : les scripts reconnaissent les règles à cette forme.

## 4. Mettre à jour les compteurs

Le nombre de règles figure dans plusieurs fichiers :

- `docs/guide/fr/` et `docs/guide/en/`, pages « Comment ça marche » et « Langages » ;
- les quatre README ;
- `docs/index.html` et `docs/en/index.html`.

`python3 scripts/test_guide.py` signale les compteurs périmés du guide. Vérifiez les autres à la main.

## 5. Évaluer l'effet

Ajoutez un scénario à `evals/cases.json` si la règle change les décisions de Codex. La page [Architecture et évaluations](architecture-et-evaluations.md#les-évaluations) explique la suite.

## 6. Lancer les tests

Commencez par ces commandes, puis lancez [toute la liste](contribuer.md#lancer-les-tests) :

```bash
python3 green-codex/scripts/test_reference_catalog.py
python3 green-codex/scripts/test_evals.py
python3 scripts/test_guide.py
```

## Ajouter un contrôle statique

`check_sobriety.py` se limite aux motifs détectés avec une forte confiance. Un nouveau contrôle demande un cas fautif, un cas correct et un test dans `test_sobriety.py`.
