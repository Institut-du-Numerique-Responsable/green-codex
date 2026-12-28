---
ref: how
order: 3
section: users
nav: "Comment ça marche"
title: "Comment Green Codex guide OpenAI Codex"
description: "Ce que fait Codex avec Green Codex : cerner la demande, choisir parmi 388 règles, proposer un changement et le prouver. Avec les limites du skill."
---

Green Codex donne à Codex une méthode et un catalogue de 388 règles. Codex cerne d'abord votre demande, choisit les règles qui la concernent, propose un changement, puis montre comment le vérifier. Il fait tout cela en lisant votre projet : à l'exception d'un petit script de contrôle, c'est le modèle qui juge.

## La démarche

1. **Cerner la demande.** Codex distingue une modification ciblée, une revue et un audit complet. Corriger un bouton ne doit pas déclencher l'examen de tout le service.
2. **Choisir les règles.** Il lit les sections liées à vos fichiers et à vos technologies. Charger tout le catalogue à chaque tâche coûterait des tokens pour rien.
3. **Proposer une action.** Chaque règle retenue débouche sur un changement concret, ou confirme que le code actuel convient.
4. **Apporter la preuve.** Chaque règle évaluée reçoit un statut, accompagné de ce qui le justifie et d'une façon de le contrôler.
5. **Préserver le reste.** Une optimisation n'est pas acceptable si elle dégrade la sécurité, l'exactitude, l'accessibilité ou la vie privée.

Quand il s'agit d'un service entier, Codex commence par une question plus large, celle des 3U : ce service est-il utile, utilisé et utilisable ? Du code très rapide au service d'une fonction dont personne ne se sert reste du gaspillage.

## Le catalogue

| Famille | Identifiants | Nombre |
| --- | --- | --- |
| [Règles techniques](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/rules.md) | `SERVICE-*`, `CODE-*`, `WEB-*`, `DB-*`, `LANG-*` et d'autres | 221 |
| [Sobriété des tokens](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/token-sobriety.md) | `NR-TOK-*` | 30 |
| [Usage responsable de Codex](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/usage-practices.md) | `USAGE-CODEX-*` | 15 |
| [Charte IA responsable](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/responsible-ai-charter.md) | `AI-CHARTER-*` | 10 |
| [Charte Numérique Responsable](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/nr-charter.md) | `NR-CHARTER-*` | 5 |
| [Architecture, BP-AIR](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/air-practices.md) | `AIR-*` | 18 |
| [Maturité des parties prenantes](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/stakeholder-maturity.md) | `STAKE-*` | 48 |
| [IA responsable, RIA31](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/ria31.md) | `RIA-*` | 41 |
| Total | | 388 |

Les identifiants sont propres au projet et ne reprennent pas la numérotation officielle des référentiels. Si vous citez un constat dans un document formel, remontez au critère d'origine.

## Le contrôle statique

Le skill contient aussi un script, `check_sobriety.py`, qui n'appelle aucun modèle. Il donne donc la même réponse à chaque passage, ce qui le rend pratique en intégration continue. En contrepartie, il ne connaît que trois motifs :

- une requête SQL qui demande toutes les colonnes (`SELECT *`) ;
- un son ou une vidéo qui démarre automatiquement ;
- une interrogation périodique en JavaScript.

Toutes les autres règles passent par le jugement de Codex, à partir de votre projet et des preuves que vous lui fournissez.

## Les limites

Green Codex ne mesure ni énergie ni carbone, et il ne certifie pas la conformité au RGESN, au RGAA ou au règlement européen sur l'IA. Vous ne le verrez pas non plus déclarer « vert » un langage, un framework ou un hébergeur : l'effet d'une technologie dépend de l'usage qu'on en fait.

Certaines décisions restent les vôtres. Codex peut préparer l'analyse d'un achat, mais il ne choisit pas le fournisseur, ne forme pas les équipes et ne peut pas attester qu'elles ont adopté une pratique.

La page [Référentiels](referentiels.md) détaille les textes sur lesquels s'appuient les règles. Si vous voulez savoir comment le projet vérifie que le skill change vraiment les réponses, lisez [Architecture et évaluations](architecture-et-evaluations.md).
