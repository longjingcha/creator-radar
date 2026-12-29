<div align="center">

# 🌅 Creator Radar｜把有用信息送到你身边

<p><strong>AI 创作情报雷达 · 汇集国内外公开信息，筛出有来源的创作线索，送到常用通讯工具。</strong></p>

<p><img src="../assets/creator-radar-banner-zh.svg" alt="Creator Radar 中文横幅" width="100%"></p>

<p>语言 / Language: <a href="../../README.md">简体中文</a> · <a href="README.en.md">English</a> · <a href="README.ja.md">日本語</a> · <a href="README.fr.md">Français</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.ko.md">한국어</a></p>

</div>

当前来源包括 B 站、Google News、GDELT、Hacker News、Reddit、Telegram、GitHub 和 RSS / Atom。简报关注 AI 工具、自动化、办公、出海、副业和知识内容；当前生产任务会将结果发送到微信。项目也支持 Markdown、邮件、GitHub Pages 和 Webhook 等可配置出口。

## 工作方式

**收集 → 合并 → 按主题分流 → 评分筛选 → 生成摘要 → 推送。**栏目规则告诉系统哪些内容值得留下、如何评估以及如何组织结果。来源、时间范围、模型和条数则由运行配置决定。采集量不等于入选量，信息不足或未达到门槛的内容不会硬凑进简报。

![Horizon 信息处理流程（中文）](../assets/creator-radar-principle-zh.png)

图中是通用处理架构。具体平台需要有可用的公开接口、授权或适配器；当前 Creator Radar 的实际接入范围见主 README。

## 安装与部署

生产任务在 GitHub Actions 的 Ubuntu runner 上按北京时间每天凌晨 1:07 和早上 8:07 各计划运行一次，不依赖个人电脑开机。AI 服务凭据和微信登录会话通过 GitHub Actions 的安全设置提供，不提交到公开仓库。

Ubuntu 本机运行：准备 Git、Python 3.12 和 `uv`，克隆仓库，执行 `uv sync --locked`；把 `data/config.github.json` 复制为本地 `data/config.json`，在本机私有环境设置 AI 服务凭据；运行 `uv run horizon-wechat login` 登录微信，再运行 `uv run --locked python -m scripts.production run` 试跑。

完整中文说明和工作流程图见[主 README](../../README.md)。
