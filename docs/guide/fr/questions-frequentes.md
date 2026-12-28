---
ref: faq
order: 9
section: users
nav: "Questions fréquentes"
title: "Questions fréquentes sur Green Codex"
description: "Skill introuvable, hook muet, faux positif, confidentialité du code, conformité au RGESN, licence : les réponses aux questions sur Green Codex."
---

Vous trouverez ici les réponses aux questions qui reviennent sur Green Codex, le skill d'écoconception de l'INR pour OpenAI Codex. Les premières concernent les pannes les plus courantes ; les suivantes portent sur ce que l'outil prouve, sur la confidentialité de votre code et sur les licences.

## Pourquoi Codex ne trouve-t-il pas le skill ?

Le plus souvent, le dossier n'est pas au bon endroit. Le fichier `~/.agents/skills/green-codex/SKILL.md` doit exister à ce chemin exact ; s'il se trouve un niveau plus bas, la copie s'est faite dans un dossier déjà présent. Corrigez l'emplacement, puis redémarrez Codex.

## Pourquoi Codex n'applique-t-il pas les règles ?

Parce qu'il choisit lui-même ses skills d'après votre demande, et qu'une demande qui ne parle ni de performance ni d'écoconception peut ne pas l'y faire penser. Écrivez `$green-codex` au début pour le charger à coup sûr.

## Pourquoi le hook ne réagit-il pas ?

Il attend sans doute votre approbation. Ouvrez `/hooks` dans Codex et approuvez les deux entrées. Notez aussi qu'il n'intervient que dans deux cas : après un appel à `$green-codex`, ou quand la réponse contient un titre `Bilan NR`.

## Que faire si le contrôle statique signale du code correct ?

Regardez d'abord le statut. Le script cherche des motifs sans connaître votre contexte, et un `REVIEW_REQUIRED` vous demande justement de trancher : si le code convient, vous n'avez rien à changer. Un `FAIL` injustifié est en revanche un défaut du script. [Ouvrez une issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) avec un exemple minimal pour que nous puissions le corriger.

## Mon projet est-il conforme au RGESN si le contrôle ne trouve rien ?

Rien ne permet de l'affirmer. Le script vérifie trois motifs dans le code, alors que le RGESN porte aussi sur vos besoins, vos contenus et votre hébergement.

## Green Codex mesure-t-il le carbone ?

Non. Il peut vous aider à supprimer un travail inutile, mais sans mesure comparable avant et après, le gain reste inconnu.

## Les scripts envoient-ils mon code quelque part ?

Non, le contrôle statique, le bilan et le hook tournent sur votre machine et ne font aucun appel réseau. Codex, lui, transmet votre code au service d'OpenAI, avec ou sans Green Codex.

## Que charge le skill dans le contexte ?

Codex lit d'abord `SKILL.md`, qui pèse environ 11 Ko. Il ouvre ensuite les sections de référence dont la tâche a besoin, sans charger tout le catalogue.

## Puis-je l'utiliser pour des clients ?

Oui, à condition de conserver les attributions. Chaque partie du projet a sa licence, et le fichier [LICENSE](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/LICENSE) en précise le périmètre :

| Contenu | Licence |
| --- | --- |
| Code et scripts | Apache-2.0 |
| Documentation et règles | CC BY 4.0 |
| Adaptations BP-AIR, maturité et RIA31 | CC BY-SA 4.0 |
| Règles de tokens adaptées de Caveman | Apache-2.0 |

## Existe-t-il une version pour un autre assistant ?

Oui. L'INR maintient [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) pour Claude Code et [Green Vibe](https://github.com/Institut-du-Numerique-Responsable/green-vibe) pour Mistral Vibe.

## Où poser une autre question ?

Sur GitHub, en [ouvrant une issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose), que ce soit pour une question, un bug ou une idée. Faites une exception pour les failles de sécurité : n'en parlez pas publiquement et suivez la [politique de sécurité](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md).
