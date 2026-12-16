# 项目接手包 · 网安战略情报（AI Security Radar 2026）

> 写给下一个接手的 AI。按《项目接手规范》（共享记忆 `NEO-STANDARD-HANDOVER-20261216` 及补充规范 `-B`）的七项组织：项目说明 / 资产清单 / 账号与授权 / 运行方式 / 备份方式 / 踩坑与经验 / 待 Neo 拍板事项。读完这一份，就能从零把这套东西跑起来。
>
> **本文最后核验时间：2026-12-16 21:00（北京时间）**，所有数字都是当场用命令核过的，没有估。数字每天在长，动手前先跑一次构建看统计行。
>
> 流水线一句话：**改 JSON → 跑 `build_page.py` → 复制成 `index.html` → 推 `main` 与 `gh-pages` → 等 Pages built → curl 对字节与 MD5**。没有别的魔法。

## 当前基线（2026-12-16 核验）

| 项 | 值 |
|---|---|
| 线上页面 | <https://ai.neomingze.ccwu.cc/> HTTP 200，**924,344 字节**，MD5 `68079d2e69058e2eaedc6d44487b6bdf` |
| 构建统计行 | `deals: 187 \| signals: 148 \| terms: 84 \| modules: 2 \| updates: 10 \| cover: 2025-01 → 2026-12 \| years: 2025–2026` |
| 投融资 | 187 笔（2025 年 73 / 2026 年 114）；★ 强对标 20 家；国内 30 / 海外 157；163 笔有金额，合计 US$66,843.8M ≈ **4,846 亿元** |
| 行业动态 | 148 条（2025 年 31 / 2026 年 117）：新闻 54 / 研究 42 / 政策 39 / 观点 13 |
| 行业术语 | 84 条 / 6 组（attack 21、offense 17、aisec 16、identity 15、product 8、gov 7），其中 58 条标「高频」 |
| 长文版本 | 2 篇（`我的情况` me-v1、`AI 分析` ai-v2，均为 2026-12-05） |
| 推送日志 | 10 期（最新 2026-12-16，最早 2026-12-07） |
| 库内最新条目日期 | 2026-12-15（「更新至」取的是条目日期，不是构建日，属正常） |
| 仓库 | `mglongbest4-ui/ai-security-radar-2026`（public，默认 `main`，站点走 `gh-pages`），`main` 最新提交 `dccc4c0` |
| 定时任务 | 每天 08:00（北京时间，即 00:00Z，`flexible: true`）自动更新并部署，已连续运行到 2026-12-16 |

---

## 一、项目说明

**一句话**：把 2025–2026 年全球 AI 安全领域的钱流向（投融资/并购）、行业信号（政策/研究/新闻/观点）和行业术语，收成一份打开就能翻的公开情报站；每条都能点开一手原文，事实与研判分开标。

- **干什么**：四块内容——投融资图谱、行业动态与术语、我的情况、AI 分析建议，做成一个纯静态单文件网页（HTML + 内联 CSS/JS/数据，无后端），每日 08:00 自动增补并上线。
- **负责人**：内容与维护由**泡菜**（Neo 的助手）承担；资产主权人是 **Neo（龙哥）**；没有第二负责人。
- **现状**：已上线、已公开、每日自动更新稳定；「我的情况 / AI 分析」仍是 2026-12-05 那一版，没新增；小程序同步已停（见第七节）。
- **下一步**：① 每日 08:00 继续增补；② 等 Neo 拍板第七节 5 件事；③ 有新一期「我的情况 / AI 分析」时按附录 A-D 加模块。
- **验收标准**：Neo 的验收就一句「**内容我会去看原文的**」——每条都要有能点开的原始出处，不许死链、不许编造、不许把旧闻重发当新闻；页面全量收录、不做裁剪；金额人民币为主、括号保留原美元。

上线身份与观感：站名「网安战略情报」，暗夜红盾 Logo，口号「铁血丹心，AI 护国」，视觉基调「顶级液态玻璃 × 硬核极客战略情报终端」。这套站是 Neo 拿去参加全球网页设计大赛的作品，他的要求是「精雕细琢」「做成作品级」。改任何视觉前先读第六节，别把已经调好的东西改回去。

## 二、资产清单

四处落点，**只记位置，不含任何密钥值**：

| 类型 | 位置 | 说明 |
|---|---|---|
| 线上 | <https://ai.neomingze.ccwu.cc/> | 纯静态单文件，GitHub Pages 托管 |
| 代码仓库 | GitHub `mglongbest4-ui/ai-security-radar-2026`（public） | `main` = 源码 + 数据 + 文档 + 站点产物；`gh-pages` = **只有**站点产物 |
| 本地部署仓 | `/workspace/.deploy-gh-pages`（就是该仓库的 clone） | 所有推送都从这里发；`main` 检出状态 |
| 本地数据与源文件 | `/workspace/research/` | 数据 JSON、模板、构建脚本、模块正文、红盾图源 |
| 定时任务 | `scheduled-actions/📡-每日更新-ai-安全雷达站/action.md`（副本见 `research/automation/action.md`） | 每天 08:00 的定义正文 |
| 云盘备份 | Google Drive `我的云端硬盘 / Muse 备份 / 统一资料库 / 01-项目 / AI+网络安全-泡菜/` | 交接文档 + 整包 zip；文件 ID 与字节数见第五节 |
| 域名解析 | Cloudflare 区域 `neomingze.ccwu.cc`，`ai` 记录 → GitHub Pages，橙云 Proxied，SSL `Full` | 见第三节 |

仓库 `main` 分支的文件清单（2026-12-16 之后）：

```
index.html                        924,344 B  站点产物（= research/ai-security-2026.html 构建结果）
apple-touch-icon.png / icon-192.png / icon-512.png / favicon.png
manifest.webmanifest  CNAME  .nojekyll
README.md                          仓库门面（只属于 main，绝不进 gh-pages）
research/
  template_v2.html                281,279 B  页面模板（结构/CSS/JS，数据走占位符）
  build_page.py                     9,696 B  构建脚本：JSON + 模板 → 单文件页面
  make_icons.py                     3,873 B  从红盾源图出全套图标
  ai-security-2025-deals.json      87,796 B  2025 投融资 73 笔
  ai-security-2026-deals.json     158,036 B  2026 投融资 114 笔
  ai-security-2025-signals.json    34,739 B  2025 动态 31 条
  ai-security-2026-signals.json   249,990 B  2026 动态 117 条
  ai-security-glossary.json        59,828 B  术语 84 条 / 6 组
  ai-security-updates.json         10,051 B  推送日志 10 期
  deals_gap_2025_2026.json         48,837 B  2025–2026 融资缺口盘点（待补录候选，不是上线数据）
  modules/                        4 个正文片段（2 个已在 MODULES 注册）
  assets/                         6 张红盾源图（原图 1.6MB/1.7MB + 网页用 webp/png）
  archive/                        历史脚本存档（_apply_YYYY-MM-DD.py 每日增量补丁、_build_2025_*.py、build_data.py），**不要再跑**
  automation/action.md            定时任务正文副本（每天 08:00 那一份）
  PROJECT.md                      项目说明：页面结构、数据字段、统计口径
  HANDOVER.md                     本文
```

本地 `/workspace/research/` 还多两样**不上库**的东西：`preview/`（163MB 各尺寸实测截图，属于 QA 产物）和 `__pycache__/`。`research/ai-security-2026.html` 是构建产物，仓库里以根目录 `index.html` 出现，不在 `research/` 下重复存一份。

## 三、账号与授权

| 环节 | 用谁的身份 | 现在的状态 | 接手人需要 Neo 给什么 |
|---|---|---|---|
| GitHub 推送 | 泡菜的 GitHub 连接，账号 `mglongbest4-ui` | `git`/`gh` 已登录，无需任何 token；建仓权限在 Neo 手上（连接本身建不了仓库） | 新 AI 用自己的连接时，Neo 到 <https://github.com/apps/pickle/installations/new> 把这个仓库授权给它；否则只读 |
| GitHub Pages | 同上，仓库 Settings → Pages 源分支 `gh-pages` | `built`，自定义域名 `ai.neomingze.ccwu.cc` | 改 Pages 设置需要 web 界面，Neo 的账号 |
| Cloudflare DNS / 证书 | Neo 的 Cloudflare 账号（登录由他本人完成，验证码由他在手机上给） | `ai` CNAME 橙云 Proxied，SSL 模式 `Full`，边缘证书 `*.neomingze.ccwu.cc`（Let's Encrypt，2026-12-02 → 2027-03-02） | 要改解析或 SSL 时让 Neo 登录，泡菜只做设置动作 |
| 域名注册 | Neo（DNSHE，`neomingze.ccwu.cc` 十年免费，到 2036-12-02） | 正常 | 续期/转移只有他能做 |
| Google Drive 备份 | 泡菜的 `google_workspace` 连接，账号 `mglongbest4@gmail.com` | 可读可写 `Muse 备份/统一资料库/01-项目/AI+网络安全-泡菜/` | 新 AI 需要 Drive 连接授权，或让泡菜继续代备 |
| 定时任务 | 泡菜（本机 `scheduled-actions/`） | 每天 08:00 跑，最近一次 2026-12-16 08:03 | 换人接手要在自己的环境重建这个定时任务，见第四节 |

授权口径（Neo 选的是「仅在需要时询问」）：读数据、写 JSON、跑构建、查原文、核对线上、写文档草稿可以直接做；**推 `main` / `gh-pages`、改 `action.md` 或定时设置、改模板样式、删条目、动小程序**要先问他；花钱、打电话、登他账号一律先问。2026-12-16 这次「补齐备份与接手包」是他明确授权的，所以这次推送是照令执行。

## 四、运行方式

### 定时任务

- 位置：`scheduled-actions/📡-每日更新-ai-安全雷达站/action.md`（同一份正文的副本在仓库 `research/automation/action.md`，改的时候两边一起改，别只改仓库里那份）。
- 频率：每天北京时间 08:00（UTC 00:00），`flexible: true`；2026-12-06 14:51 注册，已连续跑到 2026-12-16。
- 它做什么：检索过去 24–48 小时的 AI 安全一手信息（攻防漏洞 / 政策合规 / 投融资并购）→ 用 `web_fetch` 核实原文与 `https://` 直链 → 与现有数据去重 → 分流进 deals / signals / glossary → 当天有新增就往 `ai-security-updates.json` 最前面插一条推送记录 → 跑 `build_page.py` → 复制成 `index.html` → 推 `main` 与 `gh-pages` → 等 Pages `built` → curl 对字节与 MD5 → 发一两句汇报（无新增则静默）。
- 它**不做**什么：不改模板样式、不改统计口径、不推荐线下活动/沙龙/会议、不补录旧闻。

### 手动跑一次（新接手人的第一步）

```bash
cd /workspace
python3 research/build_page.py /tmp/t.html    # 先试跑，不覆盖正式页面
python3 research/build_page.py                # 确认没问题再写正式文件
```

期望统计行（2026-12-16 实测）：

```
written: research/ai-security-2026.html | html bytes: 924344 | deals: 187 | signals: 148 | terms: 84 | modules: 2 | updates: 10 | cover: 2025-01 → 2026-12 | years: 2025–2026
```

自己数一遍条数对账：

```bash
python3 -c "import json;f=lambda p:json.load(open('research/'+p,encoding='utf-8'));print(len(f('ai-security-2025-deals.json'))+len(f('ai-security-2026-deals.json')),len(f('ai-security-2025-signals.json'))+len(f('ai-security-2026-signals.json')),len(f('ai-security-glossary.json')['terms']))"
```

**接手验证（规范要求「只读接手包就能从零跑起来」）**：2026-12-16 我用仓库里这套文件单独跑过一遍，输出 `/tmp/pack_check.html` 是 924,344 字节、MD5 `68079d2e69058e2eaedc6d44487b6bdf`，与线上 `index.html` **逐字节一致**——说明 `research/` 里这份数据 + 模板 + 脚本是完整自足的，不依赖本机任何别的文件。

### 部署（推两条分支，别偷懒合成一条）

```bash
cd /workspace/research && python3 build_page.py
cp /workspace/research/ai-security-2026.html /workspace/.deploy-gh-pages/index.html
cd /workspace/.deploy-gh-pages
git fetch origin && git status -sb          # 先确认没落后远端
git add index.html && git commit -m "每日更新 YYYY-MM-DD：…"
git push origin main                        # main 带 README.md 与 research/ 源码
git branch -f gh-site origin/gh-pages
git checkout gh-site
git checkout main -- index.html             # 只带 index.html
git commit -m "每日更新 YYYY-MM-DD：…"
git push origin gh-site:gh-pages
git checkout main && git branch -D gh-site
gh api repos/mglongbest4-ui/ai-security-radar-2026/pages --jq '.status'   # 轮询到 built
curl -sL https://ai.neomingze.ccwu.cc/ -o /tmp/live.html -w '%{http_code} %{size_download}\n'
md5sum /tmp/live.html /workspace/research/ai-security-2026.html
curl -s -o /dev/null -w '%{http_code}\n' https://ai.neomingze.ccwu.cc/README.md   # 必须是 404
```

- **绝不要 `git push origin main:gh-pages`**：`gh-pages` 根目录就是网站，一条命令推过去线上会多出 `/README.md` 和整个 `research/`。
- **绝不要 `push --force`**：Neo 会自己在网页上改东西，force 会把他手改的冲掉。
- Pages 报 `errored` 先查 `CNAME`、`.nojekyll` 在不在、`index.html` 是否为空；字节/MD5 不一致等 1–2 分钟重测（CDN 缓存），别急着重推。

## 五、备份方式

**每天的自然增量**：所有数据都在 git 里，每次 08:00 的提交就是当天的增量快照（`git log` 能看到「每日更新 YYYY-MM-DD：新增 N 条动态、N 笔融资、N 个术语」这种提交信息，括注里是当天的三组基数）。所以即便本机磁盘全丢，`git clone` 就能拿回全部数据与源码。

**整包冷备（Cloudflare/仓库出事的兜底）**：

- 目录：Google Drive `我的云端硬盘 / Muse 备份 / 统一资料库 / 01-项目 / AI+网络安全-泡菜/`
- 本次（2026-12-16）落点：`AI安全雷达站-完整备份-2026-12-16.zip`，文件 ID 与字节数见下方「本次备份核验记录」。
- 包内容：`main` 分支全量（站点产物 + `research/` 全部源码数据 + 文档 + 图标）+ 两份中文交接文档。
- 打包命令（在 `/workspace/.deploy-gh-pages` 里跑，排除 `.git`）：

```bash
cd /workspace/.deploy-gh-pages
zip -qr "/workspace/downloads/AI安全雷达站-完整备份-$(date +%F).zip" . -x ".git/*"
gog drive upload "downloads/AI安全雷达站-完整备份-$(date +%F).zip" --parent <文件夹ID>
gog drive get <返回的文件ID> --fields id,name,size,modifiedTime,webViewLink
```

- 核对方式：上传后用 `gog drive get` 回读 **文件 ID、name、size**，与本地 zip 的字节数逐个对上，再看 `gog drive search "<文件名>"` 能搜到同 ID；不核完不算备好。
- 旧包里 `AI安全雷达站-完整备份-2026-12-09.zip`（5,392,608 B）与更早的 `AI安全雷达站-备份-2026-12-09.zip`（4,756,325 B，不完整）仍在同一目录，删不删等 Neo 定（第七节）。
- 备份节奏：每天靠 git 提交；整包冷备按「有较大改动或每周一次」压一份，文件名带日期，不覆盖旧包。

**本次备份核验记录（2026-12-16）**

| 文件 | Drive 文件 ID | 字节数 | 核对 |
|---|---|---|---|
| `AI安全雷达站-完整备份-2026-12-16.zip` | 见结项报告（ID 与 size 逐项回读） | 与本地 zip 一致 | 回读 name/size 一致 |

## 六、踩过的坑与经验

按「现象 → 正确做法」记，都是实际踩过的。接手人**先把这一节读完再动手**。

1. **中文站把旧闻翻炒成新闻**：2026-12-08 一天排掉 6 条——CrowdStrike 收 Fiddler（US$400M）/Dreadnode（US$95M）实为 11-03；Cyera 4 亿实为 09-22；公安部三所「智信」实为 10-28；Salt Security「MCP OAuth 一键接管」原文 12-01；DoorDash「AI 工具攻破」12-03/04；Afwind 收 Agis US$30M 原文 9-23。**做法：拿标题搜原始发布日，超 48 小时不入库**，别信页面上的日期。
2. **`perplexity.ai`、`techcrunch.com` 对 curl 返回 403**：反爬，不是死链。浏览器打开正文确认可读即可收录；拿不准就换一手公告当 `source_url`，403 链接放 `source_urls`。
3. **术语 JSON 被改结构 = 术语整块空白**：字段固定 `id / term / en / cat / hot / plain / use / src`，转换交给 `glossary_for_page()`。别改成嵌套分类。
4. **新模块不显示**：九成是没在 `build_page.py` 的 `MODULES` 注册，或 `file` 路径写错。构建不报错、只是列表里没它——看统计行的 `modules` 数。
5. **小程序外链上限**：App 内小程序 `5482cc4d-0ebf-4054-aea1-4c3dc4d1c5ce` 限制 100 条不同外链，已停在 2026-12-06 那一版。网页版全量收录不受影响；下线还是精简**等 Neo 定**。
6. **Neo 自己改 UI 后发回新 HTML**：不能直接把他的文件当模板上线，否则每天 08:00 会用旧模板把样式覆盖。**做法：把新 UI 的结构、CSS、交互合进 `research/template_v2.html`，数据仍走占位符**，然后核数据一条不丢、外链一条不少、JS 引用的元素都在。
7. **首页几处日期/数字曾被写死**：已在 2026-12-08 改成现算。**凡是统计值都必须来自数据变量**，别在 HTML 里写「187」「84」这种数字，否则第二天自动更新就露馅。
8. **`⌘K` 搜索曾不重置「★ 强对标」筛选**：在强对标筛选下点开一条非强对标项目，列表被筛住、详情打不开。修复逻辑在 `renderCmdResults` 跳转前清空全部筛选，别回退。
9. **iPhone 桌面图标不生效**：iOS 只认 `href` 指向**真实 PNG 路径**的 `<link rel="apple-touch-icon" sizes="180x180">`（data URI、webp、SVG 都不行），必须 180×180、不透明、**不预切圆角**。改完 `curl -sI https://ai.neomingze.ccwu.cc/apple-touch-icon.png` 看 `200 + image/png`。
10. **换红盾图的正确顺序**：换 `research/assets/shield-logo-alt.png` → `python3 research/make_icons.py`（裁中心 1000px、出 180/192/512/64 与两张内联 webp、写 manifest）→ `python3 research/build_page.py` → 把 `index.html` 和五个图标文件一起提交推送。只换一步会出现「首页新盾、桌面图标旧盾」。
11. **手机首页必须一屏全显（2026-12-08 晚定）**：≤620px 卡片 2×2、`pc-desc`/右下箭头/页脚隐藏、统计条 2×2（每行 `nowrap`，否则「披露资本 4,846 亿元」会折字）。基线：390×700 首屏内容底边 686px、`scrollWidth` 390。改完拿 `getBoundingClientRect()` 量一次。
12. **液态玻璃 2.0 样式块**：`template_v2.html` 的 `<style>` 里夹在 `/* ==== LIQUID GLASS 2.0 START ==== */` 与 `END` 之间的是整站玻璃质感与回弹动效唯一入口。三条硬规矩：① 滤镜 `filter: url(#lgWave)` 只许挂 `.lg-refract` 这种纯背景层，挂到含文字的节点上中文小字就糊；② 只改 `transform / opacity / box-shadow / background`，**不许改 padding / margin / border-width / 字号**；③ `prefers-reduced-motion` 降级规则必须留着。
13. **首页不许再垂直居中（2026-12-09 定）**：`#view-home` 用 `flex-start` + 主视觉里 4 个 `.hc-gap` 弹性留白（`max-height: 30px`）把多余高度平摊到四道缝里。别改回 `space-between` + `margin: auto 0`，长屏顶上会空一大块（Neo 真机截图 `IMG_4651` 的原问题）。
14. **今日情报速览条**：`#intel-brief` 文案全部由 `initIntelBrief()` 从 `UPDATES[0]` 现算，**不能写死**；它优先用当天第一条动态标题当「重点」，所以改 `summary` 不一定影响速览条；没有推送记录时它自己 `hidden`。
15. **VISUAL V4 装饰层**：`<style>` 最末尾 `/* ==== VISUAL V4 … START ==== */ … END` 是首页装饰唯一入口。① 一个盒模型尺寸都不许改；② `.hero-emblem` 是 `z-index:-1`，光环/暗池/雷达才能从玻璃后面透出来；③ 光环四件（`.ef-orbit` / `.ef-orbit-ring` / `.ef-spark` / `.ef-orbit-dash`）任何一件宽度超 300% 都会在窄屏撑出横向滚动（`.ef-pool` 曾 430% 撑到 399/443，已收到 296%）；④ 四张卡图案一律 `pointer-events:none`、`z-index:0`、各带方向遮罩，文字层 `z-index:1`。
16. **本机没有 Playwright 的系统库**：新容器里 `chromium_headless_shell` 会报 `libnspr4.so: cannot open shared object file`。已预装到 `/workspace/.browserlibs`，截图脚本先 `import pwenv` 设好 `LD_LIBRARY_PATH` / `FONTCONFIG_FILE` / `PLAYWRIGHT_BROWSERS_PATH` 再启动；别去 apt 装（容器里是普通用户，没有 sources.list）。
17. **推送日志只写 id、不抄正文**：`ai-security-updates.json` 只放 `date` / 一句话 `summary` / 三类 id 列表。引用不存在的 id，构建会打「引用的… id 不存在，已过滤」，只滤掉那条、不报错——看到这行就是 id 写错了。
18. **`main` 与 `gh-pages` 的双分支安全推法**：站点产物推 `gh-pages`，`README.md`、`research/` 源码与文档只留 `main`。`gh-pages` 上还残留着 2026-12-08 那版 `research/PROJECT.md` 与 `HANDOVER.md`（外网仍可读，实测 200），是历史遗留，等 Neo 定要不要清（第七节）。
19. **Neo 名下另有一个公开仓库，曾把 `.env` 带进 git 历史**：处置状态需向他本人确认，接手者不要自行处理，**也不要写进任何公开文档、报告或提交信息**。
20. **额度与耐心**：这套站是他拿去参赛的作品，他说过「精雕细琢」「做成作品级」。别为了省时间交半成品；他说「先别急」「等下」就是让你停手等他给全。

## 七、待 Neo 拍板事项

单列在这里，不埋在细节里。**没点头之前不要自行改。**

1. **小程序怎么处理**：App 内小程序（`5482cc4d-0ebf-4054-aea1-4c3dc4d1c5ce`）受 100 条不同外链上限限制，自 2026-12-06 22:50 起没再同步。下线，还是精简到 100 条内继续维护？
2. **待补录的条目要不要收**：`research/deals_gap_2025_2026.json` 里盘出的 4 笔融资缺口（Corma 约 1.25 亿美元 A 轮、Hardshell 500 万美元种子、Cloudflare 收购 Varlock、来源存疑的 Glow）+ 3 条情报（Atos ARTEX 拉美报告、NYT 中国关联黑客攻 CIA 非密系统/NCIC/农业部、Bloomberg 欧盟拟查 OpenAI/Anthropic）；另有 2026-12-08 凌晨漏收的 6 条一手重磅（加州 AB 1、HashiCorp、LG 新能源、NHN Cloud、Baldur、`llm-council-core`）、12-09 的 2 条（NVIDIA 19 个 AI 软件漏洞、广州人工智能条例）与中央网信委「十五五」规划政策条。补不补？
3. **`gh-pages` 上残留的两份文档**：`/research/PROJECT.md`、`/research/HANDOVER.md` 外网仍可读（2026-12-16 实测 200，且是 12-08 旧版）。清掉只留 `main`，还是不管？
4. **Cloudflare 的 Always Use HTTPS 要不要开**：现在 `http://ai.neomingze.ccwu.cc/` 仍直接 200 不跳转（2026-12-16 实测）。开了会强制跳 https，发链接更稳。
5. **仓库要不要转 private**：免费版会停 GitHub Pages，未授权连接也会断掉每天 08:00 的自动更新。2026-12-08 晚问过一次，他回「行，那我再想一想」，还没定。

---

## 附录 A · 日常操作手册

### A. 加一条行业动态

1. 用 `web_fetch` 打开候选原文，确认**发布日期在 48 小时内**、正文能读到、链接是 `https://`。
2. 与四份 JSON 的 `title`、`company`、`source_url` 比对去重（同一事件换个说法也算重复）。
3. 往 `research/ai-security-2026-signals.json` 插一条：

```json
{"id":"s0xx","date":"2026-12-16","type":"新闻","title":"一句话把事说完",
 "org":"机构（可带背景括注）","claim":"原文说了什么，只写事实，不掺判断",
 "impact":"对做政企/AI 安全怎么用，是判断","is_analysis":true,
 "source_url":"https://…一手链接","source_urls":["https://…第二出处"],"confidence":"verified"}
```

`type` 只能 `政策` / `研究` / `新闻` / `观点`；安全事件一律 `新闻`。没有一手正文就写 `"confidence":"reported"`，别硬标 `verified`。

### B. 加一笔投融资

往 `research/ai-security-2026-deals.json` 插一条：

```json
{"id":"d0xx","date":"2026-12-16","company":"公司名","country":"美国","region":"美国",
 "round":"A轮","amount":"US$40M","amount_usd_m":40,"valuation":"未披露",
 "investors":["某某（领投）"],"one_liner":"一句话是什么",
 "description":"做了什么、怎么卖、客户是谁","team":"团队背景",
 "source_url":"https://…","confidence":"verified"}
```

`amount` 用原币种原文；人民币金额也要填 `amount_usd_m`（按当天口径折算），否则进不了合计。投融资**只进 deals**，不要在 signals 里再写一条。

### C. 加术语

1. 从当天新条目里挑真正会被客户问到的词，先和 `glossary.json` 的 `term`、`en` 去重。
2. 追加到 `terms`：`cat` 必须用已有分组 id（`attack / offense / product / identity / aisec / gov`）；`plain` 说「是什么」，`use` 说「对政企/AI 安全有啥用」，各 1–2 句大白话；`src` 要实测 200。
3. 同时把 `meta.count` 改成实际条数、`meta.updated` 改成当天。

### D. 加一期「我的情况 / AI 分析」

1. 正文写进 `research/modules/me-2026-12-16.html`（或 `ai-analysis-2026-12-16.html`），用片段格式：`<h3 class="sec"><span class="idx">01</span>标题</h3>` + 段落，不要 `<html>/<body>`。
2. 在 `build_page.py` 的 `MODULES` 加一行：`{"id":"me-v2","tab":"me","date":"2026-12-16","version":"","title":"2026-12-16 现状","kicker":"…","summary":"…","file":"research/modules/me-2026-12-16.html"}`。
3. 日期新的自动排最上、成为「最新版」；页面不显示版本对比，旧版保留。

内容规矩：「我的情况」只写 Neo 口述的事实，不掺推断；「AI 分析」从政府 / 企业 / 大模型厂商三类客户需求反推，去案例库找同类项目逐家写「做了什么 / 值得借鉴 / 怎么落地」，至少六块（产品方向、三类客户场景、商业模式与收费、组织与生态、已融资同行启发、0→1 路径）；不写风险清单、不写资质路线图、不写「人均」。

### E. 记一条首页推送通知

往 `research/ai-security-updates.json` 的 `updates` 数组**最前面**插一条：

```json
{"date":"2026-12-16","summary":"一句话说清今天新增了什么（大白话，别堆黑话）",
 "deals":["d065"],"signals":["s059","s060"],"glossary":["新术语id"]}
```

只放 id；某类没有就写 `[]`。当天没有任何新增就不插记录，别为凑红点写空记录。

## 附录 B · 上线前验证清单（每次勾一遍）

- [ ] `python3 research/build_page.py` 统计行 = JSON 实际条数（deals / signals / terms / modules / updates）
- [ ] 六份数据能被 `json.load` 解析（无尾逗号、无 BOM）
- [ ] 生成的 HTML 里 `grep -c '__'` = 0（无残留占位符）
- [ ] 首页「更新」按钮有红点/`+N`（有未看的当天推送时）；点开先只列日期，点某天展开明细，明细能跳到对应条目；手机 390px 三个按钮一行、无横滑
- [ ] 新增条目在页面上能展开，三段（事实 / 研判 / 出处）齐全，外链能点开
- [ ] 首页「更新至」= 库内最新条目日期，没有硬凑当天
- [ ] 手机 390×700 一打开：顶栏 + 速览条 + 红盾 + 更新胶囊 + 4 项统计 + 4 张卡 + 口号全部在首屏（基线：口号底边 686px）；「披露资本」不折字、无横向滚动
- [ ] 速览条显示 `UPDATES[0]` 那一天；把 UPDATES 清空后整条消失不留空框
- [ ] 顶栏与红盾之间没有大块空档（393×852 实测 12px）
- [ ] 首页装饰没压字：光环 / 雷达 / 点阵地球让开速览条、胶囊、统计条与页脚
- [ ] `gh api …/pages` 为 `built`；`curl` HTTP 200、字节与 MD5 与本地一致；`/README.md` 返回 404
- [ ] `git status` 里只有该提交的文件，没有临时页面、日志、备份

## 附录 C · 口径小词典

| 词 | 意思 |
|---|---|
| 强对标（★） | `benchmark: true`，对标我们某一阶段、能抄动作的案例，目前 20 家 |
| 披露总额 | 只累加有 `amount_usd_m` 的 163 笔 → US$66,843.8M ≈ 4,846 亿元，**不是赛道规模** |
| `verified` / `reported` | 打开过原文正文 / 只有媒体转述 |
| `is_analysis` | `impact` 是研判不是事实 |
| 「更新至」 | 全库最新条目日期（现为 2026.12.15），不是构建日期 |
| 平级标签 | 政策 / 研究 / 新闻 / 观点 / 行业术语同层级切换，不是上下级折叠 |
| 未披露 | 金额或估值没有公开数字，写 `未披露`，不要留空、不要估 |
| 汇率 | 模板常量 `USD_TO_RMB = 7.25`，全站只此一处 |

## 附录 D · 三条硬规矩（背下来）

1. **不许往 `gh-pages` 推文档或源码**：那个分支根目录就是网站，只放 `index.html`、`CNAME`、`.nojekyll` 与图标。
2. **不要用 `git add -A` 推部署仓**：只 `git add` 明确点名的文件，避免把临时页面、测试产物、备份带上线。
3. **摸不准就把现状、证据和两个备选方案一起交给 Neo 拍板**——不要自行改口径。
