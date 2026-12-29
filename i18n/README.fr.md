<div align="center">

# 🌅 Creator Radar｜Les informations utiles, directement pour vous

<p><strong>Radar de contenu IA · Filtrez les sources publiques et recevez un brief documenté par vos canaux habituels.</strong></p>

<p><img src="../assets/creator-radar-banner-en.svg" alt="Creator Radar banner" width="100%"></p>

<p>Langue / Language: <a href="../../README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.fr.md">Français</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.ko.md">한국어</a></p>

</div>

Les sources configurées comprennent Bilibili, Google News, GDELT, Hacker News, Reddit, Telegram, GitHub et les flux RSS / Atom. La veille porte sur l’IA, l’automatisation, la productivité bureautique, les opportunités internationales, les projets complémentaires et les contenus pédagogiques. La production actuelle envoie le brief chinois sur WeChat. Markdown, e-mail, GitHub Pages et webhooks sont également disponibles selon la configuration.

## Fonctionnement

**Collecter → regrouper → classer par sujet → noter et filtrer → rédiger le brief → envoyer.** Les profils éditoriaux définissent les critères, l’évaluation et la présentation. Les paramètres d’exécution règlent les sources, la période, le modèle et le nombre d’éléments. Tout contenu collecté n’est pas nécessairement publié.

![Flux d'information Horizon : les sources publiques sont filtrées selon les profils avant la création et l'envoi du brief.](../assets/creator-radar-principle-en.png)

Ce schéma présente l’architecture générale. L’accès à chaque plateforme dépend de son API publique, des autorisations et d’un adaptateur disponible. Consultez le README principal en chinois pour connaître les sources et le canal de diffusion actuellement configurés.

## Installation et déploiement

La tâche de production s’exécute sur un runner Ubuntu de GitHub Actions, avec un lancement planifié chaque jour à 1 h 07 et 8 h 07, heure de Pékin. Votre ordinateur n’a pas besoin de rester allumé. Conservez l’identifiant du service d’IA et la session WeChat dans les paramètres sécurisés de GitHub Actions ; ne publiez jamais leurs valeurs dans le dépôt.

Pour Ubuntu, installez Git, Python 3.12 et `uv`, clonez le dépôt puis lancez `uv sync --locked`. Copiez `data/config.github.json` vers un `data/config.json` local ignoré par Git, configurez l’identifiant d’IA dans votre environnement privé, connectez WeChat avec `uv run horizon-wechat login`, puis testez avec `uv run --locked python -m scripts.production run`.

Le [README principal en chinois](../../README.md) contient le guide complet et le schéma du flux.
