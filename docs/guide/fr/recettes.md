---
ref: recipes
order: 5
section: users
nav: "Recettes"
title: "Green Codex : demandes types, contrôle en CI et hook"
description: "Des demandes à copier pour une revue ou un audit avec Green Codex, le contrôle statique dans GitHub Actions et le hook qui vérifie le bilan NR."
---

Cette page rassemble les demandes et les commandes Green Codex dont on se sert le plus souvent. Les premières s'adressent à Codex, pour une revue ou un audit. Les autres lancent des scripts sur votre machine ou dans votre intégration continue, sans appeler de modèle d'IA.

## Demandes à Codex

Commencez par `$green-codex`, puis écrivez votre demande comme vous le feriez d'habitude. Ces formulations fonctionnent telles quelles :

| Votre but | Votre demande |
| --- | --- |
| Relire un changement | Examine ce changement. |
| Auditer un service | Audite l'écoconception de ce service. |
| Ajouter une fonction | Ajoute un tableau de bord qui affiche les ventes du jour. |
| Évaluer un agent d'IA | Examine cet agent de support IA au regard de la charte IA responsable. |
| Comparer deux options | Compare ces deux formats d'image pour nos pages. |

Vous obtiendrez de meilleures réponses en ajoutant le besoin, les contraintes et la commande de test. Codex n'aura pas à les deviner, ni à parcourir le projet pour les retrouver.

## Contrôler un projet sans modèle

Le script de contrôle demande Python 3.10 ou plus récent. Lancez-le depuis la racine du projet :

```bash
python3 ~/.agents/skills/green-codex/scripts/check_sobriety.py --path .
```

Il affiche ses constats en clair. Si un autre programme doit les lire, ajoutez `--format json`. Le code de sortie résume le résultat :

| Code de sortie | Sens |
| --- | --- |
| `0` | Aucun `FAIL`. Des `REVIEW_REQUIRED` peuvent rester |
| `1` | Au moins un `FAIL` |
| `2` | Contrôle incomplet, par exemple un chemin absent |

Gardez en tête que ce script cherche trois motifs seulement, décrits dans [Comment ça marche](comment-ca-marche.md#le-contrôle-statique). S'il ne trouve rien, cela ne prouve aucune conformité.

## Ajouter le contrôle à GitHub Actions

Ce workflow relance le même script sur chaque pull request et échoue dès qu'il trouve un `FAIL`. Comme aucun modèle n'intervient, vous n'avez pas de clé d'API à fournir.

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

L'option `--branch v1.1.0` fixe la version utilisée. Sans elle, une nouvelle règle pourrait faire échouer vos pull requests du jour au lendemain ; ainsi, vous décidez du moment où vous changez de version.

## Activer le hook du bilan

Codex peut oublier un champ du [bilan NR](lire-un-constat.md#le-bilan-nr). Ce hook optionnel le vérifie et demande au plus une correction. Il contrôle la présence des champs et ne juge pas si les preuves sont vraies.

```bash
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py
python3 ~/.agents/skills/green-codex/scripts/install_nr_hook.py --apply
```

La première commande vous montre la configuration sans rien modifier. La seconde l'écrit dans `~/.codex/hooks.json`, après avoir sauvegardé le fichier existant. Il reste une étape : ouvrez `/hooks` dans Codex, examinez les deux entrées et approuvez-les. Codex ne les exécute pas sans votre accord.

## Produire un bilan vérifiable

Si vous automatisez des tâches, le script `nr_summary.py` valide un enregistrement de ce qui a été fait et relance le contrôle statique. Vous gardez ainsi une trace que l'on peut vérifier plus tard. Le format JSON, la commande et ses limites sont décrits dans le [guide du bilan](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/closing-summary.md) (en anglais).
