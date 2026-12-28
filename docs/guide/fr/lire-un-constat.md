---
ref: read
order: 4
section: users
nav: "Lire un constat"
title: "Lire un constat et un bilan Green Codex"
description: "PASS, FAIL, REVIEW_REQUIRED : le sens de chaque statut, le format d'un constat et le contenu du bilan NR de fin de tâche."
---

Un constat Green Codex associe une règle, un fichier et une ligne à l'un de trois statuts : `PASS`, `FAIL` ou `REVIEW_REQUIRED`. Il propose une action et une façon de la vérifier.

## Un constat, ligne par ligne

```text
REVIEW_REQUIRED SERVICE-EFF-001 at docs/specs/dashboard.md:12
No evidence that users need figures refreshed every 5 seconds.
Action: confirm the need, then update on a server event instead of polling (CODE-EFF-017).
Verification: usage tally on the current page, then request count before and after.
```

| Élément | Sens |
| --- | --- |
| `REVIEW_REQUIRED` | Statut du constat |
| `SERVICE-EFF-001` | Règle évaluée |
| `docs/specs/dashboard.md:12` | Fichier et ligne, ou preuve côté service |
| Deuxième ligne | Ce que Codex a observé |
| `Action` | Le changement proposé |
| `Verification` | La façon de contrôler le résultat |

## Les statuts

| Statut | Sens |
| --- | --- |
| `PASS` | La preuve suffit dans le périmètre annoncé |
| `FAIL` | Codex a trouvé un écart et peut le montrer |
| `REVIEW_REQUIRED` | Il manque une preuve, un test ou une décision |

Une preuve absente n'établit pas une faute. Une règle hors sujet ne reçoit pas `PASS` : Codex l'écarte et, dans un audit complet, explique pourquoi.

## Choisir quoi traiter

1. Lisez les `FAIL` et ouvrez les lignes citées.
2. Pour chaque `REVIEW_REQUIRED`, cherchez la preuve manquante ou décidez qui peut la fournir.
3. Commencez par les parcours les plus utilisés et les changements réversibles.
4. Relancez la vérification indiquée après la correction.

## Le bilan NR

Une tâche qui applique ou évalue une règle s'achève par un bilan court :

| Champ | Contenu |
| --- | --- |
| Action | Ce que Codex a fait, avec les identifiants de règles |
| Intérêt | Le bénéfice pour vos utilisateurs |
| Preuve | Le test ou l'observation qui appuie l'action |
| Limites | Ce qui reste inconnu ou non mesuré |

Une réponse simple n'a pas besoin de bilan.

## Affirmer un gain

Comparez la même tâche avant et après, dans les mêmes conditions. Notez la méthode, la charge et l'incertitude. Le nombre de tokens, la latence ou le coût ne donnent pas une mesure de carbone. Le [protocole de mesure](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/measurement.md) (en anglais) détaille chaque étape.
