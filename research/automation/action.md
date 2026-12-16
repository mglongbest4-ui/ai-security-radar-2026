---
title: "📡 每日更新 AI 安全雷达站"
kind: scheduled-action
schedule:
  - repeat: daily
    at: "08:00"
flexible: true
---

每天北京时间 08:00 自动搜集最新 AI 安全新闻、投融资与新增行业黑话，更新「AI 安全 2025–2026 投融资与动态」网页并同步推送至 GitHub Pages（`https://ai.neomingze.ccwu.cc/`），供龙哥每日自行查看。

## 关键路径与仓库

- 本地数据与构建：
  - `research/ai-security-2026-signals.json`（行业动态新闻，按日期线排列；2025 年旧数据在 `research/ai-security-2025-signals.json`，build_page.py 两份都读）
  - `research/ai-security-2026-deals.json`（投融资与并购，融资新闻只放这里，不与行业动态重复；2025 年旧数据在 `research/ai-security-2025-deals.json`）
  - `research/ai-security-glossary.json`（行业动态内的「📖 行业术语 · 大白话速查」模块；字段固定用 `id / term / en / cat / hot / plain / use / src`，build_page.py 会转换成网页要的结构，不要自己改字段名）
  - `research/ai-security-updates.json`（首页右上角「更新」通知栏的推送日志；`updates` 数组按日期倒序，每项只有 `date`、一句话 `summary` 和 `deals` / `signals` / `glossary` 三类条目 id 列表，**不要复制正文**）
  - `research/template_v2.html`（网页模板，当前是用户自己改好的「暗夜朱砂 · 液态玻璃」v2 UI；只替换占位符，**不要手改模板里的样式和交互**）
  - `research/build_page.py`（读上面所有 JSON + 模板，输出 `research/ai-security-2026.html`）
- 部署目录与远端：`/workspace/.deploy-gh-pages`（对应 GitHub 公开仓库 `mglongbest4-ui/ai-security-radar-2026`，需推送 `main` 与 `gh-pages` 两条分支，保留 `CNAME` 与 `.nojekyll`）。**仓库根 `README.md` 只属于 `main`，绝不能带进 `gh-pages`**（`gh-pages` 根目录就是网站，带上它线上会多出 `/README.md`），所以不要再用 `git push origin main:gh-pages` 那一招。
- 仓库 `main` 是数据的总库副本：`research/` 下的 JSON、模板、脚本、`modules/`、`automation/action.md` 都在 `main` 上（2026-12-16 补齐）。**当天改过的数据必须同一天跟着 `index.html` 一起提交到 `main`**，不许本地新版、总库旧版；`gh-pages` 仍然只收 `index.html` 与图标等站点文件。

## 执行步骤

每次唤醒后，派出一个后台子任务（`subagent_spawn`）执行完整检索、更新与部署：

1. **检索与核实（只查资讯类，严禁线下活动/沙龙/会议推荐）**：
   - 检索过去 24–48 小时内最新的 AI 安全一手信息，涵盖：
     a) AI 安全攻防与大模型 / Agent / MCP 高危漏洞情报；
     b) 国内外政企 / 国央企合规政策、标准与认证动态（网信办、TC260、信通院、NIST 等）；
     c) AI 安全赛道最新投融资与并购。
   - 每条必须用 `web_fetch` 核实原始页面正文与 `https://` 原文直链，严禁把旧闻重发当新闻，严禁编造或留死链。
   - 先与现有 `research/ai-security-2026-signals.json`、`research/ai-security-2026-deals.json`、`research/ai-security-2025-deals.json` 比对去重。
2. **分流录入与术语补充**：
   - 投融资/并购新闻 **只放入** `research/ai-security-2026-deals.json`，不要重复放进新闻动态。金额按一手公告原币种如实录入（如 `US$15M`、`约 US$250M` 或 `数千万元人民币`），网页模板 JS 会自动将美元按统一汇率换算成人民币为主显示并括号备注原美元额。
   - 非融资类行业新闻按日期线放入 `research/ai-security-2026-signals.json`（字段：id、date、type（新闻/政策/研究/观点，其中安全事件和日常新闻统一标为「新闻」）、title、org、claim、impact、is_analysis、source_url、confidence；一手多链接时加 `source_urls` 数组，网页会把它们全部保留成可点外链）。
   - 检查当天新增条目（新闻与投融资）里新出现的行业黑话/缩写，与 `research/ai-security-glossary.json` 去重后，用大白话、直击本质（1–2 句说清「是什么 + 对政企/AI 安全有什么用」）及时补进 `terms` 数组：字段 `id`、`term`、`en`、`cat`（匹配 `categories` 已有分组 id：`attack` / `offense` / `product` / `identity` / `aisec` / `gov`）、`hot`（近期高频为 true）、`plain`（是什么）、`use`（对做政企/AI 安全有啥用）、`src`（可点开的 https 定义页或原文，实测 HTTP 200）。新出现的分类就把分类加进 `categories`；同时更新 `meta.updated` 与 `meta.count`。
   - 当天只要确有新增（新闻、投融资、术语任一），往 `research/ai-security-updates.json` 的 `updates` 数组**最前面**插一条当天记录：`{"date":"YYYY-MM-DD","summary":"一句话说清今天新增了什么（大白话）","deals":["d0xx"],"signals":["s0xx"],"glossary":["term-id"]}`。只填日期、摘要和 id，首页「更新」通知栏会按 id 自动取标题、人民币金额、分类并生成跳转；三类里哪类没有就写 `[]`。当天一条都没新增就不要插记录，也别写空记录凑红点。
3. **构建与推送部署**：
   - 运行 `python3 research/build_page.py` 生成最新 `research/ai-security-2026.html`，校验 JSON 与 HTML 无语法错误。构建会检查 `ai-security-updates.json` 里引用的 id 是否真实存在，出现「引用的… id 不存在，已过滤」就是 id 写错或条目被删，回去改对再上线。
   - 构建脚本已接 v2 UI：首页的「更新至 日期」「N 家精选强对标」「N 条术语」「全库 N 条索引就绪」「COVERAGE 起—止」和页脚覆盖区间全部由页面里的 JS 按数据现算，**不要回到旧 UI、也不要手改 HTML 里的数字**。
   - 构建输出的统计行应当吻合：deals / signals / terms / modules / updates 与各自 JSON 实际条数一致（当前基线 175 / 89 / 56 / 2 / 2，每新增一期「我的情况 / AI 分析」版本，modules 基线相应 +1），cover 与 years 随最新日期自动变。当天有新增时，`updates` 最新一条的 `date` 应当是今天。
   - 若今天确有新增内容：将最新 `research/ai-security-2026.html` 复制到 `/workspace/.deploy-gh-pages/index.html`，然后**两条分支分开推**（`main` 带 `README.md`，`gh-pages` 只放站点文件）：

     ```bash
     cd /workspace/.deploy-gh-pages
     git fetch origin && git status -sb
     git add index.html research/ai-security-2026-signals.json research/ai-security-2026-deals.json research/ai-security-glossary.json research/ai-security-updates.json && git commit -m "每日更新 YYYY-MM-DD：…"
     git push origin main
     git branch -f gh-site origin/gh-pages
     git checkout gh-site
     git checkout main -- index.html
     git commit -m "每日更新 YYYY-MM-DD：…"
     git push origin gh-site:gh-pages
     git checkout main && git branch -D gh-site
     ```

     当天若还新增了 `research/modules/*.html` 或在 `build_page.py` 里注册了新版本，把那个模块文件也加进 `git add`（`git add research/modules/新文件.html research/build_page.py`）。`main` 上的 `git add` 只点这一天的数据文件，**永远不要用 `git add -A`**。

     之后等 GitHub Pages 构建完成（`gh api repos/mglongbest4-ui/ai-security-radar-2026/pages` 到 `status: built`），实测 `curl -sL https://ai.neomingze.ccwu.cc/` 确认返回 HTTP 200、字节数与 MD5 和本地一致，并用 `curl -s -o /dev/null -w '%{http_code}' https://ai.neomingze.ccwu.cc/README.md` 确认是 404（表示 README 没漏到网站根目录）。另回读 `main` 上 `research/` 的数据文件字节数，确认与本地一致（`gh api repos/mglongbest4-ui/ai-security-radar-2026/contents/research/ai-security-2026-signals.json --jq .size`）。

## 模板约定（跑构建前先读一遍；自动更新不要动模板）

页面有三件事由 `template_v2.html` 里的前端代码自己完成，每天更新只改 JSON / MODULES，**不要手改 HTML、也不要在 JSON 里预先换算金额**：

- **金额**：全站以人民币为主显示、括号里备注原美元额（例：`约 50.8 亿元（US$700M）`）。汇率是模板里的 `const USD_TO_RMB = 7.25`，首页页脚与投融资页脚会显示这条汇率；`amount` 字段照原文写（`US$15M`、`US$130M（累计 US$166M）`、`数千万人民币` 都行），页面自己换算，改汇率只改这一个常量。
- **「我的情况」/「AI 分析」的版本列表**：点进栏目先显示按日期倒序的版本目录，点开某一期才进正文（顶部和底部都有「返回版本列表」，路由形如 `#me/me-v1`）。新增一期 = 在 `build_page.py` 的 `MODULES` 里加一条（`id / tab / date / version / title / summary / file`），正文放 `research/modules/*.html`；新日期自动排最上面并成为「最新版 / 读最新版」目标。
- **手机端胶囊**：顶部标签、轮次/年份/动态类型/术语分类胶囊在手机上换行铺满、不横滑，液态玻璃滑块在手机端隐藏；不要把 `overflow-x: auto` 加回这些胶囊容器。
- **首页更新通知**：数据只看 `research/ai-security-updates.json`。红点是前端按 localStorage 里「已看到哪一天」（键 `aisec_updates_read`）算的，不用管。每天有新增就加一条记录，没新增不加；不要把正文或外链写进来，也不要手改模板里的通知按钮和面板。

构建后自检：统计行与 JSON 条数吻合，且生成的 HTML 里没有残留 `__` 占位符。

## 汇报规则

- 后台任务完成后，只发一两句简短汇报：说明今日已自动更新并部署（新增几条新闻、几笔融资、几个术语），附上 `https://ai.neomingze.ccwu.cc/`；不要与 09:14 的早报重复堆砌长文。
- 若今日无新增合格条目，静默结束（`[silent]`）；若推送或部署失败，如实说明卡在哪里。
