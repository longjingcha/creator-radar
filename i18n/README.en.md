# My AI Employee No. 001 | Creator Radar for 查老师并不渣

**Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

A daily content research assistant for Bilibili creator **查老师并不渣**, focused on practical AI creation, automation, office productivity, and WorkBuddy for beginners.

Each briefing covers three areas: AI tools and international or side-project opportunities; educational videos worth studying for their practical teaching; and Bilibili video observations with collection timestamps. It helps surface ideas to verify and develop. It does not promise viral success or treat video views as proof of creator follower growth.

## How it works

The radar collects candidate items from configured sources, checks them against the channel’s editorial rules, filters and deduplicates them, and prepares a Chinese briefing for WeChat. A **profile** defines what is relevant, how to assess it, and how to write up selected items. Runtime configuration defines sources and collection settings. Credentials belong in private secret settings, never in public code.

## Install and run

The production workflow runs on a GitHub Actions Ubuntu runner and is scheduled for 06:00 Beijing time each day. Your computer does not need to stay on. Store AI service credentials and the WeChat login session in GitHub Actions’ secure settings.

For a local Ubuntu run, install Git, Python 3.12, and `uv`, then clone this repository and run `uv sync --locked`. Copy `data/config.github.json` to the ignored local file `data/config.json`, set your AI credential in your private environment, and sign in to WeChat with `uv run horizon-wechat login`. Test the pipeline with `uv run --locked python -m scripts.production run`.

See the [Chinese README](../../README.md) for the full setup guide and a Chinese pipeline diagram.
