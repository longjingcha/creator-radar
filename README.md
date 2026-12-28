# 我的 AI 员工 001 号｜查老师并不渣的创作雷达

> 把散落在全网的 AI、自动化、办公和创作者信号，整理成每天能判断、能验证、能拿来做内容的简报。

我是 B 站 UP 主「查老师并不渣」，面向刚入门的小白，分享 AI 创作、办公自动化与 WorkBuddy。这个项目是我的第一位 AI 内容研究员：每天替我收集值得留意的线索，按频道定位做筛选，再把出处、判断依据和可延伸的选题方向送到微信。

它不会替我决定“什么一定会火”，也不会把播放量猜成涨粉速度。它负责把值得我进一步核实和创作的材料摆到桌面上；选题与表达，最后仍由创作者把关。

## 每天交付什么

每期围绕三件事，面向零基础观众和实际创作场景：

1. **国内机会与对比**：观察 AI 工具、出海与副业案例，说明适合谁、启动成本或门槛、信息依据和主要风险。
2. **B 站优质内容观察**：从公开作品中看实操步骤、论据是否清楚、讲解结构和公开互动反馈，提炼可学习的内容方法。也会关注秋芝、鱼皮、花叔 v、林粒粒呀、技术爬爬虾等参考创作者的公开内容。
3. **增长中的视频线索**：记录视频标题、作者、发布时间以及采集到的播放和互动数据。B 站榜单或单条视频播放变化不等于 UP 主涨粉；只有拿到可比较的账号粉丝历史快照，才谈涨粉速度。

最后会把内容压成适合微信阅读的中文简报。配置的单期上限是 20 条，实际条数由当天采集结果和筛选阈值共同决定，不保证每天凑满条数。

## 它是怎么工作的

可以把它想成一条有编辑标准的内容流水线：

```mermaid
flowchart LR
    A[信息源<br/>新闻 · 社区 · RSS · B站] --> B[采集与合并<br/>抓取近24小时内容 · 合并重复链接]
    B --> C[分到选题栏目<br/>AI 创作雷达 / 科技等]
    C --> D[分析与筛选<br/>频道匹配 · 价值评分 · 阈值 · 去重]
    D --> E[补充与组织<br/>按栏目提示词生成摘要和判断]
    E --> F[生成中文简报<br/>最多20条]
    F --> G[微信推送]
    C -. 栏目标准 .-> H[Profile 编辑规则]
    H -. 判断标准与写作结构 .-> D
    H -. 判断标准与写作结构 .-> E
    I[运行配置<br/>来源 · 时间窗 · 模型 · 阈值 · 条数] -. 参数 .-> B
    I -. 参数 .-> D
    I -. 参数 .-> F
```

**用中文拆开讲：**

- **信息源**是雷达的耳朵：从 RSS、新闻与社区等已配置来源收集候选内容。当前频道配置也读取 B 站热门视频；来源是否有内容、能否访问，会影响当天收到什么。
- **采集与合并**把时间窗内的线索放进同一批候选，并处理重复项。采到了，只说明“看见了”，还不代表它会进简报。
- **Profile（栏目规则）**像编辑部的选题标准，回答三件事：这条内容和频道是否有关？按什么标准评价？入选后要写哪些信息？`profiles/ai-creator/` 负责 AI 创作者方向的匹配、分析和成稿要求。
- **分析与筛选**按栏目规则判断相关性和价值，再应用分数门槛、主题去重和总条数上限。因此，“采集 44 条、最后没有入选”是可能的：候选并没有消失，而是没有通过当前标准；也可能是某个来源当天没有返回有效内容。
- **补充与成稿**只对留下的条目组织摘要与背景。需要额外查证的内容，要看相应栏目是否启用了补充工具；不能把未查到的细节写成事实。
- **投递**把简报送到微信，同时在 GitHub Actions 的运行产物中留存本次报告。密钥与微信会话用于运行，不应写入 README、代码或公开日志。

**三种配置各管一段：**`profiles/ai-creator/` 写“怎样选、怎样判断、怎样表达”；`data/config.github.json` 写“从哪里收、用什么模型、时间范围和数量上限”；GitHub Actions Secrets 放 API 密钥与微信会话。规则、参数和凭据分开管理，换选题标准不用把密钥写进代码。

## 运行方式

这个仓库的生产任务跑在 GitHub 提供的 Ubuntu runner 上，不依赖个人电脑开机。工作流计划在**北京时间每天 06:00**启动；GitHub Actions 的排队可能让实际启动晚一些。

在仓库 **Settings → Secrets and variables → Actions** 中配置：

| 类型 | 名称 | 用途 |
| --- | --- | --- |
| Repository secret | `AI_API_KEY` | 调用已配置的 AI 服务 |
| Repository secret | `WECHAT_SESSION_JSON` | 让工作流使用已登录的微信会话 |
| Actions variable | `HORIZON_ENABLED` | 设为 `true` 后启用每日定时运行 |

这三个值只填在 GitHub 对应的 Secrets/Variables 表单里。不要把真实值贴到 README、提交记录、Issue 或 Actions 命令行；示例和日志也只保留变量名。公开仓库的代码与 Actions 日志可能被任何人查看。

## 安装与试跑

### Ubuntu / 本机手动运行

准备 Git、Python 3.12 和 [`uv`](https://docs.astral.sh/uv/)，然后：

```bash
git clone https://github.com/longjingcha/creator-radar.git
cd creator-radar
uv sync --locked
```

本地登录工具会读取 `data/config.json`。生产模板已经在仓库中，可以先复制为本机配置：

```bash
cp data/config.github.json data/config.json
```

把 `AI_API_KEY` 设为当前终端或本机私有 `.env` 文件中的环境变量；本地微信首次使用时运行登录命令并按提示扫码：

```bash
uv run horizon-wechat login
uv run horizon-wechat status --refresh
uv run horizon-wechat test --lang zh
```

二维码登录后按提示给微信机器人发一条消息，再检查 `status`。登录会话保存在 `data/wechat_session.json`，此文件已加入 `.gitignore`，不要取消忽略或提交它。微信测试确认送达后，才试跑完整简报：

```bash
uv run --locked python -m scripts.production run
```

### GitHub Actions 定时推送

本仓库已经包含 `.github/workflows/daily-summary.yml`。初次部署或在新仓库启用时：

1. 将上表中的两个 secret 和一个 variable 配置到 **Settings → Secrets and variables → Actions**。
2. 在 **Actions** 选中 **Daily Horizon Summary**，点 **Run workflow** 手动运行一次。
3. 查看步骤是否成功以及微信是否收到完整简报。确认后，每天北京时间 06:00 自动启动，无须保持个人电脑开机。

工作流先取回加密的运行状态，再采集、分析、生成和推送；成功后保存更新过的加密状态。日志只应记录处理结果，不应打印密钥或完整会话。运行失败时在 Actions 对应的 run 中查看哪一步报错；定时任务是否实际启动也以 Actions 记录为准。

## 调整自己的选题雷达

### 改栏目判断标准

编辑 `profiles/ai-creator/` 下的栏目文件：

- `match.md`：说明什么内容适合零基础 AI 创作频道、什么内容不适合。
- `analysis.md`：规定如何看实用性、证据、成本、风险和观众匹配度。
- `profile.json`：声明输出模块以及每个模块可用的工具。
- `enrichment.md`：规定入选后怎样写摘要和选题提示。

改完以后先手动运行并读一遍报告，确认规则确实产生了预期结果。若采集不少而入选很少，检查内容匹配条件、各 Profile 的分数阈值和当天来源质量，再决定要不要调整。

### 改来源或数量

在 `data/config.github.json` 中调整来源开关、`collection.time_window_hours`、`digest.max_items` 和 `processing.profile_settings`。这个文件是生产配置的一部分，可以提交不含密钥的配置变更；API key 与会话仍只放 Secrets。修改公开 RSS、搜索词和来源前也检查 URL、查询内容没有嵌入私人 token。

## 证据与判断边界

- 报告提供线索、公开来源和可复核的数据时间，不把推测包装成事实。
- B 站公开热度是作品表现的观测值，不等于创作者涨粉；跨期数据不齐时不做涨粉速度排名。
- 评分与去重用于缩小人工阅读范围，不是对内容真伪或商业收益的保证。涉及成本、合规或收益的建议，需要再核对原始来源和适用条件。
- 来源可能限流、下线或只返回部分内容；“采集完成”不等于所有平台都完整可用。

## 简介 · About

### 中文

「我的 AI 员工 001 号」是查老师并不渣的每日创作雷达，面向零基础学习者，聚焦 AI 创作、自动化、办公效率和 WorkBuddy。它筛选国内机会、观察 B 站实操内容、记录视频增长数据，并把带有来源和判断依据的选题线索送到微信。

### English

**My AI Employee No. 001** is a creator research radar for *查老师并不渣*. It tracks practical AI creation, automation, office productivity, and Bilibili videos for beginners, then sends a source-backed Chinese briefing to WeChat.

### 日本語

**私のAI社員001号**は、Bilibiliクリエイター「查老师并不渣」のための制作リサーチレーダーです。初心者向けのAI活用、自動化、オフィス効率化、動画トレンドを調べ、出典付きの中国語ブリーフィングをWeChatに届けます。

### Français

**Mon employé IA n° 001** est le radar éditorial de *查老师并不渣*. Il repère des usages concrets de l’IA, de l’automatisation et des outils bureautiques pour débutants, observe les vidéos Bilibili et envoie sur WeChat un brief en chinois avec ses sources.

### हिन्दी · Hindi

**मेरा AI कर्मचारी नंबर 001** Bilibili क्रिएटर *查老师并不渣* के लिए एक कंटेंट रिसर्च रडार है। यह शुरुआती लोगों के लिए AI क्रिएशन, ऑटोमेशन, ऑफिस उत्पादकता और वीडियो ट्रेंड्स पर नज़र रखता है, फिर स्रोतों के साथ चीनी ब्रीफ़ WeChat पर भेजता है।

### 한국어 · Korean

**나의 AI 직원 001호**는 Bilibili 크리에이터 *查老师并不渣*를 위한 콘텐츠 리서치 레이더입니다. 초보자를 위한 AI 창작, 자동화, 업무 생산성과 영상 트렌드를 살펴보고 출처가 포함된 중국어 브리핑을 WeChat으로 보냅니다.

## 项目结构

```text
profiles/ai-creator/              # 频道栏目规则
data/config.github.json           # GitHub Actions 使用的生产参数
.github/workflows/daily-summary.yml # 每日 06:00（北京时间）任务
scripts/production.py             # 生产运行、加密状态恢复与保存
```

项目使用 MIT License。上游软件的版权和许可证见 [`LICENSE`](LICENSE)；本 README 说明的是 `creator-radar` 这个频道实例的定位、配置和运行方式。
