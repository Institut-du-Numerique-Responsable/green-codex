---
ref: home
order: 1
section: users
nav: "Accueil"
title: "Guide de Green Codex, l'écoconception avec OpenAI Codex"
description: "Le guide de Green Codex, le skill de l'INR qui aide OpenAI Codex à concevoir des logiciels plus sobres : installation, revues, règles et contribution."
---

Green Codex est un skill pour OpenAI Codex, c'est-à-dire un dossier d'instructions que Codex consulte quand la tâche s'y prête. Il l'aide à tenir compte du numérique responsable quand il conçoit, écrit ou relit un logiciel : ressources consommées, accessibilité, utilité réelle de ce qu'on lui demande. L'Institut du Numérique Responsable (INR) le maintient.

Concrètement, quand vous demandez un tableau de bord qui se rafraîchit toutes les cinq secondes, Codex sait l'écrire. Avec Green Codex, il cherche aussi si quelqu'un a besoin de chiffres aussi frais, vous propose une solution plus légère si ce n'est pas établi, et vous dit comment vérifier le résultat.

## Utiliser Green Codex

L'installation consiste à copier un dossier, et la page [Bien démarrer](demarrer.md) vous mène jusqu'à une première demande. Si vous préférez savoir d'abord à quoi vous attendre, [Comment ça marche](comment-ca-marche.md) décrit la démarche que suit Codex et ses limites.

Codex rend ses observations sous une forme précise, avec un statut et une preuve. [Lire un constat](lire-un-constat.md) explique comment les interpréter et par quoi commencer. Une fois à l'aise, vous trouverez dans les [recettes](recettes.md) des demandes types, un contrôle qui fonctionne sans modèle d'IA et de quoi l'ajouter à GitHub Actions.

Le reste se lit selon vos questions :

- les règles prévues pour votre [langage ou votre framework](langages.md) ;
- le rôle du RGESN, du GR491, d'Opquast, du RGAA et des chartes de l'INR parmi les [référentiels](referentiels.md) ;
- les moyens de réduire les [tokens que Codex consomme](sobriete-des-tokens.md) ;
- les [questions fréquentes](questions-frequentes.md), quand quelque chose ne fonctionne pas.

## Contribuer au projet

Une correction, une traduction ou le signalement d'un constat injustifié sont les bienvenus. La page [Contribuer](contribuer.md) décrit les étapes, [Écrire une règle](ecrire-une-regle.md) détaille l'ajout d'une règle au catalogue, et [Architecture et évaluations](architecture-et-evaluations.md) présente les scripts, le site et la façon dont nous évaluons les réponses de Codex.

## Documentation de référence

Le [README en français](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/README.fr.md) présente l'ensemble du projet. Pour voir exactement ce que Codex lit, ouvrez les [instructions du skill](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/green-codex/SKILL.md), rédigées en anglais. Le [journal des modifications](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/CHANGELOG.md), en anglais lui aussi, liste ce qui change à chaque version.
