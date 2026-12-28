---
ref: architecture
order: 12
section: contributors
nav: "Architecture et évaluations"
title: "Architecture de Green Codex et évaluation du skill"
description: "Comment le dépôt Green Codex est organisé, le rôle de chaque script et du hook, et comment comparer les réponses de Codex avant et après un changement."
---

Green Codex se compose de fichiers Markdown que Codex lit, et de quelques scripts Python sans dépendance. Le plus délicat, pour un projet de ce genre, est de savoir si une modification améliore vraiment les réponses du modèle : 37 scénarios d'évaluation servent à les comparer avant et après.

## Le dépôt

| Dossier ou fichier | Contenu |
| --- | --- |
| `green-codex/` | Le skill que l'utilisateur copie |
| `green-codex/SKILL.md` | La démarche que Codex lit en premier |
| `green-codex/references/` | Les règles et les guides, lus par section |
| `green-codex/scripts/` | Le contrôle statique, le bilan, le hook et leurs tests |
| `evals/` | Les scénarios d'évaluation et les réponses archivées |
| `docs/` | Le site, dont ce guide |
| `scripts/` | Les outils du dépôt : site, version, images |

Codex charge `SKILL.md` en entier dès que le skill est appelé, d'où l'intérêt de le garder court. Ce fichier l'aiguille ensuite vers les sections de `references/` utiles à la tâche.

## Les scripts du skill

| Script | Rôle |
| --- | --- |
| `check_sobriety.py` | Cherche trois motifs : SQL, lecture automatique, interrogation périodique |
| `nr_summary.py` | Valide un enregistrement de tâche et produit le bilan NR |
| `nr_hook.py` | Vérifie la structure du bilan dans Codex |
| `install_nr_hook.py` | Ajoute le hook à la configuration de Codex |
| `run_evals.py` | Contrôle des réponses enregistrées |

Tous se contentent de la bibliothèque standard de Python. `nr_summary.py` trouve les identifiants directement dans `references/` ; une règle rédigée au bon format est donc reconnue sans qu'il faille la déclarer ailleurs.

## Le hook

Le hook réagit à deux événements de Codex. Quand vous envoyez une demande (`UserPromptSubmit`), il repère `$green-codex` et rappelle les champs du bilan. Quand Codex a fini de répondre (`Stop`), il cherche ces champs et demande au plus une correction.

Entre les deux, il doit se souvenir du tour en cours. Il conserve pour cela un identifiant dans `~/.codex/green-codex-hook-state`, sans enregistrer ni votre demande ni la réponse.

## Les évaluations

Le fichier `evals/cases.json` contient 37 scénarios. Chacun pose une question à Codex et décrit ce qu'une bonne réponse devrait contenir. Le fait qu'un scénario existe ne prouve pas que Codex y répond bien ; il faut pour cela recueillir de vraies réponses et les faire lire.

Trois niveaux de contrôle se complètent :

- les tests du catalogue vérifient que les scénarios sont bien formés et citent des règles existantes ;
- le niveau `FORMAT` vérifie qu'une réponse contient les identifiants et les termes attendus ;
- le niveau `SEMANTIC` signifie qu'une personne a relu le raisonnement de cette réponse précise.

Pour évaluer un changement :

1. Posez la même question à Codex avec l'ancienne puis la nouvelle version du skill, chaque fois dans une session neuve.
2. Enregistrez les réponses telles quelles, avec le modèle, la date et les réglages.
3. Faites-les relire par quelqu'un d'autre que vous.
4. Lancez `run_evals.py`.

La commande et le format des fichiers sont décrits dans la [procédure complète](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/evals/README.md), en anglais.

## Le site et le wiki

La page d'accueil du site est écrite à la main, dans `docs/index.html` et `docs/en/index.html`. Les pages de ce guide partent du Markdown de `docs/guide/` : `scripts/build_guide.py` les convertit en HTML au moment du déploiement, et `scripts/publish-wiki.py` les copie dans le wiki GitHub. Le HTML généré ne figure donc pas dans le dépôt.

Le workflow `pages.yml` publie le site à chaque modification de `docs/` sur `main`.

## Publier une version

Le numéro écrit dans `VERSION` doit correspondre au tag `vX.Y.Z`. En CI, `scripts/verify-version-release.sh` refuse la publication si les deux diffèrent.
