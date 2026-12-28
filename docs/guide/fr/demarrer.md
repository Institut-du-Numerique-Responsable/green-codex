---
ref: start
order: 2
section: users
nav: "Bien démarrer"
title: "Installer Green Codex dans OpenAI Codex"
description: "Copiez le skill Green Codex dans votre dossier personnel, faites relire une pull request, puis apprenez à le mettre à jour ou à le retirer proprement."
---

Installer Green Codex revient à copier un dossier dans `~/.agents/skills/`, où Codex cherche vos skills personnels. Il devient alors disponible dans tous vos projets. Il suffit ensuite d'écrire `$green-codex` au début d'une demande pour que Codex applique les règles de numérique responsable à la tâche.

## 1. Installer

Vous avez besoin de Git et de Codex, sur macOS ou Linux. Si le dossier `~/.agents/skills/green-codex` existe déjà chez vous, passez directement à la [mise à jour](#mettre-à-jour) : une nouvelle copie se retrouverait à l'intérieur de l'ancienne.

```bash
git clone https://github.com/Institut-du-Numerique-Responsable/green-codex.git
cd green-codex
mkdir -p ~/.agents/skills
cp -R green-codex ~/.agents/skills/green-codex
```

Pour vérifier que la copie est au bon endroit, cette commande doit afficher le chemin du fichier :

```bash
ls ~/.agents/skills/green-codex/SKILL.md
```

Vous pouvez aussi suivre la [démonstration d'installation](https://institut-du-numerique-responsable.github.io/green-codex/#installation-video). Elle dure 50 secondes, sans son, et sa transcription l'accompagne.

## 2. Faire une première demande

Ouvrez votre projet dans Codex CLI ou dans l'extension de votre éditeur. Une pull request en cours fait un bon premier essai, parce que vous connaissez déjà le code et pouvez juger la réponse :

```text
$green-codex
Examine cette pull request au regard du numérique responsable. Cite les fichiers,
les preuves et les vérifications qui restent à faire.
```

Codex peut aussi choisir le skill de lui-même, d'après le sujet de votre demande. Il ne le fera pas à tous les coups ; écrire `$green-codex` lève le doute. Si le skill n'apparaît pas, redémarrez Codex.

La réponse contient des constats avec un statut, `PASS`, `FAIL` ou `REVIEW_REQUIRED`. La page [Lire un constat](lire-un-constat.md) explique ce qu'ils veulent dire.

## Mettre à jour

La mise à jour remplace le dossier installé. Si vous avez modifié le skill, vos changements restent dans la sauvegarde créée par la deuxième commande. Lancez ces commandes depuis le dépôt cloné, en choisissant un nom de sauvegarde qui n'existe pas encore :

```bash
git pull
mv ~/.agents/skills/green-codex ~/green-codex-backup
cp -R green-codex ~/.agents/skills/green-codex
```

Reportez vos modifications depuis la sauvegarde si vous en aviez, puis redémarrez Codex.

## Retirer

Le skill ne laisse rien ailleurs que dans son dossier, sauf si vous avez activé le hook optionnel. Dans ce cas, commencez par lui, sinon Codex chercherait à lancer un script disparu.

1. Si vous avez installé le hook, désactivez ses deux entrées `nr_hook.py` dans `/hooks`, puis retirez-les de `~/.codex/hooks.json`.
2. Supprimez le dossier `~/.agents/skills/green-codex`.
3. Redémarrez Codex.
