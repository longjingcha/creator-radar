# Mon employé IA n° 001｜Le radar créatif de « 查老师并不渣 »

**Langue / Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

Un assistant de veille éditoriale quotidienne pour le créateur Bilibili « 查老师并不渣 ». Il rassemble des pistes utiles aux débutants en création avec l’IA, automatisation, bureautique et WorkBuddy.

Le brief couvre trois sujets : les outils d’IA, les activités à l’international et les projets complémentaires ; les vidéos éducatives dont la pédagogie mérite d’être étudiée ; et des observations de vidéos Bilibili avec leur heure de collecte. Il aide à repérer des sujets à vérifier et à traiter. Il ne promet pas le succès viral et ne confond pas les vues d’une vidéo avec la croissance des abonnés d’un créateur.

## Fonctionnement

Le système collecte des contenus candidats, puis les évalue selon les règles éditoriales du projet. Les contenus retenus sont dédupliqués et limités en nombre avant d’être résumés en chinois et envoyés sur WeChat. Les profils décrivent les critères de sélection et la rédaction ; la configuration définit les sources et les paramètres d’exécution. Les identifiants restent dans des paramètres sécurisés.

## Installation et exécution

La tâche de production fonctionne sur un runner Ubuntu de GitHub Actions et est programmée chaque jour à 6 h, heure de Pékin. Un ordinateur personnel n’a pas besoin de rester allumé. Gardez les identifiants du service d’IA et la session WeChat dans les paramètres secrets de GitHub Actions, jamais dans les fichiers publics du dépôt.

Pour exécuter le projet sur Ubuntu, installez Git, Python 3.12 et `uv`, clonez le dépôt puis lancez `uv sync --locked`. Copiez `data/config.github.json` vers `data/config.json` pour créer votre configuration locale, définissez vos identifiants d’IA dans l’environnement privé, puis connectez WeChat avec `uv run horizon-wechat login`. Lancez enfin `uv run --locked python -m scripts.production run`.

Consultez le [README chinois](../../README.md) pour le guide complet et son schéma explicatif en chinois.
