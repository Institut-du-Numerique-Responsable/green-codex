---
ref: architecture
order: 12
section: contributors
nav: "Architecture et évaluations"
title: "Architecture et évaluations de Green Codex"
description: "Organisation du dépôt, scripts Python, hook, site et évaluations comportementales de Green Codex, pour les contributeurs."
---

Green Codex est un skill en Markdown, accompagné de scripts Python sans dépendance. Des scénarios d'évaluation servent à comparer les réponses de Codex avant et après un changement.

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

## Les scripts du skill

| Script | Rôle |
| --- | --- |
| `check_sobriety.py` | Cherche trois motifs : SQL, lecture automatique, interrogation périodique |
| `nr_summary.py` | Valide un enregistrement de tâche et produit le bilan NR |
| `nr_hook.py` | Vérifie la structure du bilan dans Codex |
| `install_nr_hook.py` | Ajoute le hook à la configuration de Codex |
| `run_evals.py` | Contrôle des réponses enregistrées |

Ils n'utilisent que la bibliothèque standard de Python. `nr_summary.py` lit les identifiants dans `references/` : une règle bien rédigée devient reconnue sans autre déclaration.

## Le hook

| Événement | Effet |
| --- | --- |
| `UserPromptSubmit` | Repère `$green-codex` et rappelle les champs du bilan |
| `Stop` | Cherche ces champs dans la réponse et demande au plus une correction |

Le hook conserve un identifiant de tour dans `~/.codex/green-codex-hook-state`. Il n'enregistre ni votre demande ni la réponse.

## Les évaluations

Le catalogue `evals/cases.json` contient 37 scénarios. Un scénario pose une question à Codex et décrit ce qu'une bonne réponse contient. Sa présence ne prouve pas que Codex y répond bien.

| Niveau | Ce qu'il montre |
| --- | --- |
| Tests du catalogue | Les scénarios sont bien formés et citent des règles existantes |
| `FORMAT` | La réponse contient les identifiants et termes attendus |
| `SEMANTIC` | Une personne a relu le raisonnement de cette réponse précise |

Pour évaluer un changement :

1. Posez la même question à Codex avec l'ancienne et la nouvelle version du skill, dans une session neuve.
2. Enregistrez les réponses réelles, le modèle, la date et les réglages.
3. Faites relire les réponses par une autre personne.
4. Lancez `run_evals.py`.

La [procédure complète](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/evals/README.md) (en anglais) donne la commande et le format des fichiers.

## Le site et le wiki

| Source | Résultat |
| --- | --- |
| `docs/index.html`, `docs/en/index.html` | Page d'accueil, écrite à la main |
| `docs/guide/*/*.md` | Pages HTML de ce guide, produites par `scripts/build_guide.py` au déploiement |
| `docs/guide/*/*.md` | Wiki GitHub, copié par `scripts/publish-wiki.py` |

Le workflow `pages.yml` publie le site à chaque modification de `docs/` sur `main`. Le dépôt ne contient pas les pages HTML du guide.

## Publier une version

`VERSION` doit correspondre au tag `vX.Y.Z`. `scripts/verify-version-release.sh` le vérifie en CI.
