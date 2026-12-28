---
ref: read
order: 4
section: users
nav: "Lire un constat"
title: "Lire un constat Green Codex et décider quoi faire"
description: "Que veulent dire PASS, FAIL et REVIEW_REQUIRED dans une revue Green Codex, par quel constat commencer et comment lire le bilan NR en fin de tâche."
---

Un constat Green Codex relie une règle à un endroit précis du projet et lui donne un statut : `PASS`, `FAIL` ou `REVIEW_REQUIRED`. Codex y ajoute ce qu'il a observé, le changement qu'il propose et la façon de le vérifier, pour que vous puissiez contester sa conclusion autant que la suivre.

## Un exemple commenté

```text
REVIEW_REQUIRED SERVICE-EFF-001 at docs/specs/dashboard.md:12
No evidence that users need figures refreshed every 5 seconds.
Action: confirm the need, then update on a server event instead of polling (CODE-EFF-017).
Verification: usage tally on the current page, then request count before and after.
```

| Élément | Sens |
| --- | --- |
| `REVIEW_REQUIRED` | Le statut du constat |
| `SERVICE-EFF-001` | La règle évaluée |
| `docs/specs/dashboard.md:12` | Le fichier et la ligne, ou une preuve côté service |
| Deuxième ligne | Ce que Codex a observé |
| `Action` | Le changement proposé |
| `Verification` | La façon de contrôler le résultat |

Ici, Codex a lu dans une spécification que les chiffres se rafraîchissent toutes les cinq secondes. Rien n'indique que les utilisateurs en ont besoin, mais rien ne prouve le contraire : il vous renvoie donc la question.

## Ce que disent les statuts

- `PASS` : la preuve suffit, dans le périmètre que Codex annonce.
- `FAIL` : Codex a trouvé un écart et peut vous le montrer.
- `REVIEW_REQUIRED` : il manque une preuve, un test ou une décision.

Une preuve absente n'établit pas une faute : avec `REVIEW_REQUIRED`, Codex signale un point qu'il ne peut pas trancher seul. Quant à une règle sans rapport avec votre projet, elle ne reçoit pas `PASS`, ce qui embellirait le résultat. Codex l'écarte et, dans un audit complet, explique pourquoi.

## Par quoi commencer

Les `FAIL` d'abord : ouvrez les lignes citées et assurez-vous que le problème est réel. Pour les `REVIEW_REQUIRED`, demandez-vous qui détient l'information manquante. C'est parfois dans vos statistiques d'usage, parfois auprès de la personne qui a demandé la fonction.

Si la liste est longue, donnez la priorité aux parcours les plus empruntés et aux changements faciles à annuler. Une fois la correction faite, relancez la vérification indiquée dans le constat.

## Le bilan NR

NR signifie « numérique responsable ». Quand une tâche a appliqué ou évalué au moins une règle, Codex conclut par un court bilan, ce qui permet à un collègue de comprendre ce qui a été fait sans relire toute la conversation.

| Champ | Contenu |
| --- | --- |
| Action | Ce que Codex a fait, avec les identifiants de règles |
| Intérêt | Le bénéfice pour vos utilisateurs |
| Preuve | Le test ou l'observation qui appuie l'action |
| Limites | Ce qui reste inconnu ou non mesuré |

Une réponse simple n'a pas besoin de bilan.

## Avant d'annoncer un gain

Un constat corrigé ne dit pas combien vous avez économisé. Pour l'affirmer, comparez la même tâche avant et après, dans les mêmes conditions, en notant la méthode, la charge et l'incertitude. Méfiez-vous aussi des raccourcis : un nombre de tokens, une latence ou une facture ne donnent pas une mesure de carbone. Le [protocole de mesure](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/references/measurement.md) (en anglais) détaille chaque étape.
