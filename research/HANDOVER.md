# 接手文档 · AI 安全 2025–2026 投融资与战略动态

写给下一个接手的 AI。这份不是介绍，是交接单：怎么跑、哪里会炸、哪些东西动了会出事。项目全貌见 `research/PROJECT.md`，本文只讲「怎么干活」。

流水线一句话：**改 JSON → 跑 `build_page.py` → 复制到部署仓 → 推 main + gh-pages → 等 Pages built → curl 对字节**。没有别的魔法。

## 0. 三十秒版

- 线上：<https://ai.neomingze.ccwu.cc/>，纯静态单文件，737,277 字节，MD5 `e4acf8ce97847616dd13fa69e1bcf3a6`（2026-12-09 13:10，首页 VISUAL V4 装饰升级版）
- 数据：`research/` 下四份 deals/signals JSON（177 / 98）+ 术语（59）+ 推送日志 `ai-security-updates.json`（3 期）+ `modules/*.html`（2 个已注册）
- 构建：`python3 research/build_page.py`，输出统计行必须等于 `deals 177 | signals 98 | terms 59 | modules 2 | updates 3`
- 部署仓：`/workspace/.deploy-gh-pages`，远端 `mglongbest4-ui/ai-security-radar-2026`；仓库根 `README.md` 只放 `main`，**别撒到 `gh-pages` 网站根目录**
- 每日 08:00 自动跑：`scheduled-actions/📡-每日更新-ai-安全雷达站/`，别手动改它的 schedule

## 1. 五分钟上手

```bash
cd /workspace
python3 research/build_page.py /tmp/t.html    # 先试跑，不覆盖正式页面
python3 research/build_page.py               # 确认没问题再写正式文件
```

期望输出（2026-12-09 12:26 实测）：

```
written: research/ai-security-2026.html | html bytes: 737277 | deals: 177 | signals: 98 | terms: 59 | modules: 2 | updates: 3 | cover: 2025-01 → 2026-12 | years: 2025–2026
```

对着四件事看：

1. `deals 177 / signals 98 / terms 59` 是否等于 JSON 实际条数；
2. `modules 2` 是否等于 `build_page.py` 里 `MODULES` 的条数；`updates 3` 是否等于 `ai-security-updates.json` 里 `updates` 的条数；
3. `cover` 是否为 `2025-01 → 2026-12`（随最新条目日期变）；
4. 有没有抛 `未替换的占位符: __XXX__`——抛了就是模板或脚本被改坏，别往下走。

想看条数自己数一遍：

```bash
python3 -c "import json;f=lambda p:json.load(open('research/'+p,encoding='utf-8'));print(len(f('ai-security-2025-deals.json'))+len(f('ai-security-2026-deals.json')),len(f('ai-security-2025-signals.json'))+len(f('ai-security-2026-signals.json')),len(f('ai-security-glossary.json')['terms']))"
```

条数对得上才碰部署。对不上先查是不是少读了一份 JSON，或 `MODULES` 里新加的版本没放正文文件。

## 2. 目录地图

| 路径 | 是什么 | 能不能改 |
|---|---|---|
| `research/ai-security-2025-deals.json`、`-2026-deals.json` | 投融资/并购，纯数组 | 可以，只追加 |
| `research/ai-security-2025-signals.json`、`-2026-signals.json` | 行业动态，纯数组 | 可以，只追加 |
| `research/ai-security-glossary.json` | 术语库，`meta` + `categories` + `terms` | 可以，字段名固定 |
| `research/ai-security-updates.json` | 首页「更新」通知的推送日志，`meta` + `updates`（日期/摘要/id） | 可以，只在最前面追加当天一条 |
| `research/modules/*.html` | 「我的情况」「AI 分析」正文片段 | 可以，只加不删 |
| `research/template_v2.html` | 6,673 行 v2 UI 模板，用户自己改过 | **只读**，见第 3 节 |
| `research/build_page.py` | 216 行构建脚本 | 只在加模块时动 `MODULES` |
| `research/make_icons.py` | 92 行图标脚本，从红盾原图出全套尺寸 | 换 logo 时改源图再跑它 |
| `research/assets/` | 红盾源图与网页用图（`shield-logo-alt.png` 源图、`shield-logo.png` 1024、`shield-emblem.webp` 512 首页徽章、`shield-crest.webp` 128 左上角） | 可以，换图先换 `shield-logo-alt.png` |
| `research/preview/` | 各尺寸实测截图（390×700 / 390×844 / 1440×900，暗夜与瓷白） | 可以，每次改 UI 后重拍 |
| `research/ai-security-2026.html` | 构建产物，602,717 字节 | 只由脚本生成，不手改 |
| `.deploy-gh-pages/` | 部署仓 clone（`index.html`、`apple-touch-icon.png`、`icon-192/512.png`、`favicon.png`、`manifest.webmanifest`、`CNAME`、`.nojekyll`、`research/*.md`） | 只放产物，提交前看清 diff |
| `scheduled-actions/📡-每日更新-ai-安全雷达站/` | 每日任务定义 `action.md` | 改之前先问 |
| `research/modules/ai-analysis-2026-12-05-v1.html`、`-v2.html` | 早期版本，**未注册、不上线** | 别删别当现役 |

提醒：目录里 4 个模块文件只有 2 个被 `MODULES` 引用（`me-2026-12-05-v1.html`、`ai-analysis-2026-12-05.html`）。判断哪份上线只看注册表，不要看文件名里的 v1/v2。

## 3. 绝对不能碰的

1. **模板里的数字和日期**：`template_v2.html` 只放占位符和 JS 逻辑，首页的「更新至」「N 家强对标」「N 条术语」「披露资本」全是现算。往模板里写死任何统计数字，第二天自动更新就露馅。
2. **手机端胶囊不要横滑**：筛选栏（顶部标签、轮次/年份/动态类型/术语分组）在手机宽度必须 `flex-wrap` 紧凑换行、滑块隐藏。**不要把 `overflow-x: auto` 加回这些容器**——龙哥明确说过不要左右滑动。
3. **不要预先换算金额**：JSON 的 `amount` 照原文（美元、人民币、`未披露`），换算只在页面里按 `USD_TO_RMB = 7.25` 做。改汇率只改模板里那一个常量。
4. **不要改术语字段名**：`id / term / en / cat / hot / plain / use / src`，转换是构建脚本的活。改字段名 = 术语页整块空白。
5. **不要重写渲染逻辑来加一期版本**：加版本 = `MODULES` 加一行 + 放一个 HTML 文件，够了。
6. **不要往 `gh-pages` 推文档或源码**：那个分支只放 `index.html`、`CNAME`、`.nojekyll`，多任何文件都会触发站点重建甚至 404。
7. **不要用 `git add -A` 推部署仓**：只 `git add index.html`（或明确点名文件），避免把临时页面、测试产物带上线。
8. **推送日志只加 id、不抄正文**：`ai-security-updates.json` 里只写 `date` / 一句话 `summary` / 三类 `id` 列表。把正文复制进去，第二天改数据就得改两处；引用了不存在的 id，构建会打「引用的… id 不存在，已过滤」，只会滤掉那条，不会报错。

## 4. 日常操作手册

### A. 加一条行业动态

1. 用 `web_fetch` 打开候选原文，确认**发布日期在 48 小时内**、正文能读到、链接是 `https://`。
2. 和四份 JSON 的 `title`、`company`、`source_url` 比对去重（同一事件换个说法也算重复）。
3. 往 `research/ai-security-2026-signals.json` **数组开头**插一条（页面对 `date` 排序，位置不影响，但开头好读）：

```json
{"id":"s0xx","date":"2026-12-08","type":"新闻","title":"一句话把事说完",
 "org":"机构（可带背景括注）","claim":"原文说了什么，只写事实，不掺判断",
 "impact":"对做政企/AI 安全怎么用，是判断","is_analysis":true,
 "source_url":"https://…一手链接","source_urls":["https://…第二出处"],"confidence":"verified"}
```

`type` 只能 `政策` / `研究` / `新闻` / `观点`；安全事件一律 `新闻`。没有一手正文就写 `"confidence":"reported"`，别硬标 `verified`。

### B. 加一笔投融资

往 `research/ai-security-2026-deals.json` 插一条，最少这些字段：

```json
{"id":"d0xx","date":"2026-12-08","company":"公司名","country":"美国","region":"美国",
 "round":"A轮","amount":"US$40M","amount_usd_m":40,"valuation":"未披露",
 "investors":["某某（领投）"],"one_liner":"一句话是什么",
 "description":"做了什么、怎么卖、客户是谁","team":"团队背景",
 "source_url":"https://…","confidence":"verified"}
```

`amount` 用原币种原文；人民币金额也要填 `amount_usd_m`（按当天口径折算），否则进不了合计。投融资**只进 deals**，不要在 signals 里再写一条。

### C. 加术语

1. 从当天新条目里挑真正会被客户问到的词，先和 `glossary.json` 的 `term`、`en` 去重。
2. 追加到 `terms`：`cat` 必须用已有分组 id（`attack / offense / product / identity / aisec / gov`）；`plain` 说「是什么」，`use` 说「对政企/AI 安全有啥用」，各 1–2 句大白话；`src` 要实测 200。
3. 同时把 `meta.count` 改成实际条数（`meta.updated` 改成当天）。这两项不参与页面统计，但对外文档会引用。

### D. 加一期「我的情况 / AI 分析」

1. 正文写进 `research/modules/me-2026-12-08.html`（或 `ai-analysis-2026-12-08.html`），用片段格式：`<h3 class="sec"><span class="idx">01</span>标题</h3>` + 段落，不要 `<html>/<body>`。
2. 在 `build_page.py` 的 `MODULES` 加一行：`{"id":"me-v2","tab":"me","date":"2026-12-08","version":"","title":"2026-12-08 现状","kicker":"…","summary":"…","file":"research/modules/me-2026-12-08.html"}`。
3. 日期新的自动排最上、成为「最新版」；`id` 里带版本号但页面不显示版本对比，旧版保留。

### E. 记一条首页推送通知（当天有新增就做）

往 `research/ai-security-updates.json` 的 `updates` 数组**最前面**插入一条：

```json
{"date":"2026-12-09","summary":"一句话说清今天新增了什么（大白话，别堆黑话）",
 "deals":["d065"],"signals":["s059","s060"],"glossary":["新术语id"]}
```

- `deals` / `signals` / `glossary` 里只放 **id**（术语 id 是 `glossary.json` 里 `terms[].id`），顺序随意；某一类没有就写 `[]` 或省掉。
- 首页「更新」按钮的红点 = 最新一条的日期比用户看过的那天新；总数 = 三类 id 条数之和。点开看过最新一天，红点自动消退，不用管。
- 当天一条都没新增就不插记录；不要为了凑红点写空记录。

## 5. 构建 → 部署 → 验证

```bash
cd /workspace
python3 research/build_page.py                                     # 统计行对账
grep -c '__' research/ai-security-2026.html                        # 必须是 0
cp research/ai-security-2026.html .deploy-gh-pages/index.html
cd .deploy-gh-pages
git fetch origin && git status -sb                                 # 确认没落后远端
git add index.html && git commit -m "每日更新 2026-12-09：…"
git push origin main                                               # main 上多一个 README.md，留给仓库首页
git branch -f gh-site origin/gh-pages                              # gh-pages 只收站点文件
git checkout gh-site
git checkout main -- index.html
git commit -m "每日更新 2026-12-09：…"
git push origin gh-site:gh-pages
git checkout main && git branch -D gh-site
gh api repos/mglongbest4-ui/ai-security-radar-2026/pages --jq '.status'   # 轮询到 built
curl -sL https://ai.neomingze.ccwu.cc/ -o /tmp/live.html -w '%{http_code} %{size_download}\n'
md5sum /tmp/live.html research/ai-security-2026.html
```

- **不要再 `git push origin main:gh-pages`**：仓库根 `README.md` 只属于 `main`，`gh-pages` 根目录就是网站，一条命令推过去会让线上多出 `/README.md`。推完用 `curl -s -o /dev/null -w '%{http_code}' https://ai.neomingze.ccwu.cc/README.md` 确认是 404。
- 两边都改 `index.html` 时，`gh-site` 那条分支上的 `git commit` 是拿 `main` 的 index.html 覆盖一版；如果文件没变（与 gh-pages 一致）则无东西可提交，直接跳过 gh-pages 推送即可。

- Pages `errored`：先查 `CNAME`、`.nojekyll` 还在不在，再看 `index.html` 是否为空。
- 字节/MD5 不一致：等 1–2 分钟重测（CDN 回旧缓存），别立刻重推。
- 推完 `git pull --rebase` 再干活，避免把龙哥手动推的改动冲掉；**永远不要 `push --force`**。

## 6. 踩过的坑（现象 → 正确做法）

1. **中文站把旧闻翻炒成新闻**：2026-12-08 一天排掉 6 条——CrowdStrike 收购 Fiddler（US$400M）/Dreadnode（US$95M）实为 11-03；Cyera 4 亿实为 09-22；公安部三所「智信」实为 10-28；Salt Security「MCP OAuth 一键接管」原文 12-01；DoorDash「AI 工具攻破」12-03/04；Afwind 收 Agis US$30M 原文 9-23。**做法：拿标题搜原始发布日，超 48 小时不入库**，别信页面日期。
2. **`perplexity.ai`、`techcrunch.com` 对 curl 返回 403**：反爬，不是死链。用浏览器打开正文确认可读即可收录；拿不准就换一手公告当 `source_url`，把 403 链接放 `source_urls`。
3. **术语 JSON 被改结构**：曾有人把 `cat` 改成嵌套分类，页面术语整块空白。**做法：保持 `id/term/en/cat/hot/plain/use/src`，转换交给 `glossary_for_page()`**。
4. **新模块不显示**：九成是没在 `MODULES` 注册，或 `file` 路径写错。构建不会报错，只是列表里没它——看统计行的 `modules` 数。
5. **小程序外链上限**：App 内小程序 `5482cc4d-0ebf-4054-aea1-4c3dc4d1c5ce` 限制 100 条不同外链，已停在 2026-12-06 那一版。网页版全量收录不受影响；要不要下线或精简，**等龙哥定**，别自行改。
6. **用户自己改 UI 后会发回新 HTML**：不能直接把他的文件当模板上线，否则每天 08:00 会用旧模板覆盖。**做法：把新 UI 的结构、CSS、交互合进 `template_v2.html`，数据仍走占位符**，然后核对条数、外链、JS 引用元素一个不少。
7. **首页几处日期/数字曾被写死**：他在 2026-12-08 的改版里有几处是硬编码，已改成现算。**做法：凡是统计值都必须来自数据变量**，别在 HTML 里写「175」「53」这种数字。
8. **`⌘K` 搜索曾不重置「★ 强对标」筛选**：在强对标筛选下点开一条非强对标项目，列表被筛住、详情打不开。修复逻辑在 `renderCmdResults` 跳转前清空全部筛选，别回退。
9. **iPhone 桌面图标不生效**：iOS 只认 `href` 指向**真实 PNG 文件路径**的 `<link rel="apple-touch-icon" sizes="180x180">`（data URI、webp、SVG 都不行），而且必须 180×180、**不透明、不预切圆角**（iOS 自己用 squircle 裁，预切会在四角留黑边）。页面上展示的徽章才是 base64 webp 内联；图标文件必须随 `index.html` 一起待在部署仓根目录，否则「添加到主屏幕」会回退成网页缩略图。改完用 `curl -sI https://ai.neomingze.ccwu.cc/apple-touch-icon.png` 看 `200 + image/png`。
10. **换红盾图的正确顺序**：`research/assets/shield-logo-alt.png` 换图 → `python3 research/make_icons.py`（自动裁中心 1000px、出 180/192/512/64 与两张内联 webp、写 manifest）→ `python3 research/build_page.py` → 把 `index.html` 和五个图标文件一起提交推送。只换其中一步会出现「首页是新盾、桌面图标还是旧盾」。
9. **Google Fonts 直连国内首屏可能卡**：模板引了外链字体，弱网下首屏闪一下。改成本地字体会更快，但属改版范畴，先问他。
10. **手机首页一屏全显（2026-12-08 晚定）**：首页删掉了大标题和导语；≤620px 卡片改 2×2、`pc-desc` / 右下箭头 / 页脚在手机端隐藏，统计条 2×2（`.m-k` 上、`.m-v` 下，每行 `white-space: nowrap`，否则「披露资本 4,784 亿元」会折字）。目标：iPhone 390×700 首屏看完四张卡（现有实测四卡底边 610px）。**别把这些样式改回单列或把长描述塞回手机端**，改完拿 390×700 量一次 `getBoundingClientRect().bottom`。
11. **他名下另有一个公开仓库，曾把 `.env` 带进 git 历史**：处置状态需向他本人确认，接手者不要自行处理，也不要写进任何公开文档、报告或提交信息。
12. **液态玻璃 2.0 的样式块（2026-12-09 加）**：`template_v2.html` 的 `<style>` 末尾夹在两个标记 `/* ==== LIQUID GLASS 2.0 START ==== */` 与 `/* ==== LIQUID GLASS 2.0 END ==== */` 之间，是整站玻璃质感与回弹动效的唯一入口——改观感只改这一段，别去动前面的旧规则（旧规则被它覆盖）。三条硬规矩：① **滤镜（`filter: url(#lgWave)`）只允许挂 `.lg-refract` 这种纯背景层**，挂到含文字的节点上中文小字就会糊；② 只改 `transform / opacity / box-shadow / background`，**不许改 padding、margin、border-width 和字号**，一改 390×700 首屏就会溢出（基线：内容底边 686px / 700）；③ `prefers-reduced-motion` 降级规则必须留着，过冲全关。
13. **首页不许再垂直居中（2026-12-09 定）**：`#view-home` 一旦用回 `justify-content: space-between` 加 `.home-center { margin: auto 0 }`，iPhone 15/16 Pro Max 这种长屏顶上就会空出一大块（龙哥真机截图 `IMG_4651` 的原问题）。现在的做法是 `flex-start` + 主视觉里 4 个 `.hc-gap` 弹性留白（`max-height: 30px`）把多余高度平摊到四道缝里。**调布局时别把 .hc-gap 删了或把 max-height 放大到 40px 以上**，否则又会在某一处堆出黑空。
14. **今日情报速览条（2026-12-09 加）**：首页顶栏正下方的 `#intel-brief`，文案全部由 `initIntelBrief()` 从 `UPDATES[0]` 现算（日期 / 新增条数 / 当天第一条动态标题），**千万不要把它写成写死文案**，否则每日 08:00 加了新数据它不会变。改推送日志的 `summary` 不会影响速览条（它优先用当天第一条行业动态标题），所以当天有动态时「重点」以动态标题为准。没有推送记录时它自己隐藏（`bar.hidden = true`），不需要手动删节点。

15. **VISUAL V4 装饰层（2026-12-09 13:10 加，已整段取代 V3）**：`template_v2.html` 的 `<style>` 最末尾夹在 `/* ==== VISUAL V4 … START ==== */` 与 `/* ==== VISUAL V4 END ==== */` 之间，是首页装饰的唯一入口（旧的 VISUAL V3 段落已经整段替换掉，模板里不再有两套装饰规则）。四条硬规矩：① **一个盒模型尺寸都不许改**，包括 padding / margin / border-width / 字号 / 栅格；390×700 基线是口号底边 686px、`scrollWidth` 390，改完拿 `tmp/shoot_v4.py` 量一次；② **`.hero-emblem` 是 `z-index:-1`**，光环、暗池、雷达才能从速览条和胶囊的玻璃后面透出来；改回 `z-index:auto` 环就会压字；③ 光环由「`.ef-orbit`（-14° 椭圆）+ `.ef-orbit-ring`（SVG 描边渐变）+ `.ef-spark` 星点 + `.ef-orbit-dash` 虚线外轨」四件组成，**任何一件的宽度超过 300% 都会在窄屏撑出横向滚动**（`.ef-pool` 曾是 430%，在 393 宽撑到 399、430 宽撑到 443，已收到 296%）；④ 四张卡图案一律 `pointer-events:none`、`z-index:0`、各自带方向遮罩，文字层 `z-index:1`，**别把图案挪进 `.pc-body` 或提高层级**，也别去掉遮罩——去掉就会压标题和页脚；二级页面用 `html[data-view="workspace"]` 把光纤降两档，改的时候别删这条。

16. **本机没有 Playwright 的系统库（2026-12-09 遇到）**：新容器里 `chromium_headless_shell` 会报 `libnspr4.so: cannot open shared object file`。已经预装了一套到 `/workspace/.browserlibs`（Debian trixie 的 deb 解包 + Noto CJK 字体），截图脚本 `tmp/shoot_v4.py`、`tmp/dbglayers` 系列都先 `import pwenv` 设好 `LD_LIBRARY_PATH` / `FONTCONFIG_FILE` / `PLAYWRIGHT_BROWSERS_PATH` 再启动；换机器后若又报缺库，照 `tmp/pwenv.py` 里的变量重建即可，别去 apt 装（容器里是普通用户、也没有 sources.list）。

## 7. 验证清单（每次上线前勾一遍）

- [ ] `python3 research/build_page.py` 统计行 = JSON 实际条数（deals / signals / terms / modules）
- [ ] 四份主数据能被 `json.load` 解析，无尾逗号、无 BOM
- [ ] 生成的 HTML 里 `grep -c '__'` = 0（无残留占位符）
- [ ] 内嵌五块 JSON（DEALS / SIGNALS / MODULES / GLOSSARY / UPDATES）都能在浏览器控制台 parse
- [ ] 首页「更新」按钮有红点/`+N`（有未看的当天推送时），点开先只列日期，点某一天才展开明细，点明细能跳到对应条目；手机 390px 下三个按钮一行、无横向滚动
- [ ] 新增条目在页面上能展开，三段（事实 / 研判 / 出处）齐全，外链能点开
- [ ] 首页「更新至」= 库内最新条目日期，没有硬凑当天
- [ ] 手机 390×700 一打开：顶栏 + 速览条 + 红盾 + 更新胶囊 + 4 项统计 + 4 张模块卡 + 口号全部在首屏（基线：口号底边 686px）；「披露资本 4,784 亿元（$66.0B）」不折字、无横向滚动
- [ ] 首页速览条显示的是 `UPDATES[0]` 那一天（日期 / 条数 / 重点标题），点一下直接落到当天明细；把 UPDATES 清空后它整条消失、不留空框
- [ ] 顶栏与红盾之间没有大块空档（393×852 实测 12px，改完拿 `getBoundingClientRect()` 量一次）
- [ ] 首页装饰没压字：速览条、红盾、更新胶囊、统计条、四卡、口号之间不互相遮挡（光环/雷达只能从玻璃后面透出来；点阵地球必须让开「N 条 · N 术语」胶囊与页脚）
- [ ] 首屏截图对一遍暗/瓷两套：`393×852`、`390×700`、`1440×900` 都无溢出、无糊字（脚本 `tmp/shoot_v4.py`，出图前缀 `research/preview/v4home-*`、`v4zoom-*`、`v4cards-*`）
- [ ] `gh api …/pages` 为 `built`，`curl` HTTP 200、字节与 MD5 与本地一致
- [ ] `git status` 里只有该提交的文件，没有临时页面、日志、备份

## 8. 交接边界

推 GitHub、改定时任务、动他的账号，都是要动他东西的动作。按他选的「仅在需要时询问」：**可以准备到只差点一下，但要他点头才做**。

- 可以直接做：读数据、写 JSON、跑构建、查原文、核对线上、写文档草稿。
- 要先问：推 `main` / `gh-pages`、改 `action.md` 或 schedule、改模板样式、删条目、动小程序。
- 花钱、打电话、登他账号：一律先问，准备好方案和风险再说。
- 他改 UI、发文件过来时：先核对数据一条不丢、外链一条不少，再合进模板；别抢着替他改样式。

## 9. 口径小词典

| 词 | 意思 |
|---|---|
| 强对标（★） | `benchmark: true`，对标我们某一阶段、能抄动作的案例，目前 20 家 |
| 披露总额 | 只累加有 `amount_usd_m` 的 157 笔 → US$66,083.8M ≈ 4,791 亿元，不是赛道规模 |
| `verified` / `reported` | 打开过原文正文 / 只有媒体转述 |
| `is_analysis` | `impact` 是研判不是事实；98 条全 `true` |
| 「更新至」 | 全库最新条目日期（现为 2026.12.08），不是构建日期 |
| 平级标签 | 政策 / 研究 / 新闻 / 观点 / 行业术语同层级切换，不是上下级折叠 |
| 未披露 | 金额或估值没有公开数字，写 `未披露`，不要留空、不要估 |

## 10. 还没定的事（别自作主张）

- 小程序下线还是精简（100 条外链上限，停在 2026-12-06）。
- 待补录 4 笔融资：Corma 约 1.25 亿美元 A 轮、Hardshell 500 万美元种子、Cloudflare 收购 Varlock、来源存疑的 Glow。
- 待补录 3 条情报：Atos ARTEX 拉美报告、NYT 中国关联黑客攻 CIA 非密系统/NCIC/农业部、Bloomberg 欧盟拟查 OpenAI/Anthropic。
- Cloudflare 的 Always Use HTTPS 没开，`http://` 仍返回 200；发链接统一 `https://`。

摸不准就去看 `research/PROJECT.md` 的栏目与字段说明；还摸不准，把现状、证据和两个备选方案一起交给主智能体，让龙哥拍板。
