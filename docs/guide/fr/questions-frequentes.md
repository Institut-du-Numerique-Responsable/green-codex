---
ref: faq
order: 9
section: users
nav: "Questions fréquentes"
title: "Questions fréquentes sur Green Codex"
description: "Skill introuvable, hook inactif, contrôle statique, conformité, confidentialité et licence : les réponses sur Green Codex."
---

Cette page répond aux questions courantes sur Green Codex : skill introuvable, règles non appliquées, hook muet, confidentialité, carbone et conformité au RGESN.

## Pourquoi Codex ne trouve-t-il pas le skill ?

Vérifiez que `~/.agents/skills/green-codex/SKILL.md` existe, puis redémarrez Codex. Le dossier copié doit contenir `SKILL.md` à sa racine.

## Pourquoi Codex n'applique-t-il pas les règles ?

Codex choisit le skill d'après votre demande. Écrivez `$green-codex` pour le charger à coup sûr.

## Pourquoi le hook ne réagit-il pas ?

Ouvrez `/hooks` dans Codex et approuvez les deux entrées. Le hook agit après un appel à `$green-codex` ou sur une réponse qui contient un titre `Bilan NR`.

## Que faire si le contrôle statique signale du code correct ?

Le script cherche des motifs et ne connaît pas votre contexte. Un `REVIEW_REQUIRED` vous demande de juger. Pour un `FAIL` injustifié, [ouvrez une issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) avec un exemple minimal.

## Mon projet est-il conforme au RGESN si le contrôle ne trouve rien ?

Vous ne pouvez pas le conclure. Le script contrôle trois motifs, et le RGESN porte aussi sur vos besoins, vos contenus et votre hébergement.

## Green Codex mesure-t-il le carbone ?

Non. Sans mesure comparable, le gain reste inconnu.

## Les scripts envoient-ils mon code quelque part ?

Non. Le contrôle statique, le bilan et le hook tournent sur votre machine, sans appel réseau. Codex transmet votre code au service d'OpenAI, comme dans toute session.

## Que charge le skill dans le contexte ?

`SKILL.md`, soit environ 11 Ko. Codex lit ensuite les sections de référence utiles à la tâche.

## Puis-je l'utiliser pour des clients ?

Oui, selon la licence de chaque partie :

| Contenu | Licence |
| --- | --- |
| Code et scripts | Apache-2.0 |
| Documentation et règles | CC BY 4.0 |
| Adaptations BP-AIR, maturité et RIA31 | CC BY-SA 4.0 |
| Règles de tokens adaptées de Caveman | Apache-2.0 |

Conservez les attributions. Le fichier [LICENSE](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/LICENSE) précise le périmètre.

## Existe-t-il une version pour un autre assistant ?

L'INR maintient [Green Claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) pour Claude Code et [Green Vibe](https://github.com/Institut-du-Numerique-Responsable/green-vibe) pour Mistral Vibe.

## Où poser une autre question ?

- [Ouvrez une issue](https://github.com/Institut-du-Numerique-Responsable/green-codex/issues/new/choose) pour une question, un bug ou une idée.
- Pour une faille de sécurité, suivez la [politique de sécurité](https://github.com/Institut-du-Numerique-Responsable/green-codex/blob/main/SECURITY.md), sans issue publique.
