---
ref: how
order: 3
section: users
nav: "Comment ça marche"
title: "Comment Green Codex guide Codex vers des services plus sobres"
description: "Démarche, familles de règles, statuts et limites : ce que fait le skill Green Codex et ce qu'il laisse à votre jugement."
---

Green Codex donne à Codex une démarche en cinq étapes : délimiter la demande, choisir les règles utiles, proposer une action, la prouver et préserver la qualité du service.

## La démarche

1. **Délimiter.** Codex cerne la demande : une modification ciblée, une revue ou un audit complet.
2. **Choisir les règles.** Il lit les sections liées à vos fichiers et à vos technologies, sans charger tout le catalogue.
3. **Proposer une action.** Chaque règle retenue mène à un changement concret ou confirme le code actuel.
4. **Prouver.** Chaque règle évaluée reçoit un statut, avec sa preuve et une façon de la vérifier.
5. **Préserver.** Aucune optimisation ne doit réduire la sécurité, l'exactitude, l'accessibilité ou la vie privée.

Pour un service entier, Codex commence par les 3U : utile, utilisé, utilisable. Un code rapide pour une fonction inutile reste du gaspillage.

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

Ces identifiants appartiennent au projet. Ils ne reprennent pas la numérotation officielle des référentiels.

## Le contrôle statique

Le script `check_sobriety.py` cherche trois motifs dans vos fichiers, sans appeler de modèle :

- une projection SQL trop large (`SELECT *`) ;
- la lecture automatique d'un média ;
- une interrogation périodique en JavaScript.

Codex évalue les autres règles en lisant votre projet et vos preuves.

## Ce que Green Codex ne fait pas

- Il ne mesure ni énergie ni carbone.
- Il ne certifie pas la conformité au RGESN, au RGAA ou au règlement européen sur l'IA.
- Il ne qualifie aucun langage, framework ou hébergeur de « vert ».
- Il ne remplace pas les décisions humaines : achat, formation, adoption.

## Aller plus loin

- [Référentiels](referentiels.md)
- [Architecture et évaluations](architecture-et-evaluations.md), pour les contributeurs
