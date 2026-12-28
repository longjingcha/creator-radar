# 🌅 Creator Radar | Useful signals, delivered to you

**Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

**AI-powered content radar** · Collect updates from configured public platforms in China and worldwide, filter and deduplicate them into a sourced daily briefing, and deliver it through your preferred communication tools so you can discover useful content and ideas worth pursuing.

![Creator Radar: collect public sources, filter what matters, and deliver through your preferred channels.](../assets/creator-radar-banner-en.svg)

The current source setup includes Bilibili, Google News, GDELT, Hacker News, Reddit, Telegram, GitHub, and RSS / Atom feeds. It tracks practical signals around AI tools, automation, office productivity, global opportunities, side projects, and educational content. The production workflow currently sends its Chinese briefing to WeChat. Other configurable outputs include Markdown, email, GitHub Pages, and webhooks.

## How it works

**Collect → merge → route by topic → score and filter → write a briefing → deliver.** Editorial profiles define what to keep, how to assess it, and how to present selected items. Runtime settings control sources, time range, model, and item limit. Collected items do not automatically make the final briefing; weak or irrelevant candidates are filtered out.

![Horizon information pipeline: public sources flow through profile rules and filtering into a briefing and delivery channels.](../assets/creator-radar-principle-en.png)

This diagram shows the general architecture. Access to a specific platform depends on its public API, authorization, and an available adapter. See the main README for this project's currently configured sources and delivery channel.

## Install and deploy

The production workflow runs on GitHub Actions’ Ubuntu runner and is scheduled for 06:00 Beijing time every day. Your personal computer does not need to stay on. Store the AI service credential and WeChat login session in GitHub Actions secure settings; never commit credential values to a public repository.

For local Ubuntu use, install Git, Python 3.12, and `uv`; clone the repository and run `uv sync --locked`. Copy `data/config.github.json` to a private local `data/config.json`, configure your AI credential in your local environment, run `uv run horizon-wechat login`, then test with `uv run --locked python -m scripts.production run`.

The [Chinese main README](../../README.md) has the full guide and workflow diagram.
