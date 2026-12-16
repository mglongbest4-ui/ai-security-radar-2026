# 网安战略情报 · AI Security Radar 2026

> 一句话定位：把 2025–2026 年全球 AI 安全领域的钱流向、行业信号和术语，收成一份打开就能翻的公开情报站。

**线上访问**：<https://ai.neomingze.ccwu.cc/>

## 站点内容

| 模块 | 里面是什么 |
|---|---|
| **投融资图谱** | AI 安全融资与并购案例，一笔一条：公司、轮次、金额（人民币为主、括号保留原美元额）、投资方、一手出处。可按强对标 / 国内 / 海外、轮次、年份筛选与检索。 |
| **行业动态与术语** | 政策、研究、新闻、观点四个平级标签的时间线，每条分「事实摘录 / 研判 / 出处」三段；另附行业术语速查，用大白话解释每个词，可按组筛选或只看高频词。 |
| **我的情况** | 团队现状与产品路线的版本留档，按日期版本目录进入，只写事实、不掺推断。 |
| **AI 分析建议** | 基于强对标案例与政策实证的战略研判，同样按日期版本归档。 |
| **今日情报速览与更新日志** | 首页顶栏下方一条速览：最新一期的日期、当天新增条数、当天重点，点开直达当天新增明细；右上「更新」按钮是收件箱式推送日志，先列日期、点开看当天条目，每条可跳到原文位置。 |

页面为纯静态单文件（HTML + 内联 CSS/JS/数据），不依赖后端，离线打开也能用；暗夜朱砂 / 瓷白朱红双主题，手机首屏一屏看完。

## 目录结构

```
.
├── index.html                          # 线上页面（由模板 + 数据构建出的单文件）
├── research/
│   ├── template_v2.html                # 页面模板：结构、样式、交互（数据走占位符）
│   ├── build_page.py                   # 构建脚本：JSON + 模板 → 单文件页面
│   ├── make_icons.py                   # 从红盾源图出全套 PWA / iOS 图标
│   ├── ai-security-2025-deals.json     # 2025 年投融资与并购
│   ├── ai-security-2026-deals.json     # 2026 年投融资与并购
│   ├── ai-security-2025-signals.json   # 2025 年行业动态
│   ├── ai-security-2026-signals.json   # 2026 年行业动态
│   ├── ai-security-glossary.json       # 行业术语库
│   ├── ai-security-updates.json        # 每日推送日志（速览条与更新弹窗的数据源）
│   ├── deals_gap_2025_2026.json        # 融资缺口盘点（待补录候选，不上线）
│   ├── modules/                        # 「我的情况 / AI 分析」正文片段
│   ├── assets/                         # 红盾源图与网页用图
│   ├── automation/action.md            # 每天 08:00 定时任务正文（副本）
│   ├── archive/                        # 历史一次性补丁脚本存档（不要再跑）
│   ├── PROJECT.md                      # 项目说明：页面结构、数据字段、口径
│   └── HANDOVER.md                     # 项目接手包：七项齐全，读完即可从零接手
├── apple-touch-icon.png                # iOS 桌面图标
├── icon-192.png / icon-512.png         # PWA 图标
├── favicon.png
├── manifest.webmanifest                # PWA 配置
├── CNAME                               # 自定义域名
└── .nojekyll                           # 关掉 GitHub Pages 的 Jekyll 处理
```

- 项目说明（页面结构、数据字段、统计口径）：[`research/PROJECT.md`](research/PROJECT.md)
- 接手文档（日常操作、构建部署、踩坑记录）：[`research/HANDOVER.md`](research/HANDOVER.md)

## 本地构建

```bash
python3 research/build_page.py
```

脚本读取 `research/` 下各份 JSON，替换 `research/template_v2.html` 中的占位符，生成单文件页面 `research/ai-security-2026.html`（发布时复制为 `index.html`）。结束时打印一行统计，用来对账：

```
written: research/ai-security-2026.html | html bytes: 924344 | deals: 187 | signals: 148 | terms: 84 | modules: 2 | updates: 10 | cover: 2025-01 → 2026-12
```

条数与 JSON 实际内容对得上再发布；构建失败会直接报「未替换的占位符」，不会产出半成品页面。

> 当前规模（2026-12-16 核验）：投融资 187 笔（★ 强对标 20 家）、行业动态 148 条、术语 84 条 / 6 组、版本文档 2 篇、推送日志 10 期；线上页面 924,344 字节。数字由数据现算，数据变页面就变。

## 每日更新与发布

- 每天 **08:00** 自动跑一次：抓取新增的融资、动态与术语 → 追加进对应 JSON（有新内容时往 `research/ai-security-updates.json` 最前面写一条当天推送记录）→ 重新构建 → 推送到本仓库的 `main` 与 `gh-pages` 两个分支。
- `gh-pages` 分支根目录就是线上站点，绑定域名 `ai.neomingze.ccwu.cc`。推送后等 GitHub Pages 状态变成 `built`，再核对线上页面与本地文件的字节数、MD5 是否一致。
- 首页的统计数、「更新至」日期、今日速览条全部由数据现算，没有写死；新增数据后不用改代码，速览条会自动换成最新一期。

## 说明

- 每条情报都保留官方或媒体原始出处，事实摘录与战略研判分开标注，不混写。
- 页面不采集任何访问者信息，没有埋点、没有第三方统计脚本。
