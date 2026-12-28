# 我的 AI 员工 001 号｜查老师并不渣的创作雷达

**语言 / Language:** [简体中文](../../README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [한국어](README.ko.md)

这是面向 B 站 UP 主「查老师并不渣」的每日内容研究助手，服务于想学习 AI 创作、自动化、办公效率和 WorkBuddy 的零基础观众。

每天围绕三类线索整理简报：AI 工具、出海与副业机会；值得学习的知识类视频内容；以及带有采样时间的 B 站视频表现数据。简报帮助创作者发现值得核实和制作的选题，不预测必火内容，也不把视频播放量当作 UP 主涨粉证据。

## 工作原理

信息源先提供候选内容；栏目规则再判断它是否适合频道、价值如何、入选后怎样组织摘要。通过筛选的内容按主题去重和数量限制整理成中文简报，再投递到微信。Profile 是编辑标准，运行配置是来源、时间窗口和数量等参数，运行凭据保存在安全配置中。

## 运行与安装

生产任务在 GitHub Actions 的 Ubuntu runner 上按北京时间每天早上 6 点计划启动，因此不需要个人电脑保持开机。仓库所有者通过 GitHub Actions 的安全设置提供 AI 服务凭据和微信登录会话；不要将真实凭据提交到公开仓库。

在 Ubuntu 本机运行时，准备 Git、Python 3.12 和 `uv`，克隆仓库后执行 `uv sync --locked`。接着复制 `data/config.github.json` 为本地忽略的 `data/config.json`，在本机私有环境中配置 AI 服务凭据，用 `uv run horizon-wechat login` 登录微信，再运行 `uv run --locked python -m scripts.production run` 试跑。

返回[中文主 README](../../README.md)查看完整配置说明和中文流程图。
