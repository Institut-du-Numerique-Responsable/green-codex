# Présentation du site Green Codex

La page statique reprend l’identité institutionnelle de l’INR : en-tête blanc,
logo local, bleu profond et turquoise, accès par besoin et navigation en français.
Le contenu présente le skill, son installation et sa mise à jour, le catalogue par
famille, les référentiels, les limites des vérifications, les questions fréquentes,
les nouveautés de la version et les licences. L’exemple de l’en-tête montre un bilan NR
au format réel, signalé comme exemple. Les ancres historiques sont conservées.

## Choix visuels

- Bleu `#0d3280` pour les titres et actions, également présent sur le site Green Claude.
- Turquoise `#006b80` en rappel du logo INR ; blanc et fond `#f0f5f9` pour séparer les sections.
- Typographie système Segoe UI / Arial, sans téléchargement de police.
- Largeur maximale de 1 160 px, colonnes adaptées sous 900 px et 680 px.
- Accès rapides, liens explicites, lien d’évitement et focus visible. Aucun menu ne dépend de JavaScript.

`styles.css` porte la présentation. `index.html` contient le contenu et les métadonnées.

## Langues

La page française reste à la racine et sert de version par défaut (`x-default`).
La traduction anglaise se trouve dans `en/index.html` et partage la feuille de style,
les images et la vidéo par des chemins relatifs. Chaque page signale l’autre avec
`hreflang` et propose un lien de bascule dans la barre institutionnelle. Le texte
affiché dans la vidéo reste en français ; la transcription anglaise le remplace.
Toute modification de contenu doit être reportée dans les deux pages. La page française
renvoie au guide d'installation de `README.fr.md`, la page anglaise à celui de `README.md`.
Le manifeste, le favicon et l’image de partage reprennent la langue et les couleurs.
Le logo INR provient du fichier fourni dans l’espace de travail INR
`logos/Logo INR/inr-logo.webp`, conservé sans modification (360 × 114 pixels, 5 550 octets).
Il identifie l’institution ; les licences de code ne confèrent aucun droit sur sa marque.

## Références et vérification

[Site INR](https://institutnr.org/) pour les accès par besoin et l’organisation des ressources.
[Green Claude](https://institut-du-numerique-responsable.github.io/green-claude/)
pour la cohérence de palette entre outils de l’INR. Cette adaptation ne prétend pas
reproduire à l’identique une charte graphique officielle.

Les contrôles locaux portent sur HTML5, la syntaxe CSS, les liens internes, les
identifiants uniques, les dimensions des images, le manifeste et les contrastes
principaux (au moins 4,5:1 pour les textes contrôlés). La page ne charge aucun
JavaScript, aucune police distante et aucun outil de suivi.

Le navigateur de contrôle était indisponible pendant cette modification. Le rendu
à 360, 768 et 1 440 pixels, le zoom à 200 % et le parcours clavier restent à vérifier
visuellement. Les contrôles structurels ne constituent pas un audit RGAA.
