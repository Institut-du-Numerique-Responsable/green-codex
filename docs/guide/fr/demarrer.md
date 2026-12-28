---
ref: start
order: 2
section: users
nav: "Bien démarrer"
title: "Installer Green Codex dans Codex"
description: "Copiez le skill Green Codex dans votre dossier personnel, faites une première demande, puis mettez-le à jour ou retirez-le."
---

Pour installer Green Codex, copiez son dossier dans `~/.agents/skills/`. Écrivez ensuite `$green-codex` au début d'une demande pour que Codex applique ses règles de numérique responsable.

## 1. Installer

Il vous faut Git et Codex, sur macOS ou Linux.

```bash
git clone https://github.com/Institut-du-Numerique-Responsable/green-codex.git
cd green-codex
mkdir -p ~/.agents/skills
cp -R green-codex ~/.agents/skills/green-codex
```

Si `~/.agents/skills/green-codex` existe déjà, suivez plutôt la mise à jour ci-dessous.

Vérifiez la copie :

```bash
ls ~/.agents/skills/green-codex/SKILL.md
```

La [démonstration d'installation](https://institut-du-numerique-responsable.github.io/green-codex/#installation-video) dure 50 secondes, sans son, avec sa transcription.

## 2. Faire une première demande

Ouvrez votre projet dans Codex CLI ou dans l'extension IDE, puis écrivez :

```text
$green-codex
Examine cette pull request au regard du numérique responsable. Cite les fichiers,
les preuves et les vérifications qui restent à faire.
```

Codex peut aussi choisir le skill sans que vous le nommiez. Écrire `$green-codex` le charge à coup sûr. Si le skill n'apparaît pas, redémarrez Codex.

## Mettre à jour

Depuis le dossier du dépôt cloné, choisissez un nom de sauvegarde libre :

```bash
git pull
mv ~/.agents/skills/green-codex ~/green-codex-backup
cp -R green-codex ~/.agents/skills/green-codex
```

Reportez vos modifications locales depuis la sauvegarde, puis redémarrez Codex.

## Retirer

1. Si vous avez installé le hook optionnel, désactivez ses deux entrées `nr_hook.py` dans `/hooks`, puis retirez-les de `~/.codex/hooks.json`.
2. Supprimez le dossier `~/.agents/skills/green-codex`.
3. Redémarrez Codex.

## Ensuite

- [Lire un constat](lire-un-constat.md)
- [Recettes](recettes.md) : demandes types, contrôle statique, hook
