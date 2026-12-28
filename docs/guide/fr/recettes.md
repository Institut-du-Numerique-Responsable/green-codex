---
ref: recipes
order: 5
section: users
nav: "Recettes"
title: "Demandes et commandes Green Codex à copier"
description: "Relire une PR, auditer un service, lancer le contrôle statique, l'ajouter à GitHub Actions ou activer le hook du bilan NR."
---

Ces demandes et commandes Green Codex servent à relire un changement, auditer un service ou contrôler un projet sans appeler de modèle. Copiez celle qui correspond à votre besoin.

## Demandes à Codex

Commencez chaque demande par `$green-codex`.

| Votre but | Votre demande |
| --- | --- |
| Relire un changement | Examine ce changement. |
| Auditer un service | Audite l'écoconception de ce service. |
| Ajouter une fonction | Ajoute un tableau de bord qui affiche les ventes du jour. |
| Évaluer un agent d'IA | Examine cet agent de support IA au regard de la charte IA responsable. |
| Comparer deux options | Compare ces deux formats d'image pour nos pages. |

Donnez le besoin, les contraintes et la commande de test. Codex cherchera moins longtemps.

## Contrôler un projet sans modèle

Il vous faut Python 3.10 ou plus récent. Depuis la racine du projet :

```bash
python3 ~/.agents/skills/green-codex/scripts/check_sobriety.py --path .
```

Ajoutez `--format json` pour traiter la sortie avec un programme.

| Code de sortie | Sens |
| --- | --- |
| `0` | Aucun `FAIL`. Des `REVIEW_REQUIRED` peuvent rester |
| `1` | Au moins un `FAIL` |
| `2` | Contrôle incomplet, par exemple un chemin absent |

Le script contrôle trois motifs. Un résultat vide ne prouve pas une conformité.

## Ajouter le contrôle à GitHub Actions

Ce workflow échoue quand le script trouve un `FAIL`. Il n'appelle aucun modèle et ne demande aucune clé.

```yaml
name: Contrôle de sobriété
on: [pull_request]
permissions:
  contents: read
jobs:
  sobriety:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v4
      - name: Récupérer Green Codex
        run: git clone --depth 1 --branch v1.1.0 https://github.com/Institut-du-Numerique-Responsable/green-codex.git "$RUNNER_TEMP/green-codex"
      - name: Contrôler le projet
        run: python3 "$RUNNER_TEMP/green-codex/green-codex/scripts/check_sobriety.py" --path .
```

`--branch v1.1.0` fixe la version : le résultat ne change pas sans votre accord.

## Activer le hook du bilan

Ce hook optionnel vérifie que le bilan NR contient ses champs. Il demande au plus une correction et ne juge pas la véracité des preuves.

```bash
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py --apply
```

La première commande affiche la configuration. La seconde l'écrit dans `~/.codex/hooks.json`, après une sauvegarde du fichier existant. Ouvrez ensuite `/hooks` dans Codex pour examiner et approuver les deux entrées. Sans votre accord, Codex ne les exécute pas.

## Produire un bilan vérifiable

Pour une automatisation, le script `nr_summary.py` valide un enregistrement de tâche et relance le contrôle statique. Le [guide du bilan](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/closing-summary.md) (en anglais) donne le format JSON, la commande et ses limites.
