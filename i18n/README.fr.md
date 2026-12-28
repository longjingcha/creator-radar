# 🌅 Creator Radar｜Les informations utiles, directement pour vous

**Langue / Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

**Radar de contenu assisté par l’IA** · Collectez les nouveautés de plateformes publiques configurées en Chine et à l’international, filtrez les doublons et recevez un brief quotidien avec ses sources via vos outils de communication habituels pour repérer des contenus utiles et de nouvelles idées à explorer.

![Creator Radar — collect, filter, and deliver.](../assets/creator-radar-banner-en.svg)

Les sources configurées comprennent Bilibili, Google News, GDELT, Hacker News, Reddit, Telegram, GitHub et les flux RSS / Atom. La veille porte sur l’IA, l’automatisation, la productivité bureautique, les opportunités internationales, les projets complémentaires et les contenus pédagogiques. La production actuelle envoie le brief chinois sur WeChat. Markdown, e-mail, GitHub Pages et webhooks sont également disponibles selon la configuration.

## Fonctionnement

**Collecter → regrouper → classer par sujet → noter et filtrer → rédiger le brief → envoyer.** Les profils éditoriaux définissent les critères, l’évaluation et la présentation. Les paramètres d’exécution règlent les sources, la période, le modèle et le nombre d’éléments. Tout contenu collecté n’est pas nécessairement publié.

![Flux d'information Horizon : les sources publiques sont filtrées selon les profils avant la création et l'envoi du brief.](../assets/creator-radar-principle-en.png)

Ce schéma présente l’architecture générale. L’accès à chaque plateforme dépend de son API publique, des autorisations et d’un adaptateur disponible. Consultez le README principal en chinois pour connaître les sources et le canal de diffusion actuellement configurés.

## Installation et déploiement

La tâche de production s’exécute sur un runner Ubuntu de GitHub Actions, avec un lancement planifié chaque jour à 6 h, heure de Pékin. Votre ordinateur n’a pas besoin de rester allumé. Conservez l’identifiant du service d’IA et la session WeChat dans les paramètres sécurisés de GitHub Actions ; ne publiez jamais leurs valeurs dans le dépôt.

Pour Ubuntu, installez Git, Python 3.12 et `uv`, clonez le dépôt puis lancez `uv sync --locked`. Copiez `data/config.github.json` vers un `data/config.json` local ignoré par Git, configurez l’identifiant d’IA dans votre environnement privé, connectez WeChat avec `uv run horizon-wechat login`, puis testez avec `uv run --locked python -m scripts.production run`.

Le [README principal en chinois](../../README.md) contient le guide complet et le schéma du flux.
