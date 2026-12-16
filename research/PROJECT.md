# 网安战略情报（AI 安全 2025–2026 投融资与战略动态）· 项目说明

一句话：这是一份「AI 安全赛道的钱和事」的活档案——187 笔投融资、148 条行业动态、84 条行业术语，外加两份按日期存档的长文（公司现状、AI 分析），做成一个单文件网页，每天北京时间 08:00 自动更新上线。

- 网址：<https://ai.neomingze.ccwu.cc/> · 仓库：`mglongbest4-ui/ai-security-radar-2026`（public，默认 `main`，站点走 `gh-pages`）
- 本文数字核对时间：2026-12-16 21:00（构建统计行 `deals 187 | signals 148 | terms 84 | modules 2 | updates 10`，线上 924,344 字节）。

> **读法提示**：本文正文（第 3–5 节）是按 2026-12-09 12:26 那一版逐项写细的，里面出现的 175 / 98 / 59 / 2 / 2、「更新至 2026.12.08」等局部数字属于当时快照，**口径和字段没有变，只是条数长了**。任何统计值以 `python3 research/build_page.py` 打出的统计行为准，不要照抄正文里的旧数字。接手步骤、踩坑、待拍板事项看 `HANDOVER.md`。

## 1. 凭什么值得看

- **能点开原文**：每条动态、每笔融资、每个术语都带一手出处，国内和海外分开标。龙哥的验收标准就一句「内容我会去看原文的」。
- **事实和判断分开**：每条动态固定三段——事实摘录（claim）、我们的研判（impact）、原始出处；研判不算原文事实，页面上分开标。
- **不裁剪**：库里有几条放几条。★ 强对标是打标，不是把其他案例筛掉。
- **金额不预换算**：JSON 按一手公告原币种写（`US$20M`、`约 US$250M`、`数千万元人民币`），换算交给页面 JS，汇率只有一个常量。

## 2. 线上跑在哪

| 环节 | 实际情况 |
|---|---|
| 页面 | 纯静态单文件 HTML，无后端无数据库；数据全部内嵌，前端 JS 渲染 |
| 托管 | GitHub Pages，源分支 `gh-pages`（仓库根目录），Pages 状态 `built` |
| 域名 | `ai.neomingze.ccwu.cc`，CNAME 指 GitHub Pages，Cloudflare 开橙云（Proxied） |
| HTTPS | 证书由 Cloudflare 边缘签（`Full` 模式）；GitHub 侧 `https_enforced: false`，发链接一律用 `https://` |
| `main` 分支 | 也放站点产物（`index.html`、`CNAME`、`.nojekyll`），另加 `research/` 全部源码、数据与文档 |
| 本地部署目录 | `/workspace/.deploy-gh-pages`（就是该仓库的 clone，推送都从这里发） |

`main` 和 `gh-pages` 推同一个 `index.html`：Pages 只认 `gh-pages`，而日常提交习惯走 `main`；只推一边会「推了没生效」，所以两边一起推。

## 3. 页面结构

**液态玻璃 2.0 光学层（2026-12-09 加）**：模板 `<style>` 末尾有一整段 `/* ==== LIQUID GLASS 2.0 START ==== */ … END ==== */` 的追加样式，只改视觉与动效、不动任何盒模型尺寸（所以 390×700 首屏数值一个都没变）。它做四件事：① 背景景深——`.ambient-stage` 上叠了朱砂（顶部）/ 暗红（右下）/ 琥珀（左下）三团光斑 + 一道「窗光」斜射 `.ambient-beam` + 四卡背后一整片冷暖 ` .ambient-deck-glow` + 四角压暗 `.ambient-vignette`，让玻璃后面真的有明暗和冷暖可折射；② 玻璃表面——45° 锥形渐变高光描边（`::before`，亮白在左上、暖反射在右下）+ 多层内阴影当透镜边缘 + 极细噪点（`::after` 里那条 SVG `feTurbulence` 底纹，opacity 0.16），文字全在 `z-index:1` 之上、永不进滤镜；③ 跟手高光——桌面端 JS 写 `--mx/--my`，卡片 `::after` 和按钮 `::after` 画指针跟随的镜面高光；④ 果冻动效——`--sp-jelly`（0.34,1.56,0.64,1 / 420ms）、`--sp-steady`（0.22,1.18,0.36,1 / 360ms）、`--sp-press`（按下 100ms），卡片按下 0.966、按钮 0.945、胶囊 0.94，弹窗用 `lgPopIn` 从 0.955 弹到 1。`.lg-refract` 是玻璃内的液态折射层（`filter: url(#lgWave)`，`<svg>` 定义在 `<body>` 开头），只在 ≥980px 且未开启「减弱动态效果」时显示，手机上不跑。降级规则在 `@media (prefers-reduced-motion: reduce)` 里：过冲全关、只留 0.15s 淡入淡出。改样式别删这两个标记之间的块，也别把滤镜挂到含文字的节点上。

**VISUAL V4 装饰层（2026-12-09 13:10 加，取代 V3）**：模板 `<style>` 最末尾另有一段 `/* ==== VISUAL V4 … START ==== */ … END ==== */`，是首页唯一的装饰/光学入口（旧 V3 段落已整段替换，不留第二处）。基调从「朱红绸带」改成**顶级液态玻璃 × 硬核极客战略情报终端**：冷黑、精密、克制，不做绿色乱码。六件事：① **光纤数据流光束**——两层 SVG（`.fx-fiber-far` 宽雾 / `.fx-fiber-near` 锐利光纤，viewBox 1200×1200 slice），近层是 5 股细亮线 + 沿上沿的白色折射折边 + 断续「数据包」虚线，配合 3 个 `.fx-pulse` 短亮段横穿（15/21/26s，只动 transform/opacity）和 19 颗 `.fx-dust` 暖金微尘（三组 9/12/15s 呼吸），暗色 `screen`、瓷白 `multiply`；整层有纵向蒙版，主视觉最亮、统计条与卡片区收两档。② **三维斜向椭圆光环**——`.ef-orbit`（244%×116%、`rotate(-14deg)`）里放 `.ef-orbit-glow`（柔光）+ 一条 **SVG 描边椭圆亮线**（`v4RingMain` 线性渐变：左上最亮→右下熄灭，1.5px，不随缩放漂移）+ 6 颗 `.ef-spark` 光星；外层再套 `.ef-orbit-dash`（306%×132% 的虚线椭圆）当仪器外轨；上下外沿用纵向蒙版自然淡出，不会被速览条和胶囊切平。③ **精密信号锁定仪**——`.ef-radar`（178%，手机 156%）保留内外两圈环线、48 道细齿、四向准星和 22 秒一圈的扫描扇面，新增 `.ef-ticks-fine`（2° 细刻度）与 `.ef-ticks-major`（每 30° 长刻度），上下用更长的渐隐（30%/72%）。④ **环下暗池** `.ef-pool`（296%×168% 的黑色径向 + blur 12）把环与盾托在暗处，光环才「亮得起来」；⑤ **盾边融边**——`.hero-emblem::after` 换成全暖色的锥形边（左切点不再有白色/灰色亮线），`.hero-emblem-img` 叠 `inset 0 0 9px 3px rgba(8,4,6,0.92)` 内融边，6 倍放大看左缘是暖红 (140,78,76)，不是中立灰。⑥ **四张卡暗纹改极客语汇**：投融资 = 3 道斜向脉冲曲线 + 折射亮边 + 节点（`.pc-art-deals`，SVG）；行业动态 = 矩阵点阵地球（`.pc-art-signals`，SVG：点阵 pattern + 球面明暗 + 5 条经纬线 + 顶部 26 单位遮罩清零，严格让开「N 条 · N 术语」胶囊）；我的情况 = 加密轨道 / 同心安全环（`.pc-art-me`，SVG）；AI 分析 = 神经网络拓扑（`.pc-art-ai`，细线 + 微光节点 + 环状 hub）。四张图案全部 `z-index:0`、`pointer-events:none`，文字仍 `z-index:1`；每张各有自己的遮罩方向，避开标题与页脚文字；桌面（≥980px）单独放大一档。纪律照旧：**不动任何 padding / margin / border-width / 字号 / 栅格**，390×700 基线仍是口号底边 686px、`scrollWidth` 390；`prefers-reduced-motion: reduce` 下光纤、脉冲、微尘、扫描、星点全部静止。

**首页（门户）**：站名「网安战略情报」（`<title>`、左上角品牌、`apple-mobile-web-app-title` 统一为此名；2026-12-08 晚由「AI 安全战略情报库」改名）。首页**不放大标题和导语**，从上到下只有：左上角品牌 + 右上「更新 / 全局检索 / 主题」三个按钮、**今日情报速览条**（见下一段）、**中间那枚红盾徽章**（就是 iPhone 桌面图标本身，圆形裁切 + 暗红辉光）、`EXECUTIVE ARCHIVE · 更新至 …` 胶囊、4 项统计条、四块液态玻璃卡片（投融资图谱 / 行业动态与术语 / 我的情况 / AI 分析建议）、**收底口号「铁血丹心，AI 护国」**（衬线字标 + 金红渐变 + 两侧细线，瓷白模式下改成深红金渐变保证对比度）。桌面端四卡一排，手机端（≤620px）改 **2×2 超紧凑**：卡内只留图标 + `ZONE 0X` + 数量徽章 + 标题 + 一行关键数据（长描述 `pc-desc` 与右下箭头在手机端隐藏、页脚隐藏），红盾缩到 82px，**iPhone 390×700 一打开就能看到红盾 + 四块卡 + 口号全部，不用下滑**（2026-12-09 加完速览条后实测：内容底边 686px / 视口 700px，横向 `scrollWidth` 390 = 视口宽，无溢出）。右上还有「更新」通知按钮：有当天新增没看过时亮红点角标（当前 `+14`），点开是收件箱式推送日志——第一层只列日期（每天一条卡片，标明几条动态 / 几笔融资 / 几个术语），点某一天才展开当天明细，每条都能直达对应板块的详情或术语卡；看过最新一天就写进 localStorage（键 `aisec_updates_read`），红点消退，下一期有新日期再亮。手机端三个按钮收成一行、不横滑。统计条全由数据现算：核心收录 **275 条**（177+98）、披露资本 **约 4,791 亿元（$66.1B）**（只算填了金额的 157 笔）、中国项目 **30 笔**、强对标 **20 家**、「更新至 **2026.12.08**」（取全库最新条目日期，不硬凑当天）。

**首页垂直排布规则（2026-12-09 定）**：`#view-home` 是 `justify-content: flex-start`，**不许再用 `space-between` + `.home-center { margin: auto 0 }` 把主视觉垂直顶到屏幕中间**——那样在 iPhone 15/16 Pro Max 这类长屏上，顶栏和红盾之间会空出一大块（龙哥 2026-12-09 凌晨用真机截图 `IMG_4651` 指出过）。现在的做法：顶栏 → 速览条 → 主视觉从上往下排；主视觉里放了 4 个 `.hc-gap` 弹性留白（`flex: 1 1 auto; max-height: 30px`，在红盾↔胶囊、胶囊↔统计条、统计条↔四卡、四卡↔口号之间），屏幕多出来的高度**平均分到这四道缝里，每道封顶 30px**，所以任何屏高都不会在某一处堆出一大块黑空。长屏（≥761px / ≥861px 两档媒体查询）另把红盾放大到 94/106px、卡片抬到 148/162px；**矮屏（≤680px，老机型或 Safari 地址栏展开）再压一档**（红盾 68px、卡片 124px），320×640 也能一屏看完。桌面页脚用 `margin-top: auto` 压到底。

**今日情报速览条（2026-12-09 加）**：顶栏正下方那条胶囊（`#intel-brief`，样式块 `/* ==== INTEL BRIEF … ==== */`），内容全部由 JS 从 `UPDATES[0]` 现算，**文案零硬编码**：日期取 `UPDATES[0].date`（显示成 `12.08`）、条数取 `updTotal()`（deals+signals+glossary 之和，现为 13）、「重点」取当天第一条行业动态的标题（没有动态就取第一笔融资，再没有就取 summary 第一句），冒号统一换成 `·`，长句在标点处收口加 `…`。手机一行装不下，所以同时写长短两版（`clipClause(…,44)` 与 `(…,24)`），`≤620px` 只显示短版（全文仍在 `aria-label` 里）。**点击直接打开「更新」弹窗并落到最新那一天的明细**（`openUpdates(date)`；顶栏「更新」按钮仍是先出日期列表）。没有任何推送记录时 `bar.hidden = true`，整条消失、下面的内容自然上移，不留空框。视觉上沿用液态玻璃 2.0：45° 锥形高光描边 `::before`、朱砂呼吸红点、按住 `scale(0.988)` + `--sp-jelly` 回弹，瓷白模式换成白水晶配方。

**红盾图标资源**（2026-12-08 23:00 那一版加）：原图 `research/assets/shield-logo-alt.png`（1254×1254，AI 生成并人工核过：无水印、无文字、盾牌居中），`research/make_icons.py` 从它裁中心 1000px 出全套——部署仓里的 `apple-touch-icon.png`（180）、`icon-192.png`、`icon-512.png`、`favicon.png`（64）、`manifest.webmanifest`（`name`/`short_name` = 网安战略情报，`display` standalone，底色 `#090608`）；网页里用的是 `research/assets/shield-emblem.webp`（512）与 `shield-crest.webp`（128），由 `build_page.py` 转成 base64 data URI 内联进单文件（`__SHIELD_EMBLEM__` / `__SHIELD_CREST__`），所以离线打开也有图、不多发请求。换图只要换 `shield-logo-alt.png` 再跑 `python3 research/make_icons.py`，然后重新构建。图标**不预切圆角**（iOS 自己用 squircle 裁，预切会留黑角）。

**投融资（ZONE 01）**：175 笔按日期倒序，左列表右详情，桌面端 ↑/↓ 切换。二级筛选 `全部项目 175 / ★ 强对标 20 / 国内项目 30 / 海外项目 145`，另有轮次、年份筛选和搜索。轮次分布：A 轮 60、并购 31、种子 25、B 轮 22、C 轮及以后 17、战略投资 12、天使 7、种子轮 1（「种子」与「种子轮」两种写法并存，合计 175）。地区（`region`）：美国 73、以色列 41、中国 30、欧洲 12、以色列/美国 7、英国 4、其他 3 等。金额显示为人民币为主、括号备注原美元（`约 1.45 亿元（US$20M）`），本来就是人民币的原样显示。详情固定几块：一句话是什么、做了什么、团队、投资方、金额/估值、出处；打了 ★ 的多一栏「强对标战略定位」。

**行业动态（ZONE 02）**：89 条（2026 年 58、2025 年 31），四个**平级**标签 `政策 26 / 研究 24 / 新闻 26 / 观点 13`，再加 `行业术语速查 56`。新闻和术语不是压在时间线上方的折叠框，是同一层级的切换标签——2026-12-07 龙哥明确纠过。每条三段：事实摘录、影响/怎么用（标为研判）、出处；双出处显示「打开原文（一手）」+「另一出处」。

**行业术语**：56 条 / 6 组 / 34 条标 `hot`（近期高频），大白话，每条带可点开的定义页或原文；可按组筛、只看高频、搜中英文名与释义。

| 分组 id | 名称 | 条数 | 这组是干嘛的 |
|---|---|---|---|
| `identity` | 身份、权限与管控 | 13 | 卖护栏、卖管控时绕不开的词 |
| `offense` | 传统攻防与实战 | 11 | 投标、护网、跟客户安全部聊天天天出现的词 |
| `attack` | 攻防与漏洞 | 10 | 客户问「这算不算真被打了」时先分清这些 |
| `aisec` | AI 模型与内容安全 | 9 | 模型自己被打、被偷、被灌脏数据时的词 |
| `product` | 安全产品与运营 | 7 | 招标参数和客户机房门牌上念得出来的产品名 |
| `gov` | 中国合规与政策 | 6 | 政企招标文件里真正会写进去的条款 |

**我的情况 / AI 分析（ZONE 03 / 04）**：版本制。点进去先出日期版本目录（日期 + 摘要 + 章节数），点某一期才进正文；正文顶部和底部都有「← 返回版本列表」，默认不把最新版铺在入口。

| 栏目 | 注册 id | 日期 | 正文文件 | 规模 |
|---|---|---|---|---|
| 我的情况 | `me-v1` | 2026-12-05 | `research/modules/me-2026-12-05-v1.html` | 10 章节（公司、两地布局、融资计划、三阶段路线图、现状、客户与收费、壁垒、关键人、市场口径、还没定的） |
| AI 分析 | `ai-v2` | 2026-12-05 | `research/modules/ai-analysis-2026-12-05.html` | 9 块（五条硬结论、融资前置校准、政策窗口与攻防实证、SKU 与防外包化、现金流与两地分工、竞争格局、16 家强对标、0→1 路径、逐家可抄动作） |

规矩：「我的情况」只写他口述的事实，不掺推断；「AI 分析」不复述草稿，要从政府/企业/大模型厂商三类客户反推，去案例库找同类项目逐家写「做了什么 / 值得借鉴 / 怎么落地」。分析里不写风险清单、不写资质路线图、不写「人均」。

**路由**：空或 `#home` 门户；`#deals` 投融资；`#signals` 动态（默认全部）；`#signals/glossary` 术语；`#me` / `#ai` 版本目录；`#me/me-v1`、`#ai/ai-v2` 直接进正文。

## 4. 数据文件与字段

四份主数据都是**纯 JSON 数组**（没有 meta 段），术语库带 `meta` 和 `categories`，首页推送日志 `ai-security-updates.json` 带 `meta` 和 `updates` 数组。

| 文件 | 条数 | 作用 |
|---|---|---|
| `ai-security-2025-deals.json` / `-2026-deals.json` | 73 / 102 | 2025、2026 年投融资与并购 |
| `ai-security-2025-signals.json` / `-2026-signals.json` | 31 / 58 | 2025、2026 年行业动态 |
| `ai-security-glossary.json` | 56 条术语 / 6 组 | 术语库（含 `meta.updated`、`meta.count`） |
| `ai-security-updates.json` | 2 期推送 | 首页「更新」通知的推送日志（日期 + 一句话摘要 + 新增条目 id） |
| `modules/*.html` | 4 个文件 / 2 个已注册 | 我的情况、AI 分析正文片段 |

**deals 字段**：

| 字段 | 含义 |
|---|---|
| `id` / `date` | 短 id（`d062`）/ 一手公告日期 `YYYY-MM-DD`，不是转载日期 |
| `company` / `country` / `region` | 公司名 / 国家 / 地区分组；`country === '中国'` 就是「国内项目」 |
| `round` | 种子/天使/A轮/B轮/C轮及以后/战略投资/并购 |
| `amount` | **原文金额原样**：`US$20M`、`US$140M`、`数千万元人民币`，未披露写 `未披露` |
| `amount_usd_m` | 折成百万美元的数字，**只用于合计与排序**；人民币金额也要折在这里；未披露可缺省 |
| `valuation` | 估值，未披露写 `未披露` |
| `investors` | 字符串数组，领投加「（领投）」 |
| `one_liner` / `description` / `team` | 一句话是什么 / 做了什么怎么卖、客户是谁 / 团队背景 |
| `source_url` / `source_urls` | 一手出处；可选多出处数组，页面全部显示成可点外链 |
| `confidence` | `verified`（读过原文正文）/ `reported`（只拿到媒体转述） |
| `benchmark` / `benchmark_tag` / `benchmark_role` | 可选；打标进「★ 强对标」，最后一栏写它对标我们哪一阶段、能抄什么 |

真实例子（截断）：`{"id":"d062","date":"2026-12-07","company":"Kora Security","country":"以色列","region":"以色列","round":"种子轮","amount":"US$20M","amount_usd_m":20,"valuation":"未披露","one_liner":"派自己的工程师驻场，帮安全团队现搭并运营 AI 智能体的公司，成立 4 个月就拿到 2,000 万美元种子轮", … "source_url":"https://www.calcalistech.com/ctechnews/article/rj2ejmng7l","source_urls":[…siliconangle…],"confidence":"verified"}`；另一条 `{"id":"d003","company":"Method Security","round":"B轮","amount":"US$140M","amount_usd_m":140,"valuation":"US$1.4B","benchmark":true,"benchmark_tag":"强对标","benchmark_role":"★ BP 首页必选 · 战略与估值锚点：服务美国网络司令部与太空军…"}`

**signals 字段**：

| 字段 | 含义 |
|---|---|
| `id` / `date` | `s037` 或 `s-2025-1208-ncsc-prompt` / 事件日期 |
| `type` | 四选一：`政策` / `研究` / `新闻` / `观点`；安全事件和日常新闻统一 `新闻` |
| `title` / `org` | 标题（一句话把事说完）/ 涉事机构，可带背景括注 |
| `claim` | 事实摘录：原文到底说了什么（可 400+ 字） |
| `impact` | 研判：对做政企/AI 安全有什么用的判断，是分析不是事实 |
| `is_analysis` | 布尔，标记 `impact` 是分析；目前 89 条全 `true` |
| `source_url` / `source_urls` | 一手出处；8 条用了多出处数组 |
| `confidence` | `verified` / `reported` |

例子（截断）：`{"id":"s037","date":"2026-12-05","type":"新闻","title":"OpenAI 与 Anthropic 联合声明：未发布模型发现了互联网加密的底层弱点，两家把 PQC 迁移提前到 2027 上半年","org":"OpenAI、Anthropic（联合声明；背景是 2026-12-02 美国政府 ONCD/NSA/CISA 联合声明）","claim":"…","impact":"对做政企的：客户手里的「加密合规」不再只是等保过一过…","is_analysis":true,"source_url":"https://openai.com/index/joint-statement-recent-advances-cryptography/","source_urls":[…cisa.gov…],"confidence":"verified"}`

**术语库**：

```json
{"meta":{"title":"行业术语","subtitle":"大白话速查","updated":"2026-12-08","count":56,"note":"…"},
 "categories":[{"id":"attack","name":"攻防与漏洞","hint":"…"}, …],
 "terms":[{"id":"mcp","term":"MCP（模型上下文协议）","en":"Model Context Protocol","cat":"attack",
           "hot":true,"plain":"是什么…","use":"对政企/安全有啥用…","src":"https://modelcontextprotocol.io/…"}, …]}
```

字段名**固定** `id / term / en / cat / hot / plain / use / src`。页面要的 `categories[].terms` 由 `build_page.py` 的 `glossary_for_page()` 转出来，别在 JSON 里自己改成页面结构。

**首页更新通知（`ai-security-updates.json`）**：

```json
{"meta":{"title":"更新通知 · 每日推送日志","updated":"2026-12-08","note":"…"},
 "updates":[
   {"date":"2026-12-08","summary":"一句话说清今天新增了什么",
    "deals":["d062","d063","d064"],
    "signals":["s052","s053","s054","s055","s056","s057","s058"],
    "glossary":["cbom","spel-injection","totp-seed"]}, …]}
```

只存 `date`、一句话 `summary` 和三类条目的 `id` 列表，**不复制正文**；页面按 id 从 `DEALS` / `SIGNALS` / `GLOSSARY` 实时取标题、人民币金额、分类并生成跳转。`updates` 按 `date` 倒序，每天有新增就在最前面插一条，没新增不加。`build_page.py` 会校验每个 id 是否真实存在，缺了就打印「引用的… id 不存在，已过滤」并把它滤掉——构建日志出现这行，回去改 id。

**口径**：`amount` 永远照原文，`amount_usd_m` 才是数字，两个都写，合计排序只在数字上做。合计只累加有 `amount_usd_m` 的 157 笔 → US$66,083.8M，页面显示约 4,791 亿元（$66.1B）；这是**披露总额**，不是赛道规模。有估值 28 笔，12 笔金额未披露，别写成「全部披露」。`confidence` 不要混用：`verified` 是打开过原文正文，`reported` 只是媒体转述。

## 5. 构建链路

```
research/template_v2.html (6,673 行，v2 UI，只放占位符)
  + 四份 deals/signals JSON (175 + 89) + glossary.json (56)
  + updates.json (2 期推送) + modules/*.html (2 个已注册)
  + assets/shield-emblem.webp + assets/shield-crest.webp（红盾内联图）
        ↓  python3 research/build_page.py
research/ai-security-2026.html  (单文件，737,277 字节)
```

`build_page.py`（216 行）干九件事：① 合并四份主数据、按 `date` 倒序；② 算覆盖区间 `2025-01` → `2026-12` 和 `YEARS` = `2025–2026`；③ 把术语扁平 `terms[].cat` 转成 `categories[].terms` 并算总数（每条带上 `id`，供通知面板跳转）；④ 从 `MODULES` 注册表生成模块列表、默认打开哪一版、每个模块的 `<template>` 片段；⑤ 读 `ai-security-updates.json`，校验里面的 id 真实存在、按日期倒序、缺了就告警并过滤；⑥ 把两张红盾 webp 读成 base64 data URI；⑦ 替换 10 个占位符 `__DEALS_JSON__`、`__SIGNALS_JSON__`、`__MODULES_JSON__`、`__GLOSSARY_JSON__`、`__UPDATES_JSON__`、`__MODULE_TEMPLATES__`、`__DEFAULT_MODULES__`、`__SHIELD_EMBLEM__`、`__SHIELD_CREST__`、`__YEARS__`（模板里出现 3 次）；⑧ **保护**：替换完再查一遍，只要还剩一个 `__XXX__` 就 `SystemExit` 报错退出，不产出半成品；⑨ 打印统计行对账。

现在的统计行：

```
written: research/ai-security-2026.html | html bytes: 737277 | deals: 177 | signals: 98 | terms: 59 | modules: 2 | updates: 3 | cover: 2025-01 → 2026-12 | years: 2025–2026
```

首页的「更新至」「N 家强对标」「N 条术语」「全库 N 条索引就绪」「COVERAGE」「披露资本」「国内 N 笔」全是 JS 按内嵌数据现算，模板里没有写死的数字。每天只加 JSON、重跑构建，统计自己就对。

## 6. 部署链路

```
python3 research/build_page.py                                   # 1 构建
cp research/ai-security-2026.html .deploy-gh-pages/index.html    # 2 放进部署仓
# 换红盾图时才需要：python3 research/make_icons.py（同时生成图标与内联图）
cd .deploy-gh-pages && git add index.html && git commit -m "…"   # 3 提交
git push origin main && git push origin main:gh-pages            # 4 两条分支一起推
gh api repos/mglongbest4-ui/ai-security-radar-2026/pages         # 5 轮询到 status: built
curl -sL https://ai.neomingze.ccwu.cc/ -o /tmp/live.html         # 6 核对
md5sum /tmp/live.html research/ai-security-2026.html
```

第 5 步通常几十秒就 `built`；`errored` 一般是 `CNAME` 或 `.nojekyll` 被删、或 `index.html` 为空。第 6 步两个 MD5 必须一样、字节数等于本地；不一样多半是 CDN 还在回旧缓存，等一两分钟再测，别急着重推。

当前线上基线（2026-12-09 13:1x，VISUAL V4）：HTTP 200，**737,277 字节**，MD5 `e4acf8ce97847616dd13fa69e1bcf3a6`，与本地 `research/ai-security-2026.html` 一致。图标资源另行实测：`/apple-touch-icon.png` 36,037 字节 `image/png`、`/icon-192.png` 40,932、`/icon-512.png` 283,192、`/favicon.png` 5,626、`/manifest.webmanifest` `application/manifest+json`，全部 HTTP/2 200。

## 7. 每日自动更新

- 位置 `scheduled-actions/📡-每日更新-ai-安全雷达站/`（`action.md` 57 行是完整作业指导）
- 每天北京时间 08:00（`flexible: true`，机器按 UTC 00:04 触发），下次 2026-12-09
- 流程：检索 24–48 小时 → `web_fetch` 核实一手原文 → 与四份数据去重 → 分流入 deals / signals → 补术语 → **在 `ai-security-updates.json` 插一条当日推送记录** → 构建 → 推 main + gh-pages → 轮询 `built` → curl 对字节
- 汇报：有新增一两句（几条新闻、几笔融资、几个术语 + 网址）；没新增静默 `[silent]`；失败说清卡在哪
- 最近一次：2026-12-08 08:04，新增 7 条动态、3 笔融资/并购、3 条术语，数据 172/82/53 → 175/89/56，线上 536,589 字节一致；当天的推送记录已补入 `ai-security-updates.json`（12-08 共 13 条、12-07 共 10 条）

## 8. 信息源清单（按库内真实外链统计）

口径：deals 与 signals 的 `source_url` + `source_urls` 全拉出来，共 **294 条外链条目、263 个唯一 URL、143 个不同域名**。下表数字是「出现在多少条记录里」（同一条记录同域名只算一次），57 就是 57 条情报拿它当出处。次数不等于可信度，但能看出实际靠谁吃饭。

**一手官方（公司博客 / 复盘 / 公告）**：crowdstrike.com 7（攻防实证、攻击链复盘、收购公告）、anthropic.com 4、openai.com 3、cyera.com 3、straiker.ai 3、invariantlabs.ai 3、aboutamazon.com 3、f5.com 3、paloaltonetworks.com 2、checkpoint.com 2、sentinelone.com 2、proofpoint.com 2、grayswan.ai 2、noma.security 2；hex.pm 1、perplexity.ai 1、status.perplexity.com 1、status.pipedream.com 1（事故复盘与状态页，最硬的一手）；saviynt.com、snyk.io、tenable.com、fortinet.com、redhat.com、a10networks.com、blogs.cisco.com、catonetworks.com、cloud.google.com、zscaler.com、ir.zscaler.com、newsroom.servicenow.com、blog.7ai.com、osler.com 各 1（融资/并购公告、法务解读、公司新闻室）。

**监管、政策与标准**：cac.gov.cn 4（网信办，中国 AI 合规原始口径）、digital-strategy.ec.europa.eu 3、ec.europa.eu 2（AI 法案、CRA 细则）、whitehouse.gov 2（行政令、ONCD 口径）、cnciipa.com 2（行业联盟站，登公安与国标类新规原文与解读）、labs.cloudsecurityalliance.org 2、gartner.com 2（预测，引用要注明不是事实）、nist.gov 1、csrc.nist.gov 1、enisa.europa.eu 1、euvd.enisa.europa.eu 1、cisa.gov 1、nsa.gov 1、ic3.gov 1、ncsc.gov.uk 1、gov.cn 1、npc.gov.cn 1。

**漏洞与代码库**：github.com 4（release 说明和 Security Advisory，很多漏洞没 CVE 编号只能看这里）、cve.org 1、vulncheck.com 1、bughunters.google.com 1、apiiro.com 1。

**权威与行业媒体**：securityweek.com **57**（全库第一信源，融资/并购/政策/事件都覆盖，转载少、日期准，最适合当「今天有没有这事」的索引）、bleepingcomputer.com 3、cnbc.com 3、thehackernews.com 2（核对时优先找它引用的原始报告）、siliconangle.com 2、stdaily.com 2（科技日报，中国官方科技口径）、infosecurity-magazine.com 1、helpnetsecurity.com 1、fortune.com 1、thenextweb.com 1、japantimes.co.jp 1、zaobao.com.sg 1（联合早报，东南亚/中国政策）、ithome.com 1、cls.cn 1、news.southcn.com 1、tech.cnr.cn 1、legal.gmw.cn 1（中文报道只当线索，回查原文）。

**融资媒体与公告分发**：prnewswire.com 10（一手新闻稿，金额投资方最全，但注意「公司自报」）、news.pedaily.cn 6、vc.pedaily.cn 5（投资界，中国融资最全，回查公司公告）、calcalistech.com 6（以色列安全公司几乎都在这里首发：Kora、QIZ、Kritt）、globenewswire.com 4、eu.36kr.com 4、163.com 3、finance.sina.com.cn 3、businesswire.com 2、news.qq.com 2、gunder.com 2（投资方/公关代理发的客户融资稿）、techcrunch.com 1、streetinsider.com 1、chinaventure.com.cn 1、einpresswire.com 1。

**中文行业媒体与长尾**：secrss.com、anquan419.com、qianxin.com、leadsec.com.cn、cyberserval.cn、ijiwei.com、chaincatcher.com、geiqia.com、startup.aliyun.com、eagleyun.com、theaiinsider.tech、insidersfeed.com、runtimewire.com、research.etr.ai、newsroom.ibm.com、research.ibm.com、blogs.microsoft.com、microsoft.com、simonwillison.net 等；剩下 **103 个域名各只出现 1 次**（公司官网、地方媒体、垂直博客），碰到就用，不作常规信源。

**需要排掉的二手翻炒站**：

| 站点 | 情况 | 怎么判 |
|---|---|---|
| `vestinger.com` | 2026-12-08 一天三条全是旧闻：MIND 7,200 万美元 B 轮（实际 2026-09-18）、Cyera 6 亿/120 亿估值（2026-09-22）、Daylight 8,000 万美元 B 轮（2026-11-12）。库里 0 条，正是排掉的结果 | 拿标题去搜原始日期 |
| `aimaoxian.com` | 首跑就发现两篇假「中国新规」，疑似 AI 编造。库里 0 条 | 查不到官方原文就不收 |
| 各类中文内容站 | 会把 1–3 个月前的并购/融资换标题重发 | 原文早于 48 小时窗口就不收 |

判断只有一条：**别信页面上的日期，拿标题去搜原始发布日**。超出 48 小时窗口、或官方站点查不到对应公告，一律不收；转载站只用来找线索，入库的是它引用的那一手链接。

补充：计划里点名过的 `nvd.nist.gov`、`govinfosecurity.com`、`dart.fss.or.kr`、`nhncloud.com`、`bauer-kahan.asmdc.org`、`scmp.com` 目前库里外链数都是 **0**——要么被后来的清理换掉了，要么从没入库。找源时可以用，别以为已经收录。

## 9. 硬口径

1. **只收资讯类**：不做线下活动、沙龙、会议推荐、课程广告。
2. **投融资只进 deals**：融资/并购新闻不在 signals 重复出现。
3. **安全事件和日常新闻统一标 `新闻`**：不新造「事件」标签（原名就叫「事件」，2026-12-07 改的）。
4. **标签平级**：政策 / 研究 / 新闻 / 观点 + 行业术语，不做折叠层级。
5. **更新至 = 库内最新条目日期**，不硬凑当天。
6. **金额不预换算**：JSON 存原币种，页面按 `USD_TO_RMB = 7.25` 折算，改汇率只改这一个常量。
7. **每条必须有一手出处**：`https://` 直链、实测 200（反爬 403 例外，见接手文档）。
8. **事实与研判分开**：`claim` 是原文，`impact` 是判断，页面上必须标出来。

## 10. 现状快照（2026-12-09 12:26 核过）

| 项 | 值 |
|---|---|
| 投融资 | 177 笔（2025 年 73 + 2026 年 104），强对标 20，国内 30 |
| 行业动态 | 98 条（2025 年 31 + 2026 年 67）；政策 28 / 研究 30 / 新闻 27 / 观点 13 |
| 行业术语 | 59 条 / 6 组 / 37 条高频 |
| 已注册模块 | 2（`me-v1`、`ai-v2`，都是 2026-12-05） |
| 外链 | 294 条 / 263 个唯一 URL / 143 个域名 |
| 构建输出 | `deals 177 / signals 98 / terms 59 / modules 2 / updates 3`，cover `2025-01 → 2026-12` |
| 页面 | 737,277 字节，MD5 `e4acf8ce97847616dd13fa69e1bcf3a6`（液态玻璃 2.0 + 速览条 + VISUAL V4 装饰层） |
| 线上 | HTTP 200，字节与 MD5 与本地一致 |
| 站点产物最新 commit | 见 git log（2026-12-09 13:1x「首页视觉 V4：光纤数据流光束 + 三维椭圆光环 + 精密锁定仪 + 极客卡片暗纹」） |

## 11. 还开着的事

- **小程序同步停了**：App 内小程序 `5482cc4d-0ebf-4054-aea1-4c3dc4d1c5ce` 有 100 条不同外链上限，停在 2026-12-06 那一版，下线还是精简等他定。网页版不受限。
- **待补录 4 笔融资**：Corma（约 1.25 亿美元 A 轮）、Hardshell（500 万美元种子）、Cloudflare 收购 Varlock、来源存疑的 Glow。
- **待补录 3 条情报**：Atos ARTEX 拉美报告、NYT 报道中国关联黑客攻 CIA 非密系统/NCIC/农业部、Bloomberg 报道欧盟拟查 OpenAI/Anthropic。
- **Cloudflare 的 Always Use HTTPS 没开**：`http://` 仍直接 200 不跳，发链接统一用 `https://`。

维护操作、踩坑记录、验证清单见 `research/HANDOVER.md`。
