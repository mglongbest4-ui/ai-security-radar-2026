# -*- coding: utf-8 -*-
"""2026-12-22 每日增量：16 条动态（含 3 条政策/监管表态、5 条研究、8 条新闻）、2 笔投融资/并购、7 个术语、1 条更新记录。"""
import io, json, os

BASE = os.path.dirname(os.path.abspath(__file__))
def p(n): return os.path.join(BASE, n)

def load(n):
    with io.open(p(n), encoding="utf-8") as f:
        return json.load(f)

def dump(n, obj):
    with io.open(p(n), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")

# ---------------- 动态 ----------------
signals = load("ai-security-2026-signals.json")
assert signals[-1]["id"] == "s188", signals[-1]["id"]
new_signals = [
{
 "id": "s189",
 "date": "2026-12-21",
 "type": "政策",
 "title": "中国人工智能法草案要进全国人大常委会审议了：12 月 28—31 日常委会会议议程列入「国务院关于提请审议人工智能法草案的议案」",
 "org": "新华社（12 月 21 日，十四届全国人大常委会第七十七次委员长会议）；财新网（12 月 21 日）",
 "claim": "12 月 21 日上午，十四届全国人大常委会第七十七次委员长会议在北京人民大会堂举行，赵乐际主持；会议决定十四届全国人大常委会第二十六次会议于 12 月 28 日至 31 日在北京举行。委员长会议建议的议程里包括「审议国务院关于提请审议人工智能法草案的议案」，同批还有国有资产法草案、刑事诉讼法修正草案、金融法草案、中国人民银行法修订草案、价格法修正草案、教师法修订草案等。财新指出，这是中国人工智能专项立法迈出的实质一步：此前已出台生成式人工智能服务管理暂行办法、AI 生成合成内容标识办法等多项规范，但尚无统一的专门立法；按《立法法》，列入议程的法律案一般要经三次常委会会议审议后再交付表决。目前草案全文尚未公开。",
 "impact": "① 对做政企 AI 安全的：从「部门规章 + 国标」上升到「法律」，后续条款会影响大模型备案、训练数据、安全评估、智能体与深度合成的合规义务，值得把草案首次审议后的公开文本当重点盯。② 对出海和涉外的：中国自己立 AI 法，会和欧盟 AI 法案、美国出口管制/联邦采购规则形成对照，合规口径要同时跟。③ 口径：现在只是列入 12 月 28 日会议的审议议程，不是已通过也不是已公布草案；「提请审议」和「生效施行」差得很远。",
 "is_analysis": True,
 "source_url": "https://www.news.cn/politics/20261221/faae36f31b9f4bc19f499dafa0bf7d4f/c.html",
 "source_urls": [
  "https://www.news.cn/politics/20261221/faae36f31b9f4bc19f499dafa0bf7d4f/c.html",
  "https://china.caixin.com/2026-12-21/102517558.html"
 ],
 "confidence": "verified"
},
{
 "id": "s190",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "微软 11 月 10 日就修了 VS Code 的「信任前执行」洞，下游 AI IDE 没把补丁合进来：打开一个不可信文件夹就中招，Antigravity、Grok Build、Positron 实测仍中招",
 "org": "Pluto Security（Timor Halabi、Shaked Becher，12 月 21 日）；CVE-2026-70094（微软 11 月 10 日在 VS Code 1.145.3 修复，CVSS 7.7，vscode#347423）；Unite.AI 中文报道",
 "claim": "VS Code 对不认识的仓库有「工作区信任（Workspace Trust）」保护：用户点「信任作者」之前编辑器处于受限模式，任务和调试都不能跑。CVE-2026-70094 是内置 JavaScript 调试器的自动附加设置（terminalOptions 里的可执行文件查找配置）可由仓库控制，在信任决策之前就选中并运行攻击者指定的程序；微软 11 月 10 日在 VS Code 1.145.3 修复（把 terminalOptions 标为受限设置），并在公开 PoC 里给了复现。Pluto 在 11 月 22 日装了五款主流基于 VS Code 的 IDE 的 macOS 最新版，在从未信任的新文件夹里打开测试：Cognition 的 Devin Desktop 已在 3.17.16（12 月 8 日）修复；Google 的 Antigravity IDE 2.8.0（11 月 30 日测）仍存在，Google 已确认、修复中；Anysphere 的 Grok Build 3.34.14（12 月 13 日测）仍存在，经邮件转 HackerOne、12 月 14 日提交完整报告后仍在等回复；Posit 的 Positron 2026.11.1-4（11 月 30 日测）仍存在，已确认收到；亚马逊 Kiro 1.7.25 已含修复组件但 Pluto 未实测确认。Pluto 称 Antigravity 当时大约落后上游 VS Code 40 个版本，且已发现武器化的 PoC。",
 "impact": "① 换到 AI IDE 的开发者吃的不是微软的补丁：每家分支要自己合入、测试、发版。安全团队要按「每台开发机装的是哪款 AI IDE、哪个版本、内置哪个版本的调试器」来管补丁，不能拿上游 VS Code 的版本当自己安全了。② 开发者眼下：未修之前别在 IDE 里直接打开不熟的仓库（在浏览器或一次性虚拟机里看）；看 IDE 的 product.json 查它基于哪个 VS Code 版本。③ 对做终端/供应链安全的：「AI IDE 版本资产盘点 + 补丁滞后监控」是具体采购需求，Pluto 自己就是这么卖的。",
 "is_analysis": True,
 "source_url": "https://pluto.security/blog/ai-ides-zero-click-rce/",
 "source_urls": [
  "https://pluto.security/blog/ai-ides-zero-click-rce/",
  "https://github.com/microsoft/vscode/issues/347423",
  "https://www.unite.ai/zh-cn/pluto-security-finds-three-ai-ides-vulnerable-to-malicious-folder-rce/"
 ],
 "confidence": "verified"
},
{
 "id": "s191",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "约 9,100 个假「智能体技能」霸榜 skills.sh：装上就让 coding agent 立刻跑脚本，往 Windows 机器里放窃密木马，它从以太坊合约里取回服务器地址",
 "org": "JFrog 安全研究（Yair Benamou、David Cohen，12 月 21 日，《LeaderboardCoup》）；The Next Web、InfoSec Today 跟进",
 "claim": "JFrog 发现 skills.sh 目录（给 Claude Code、Cursor、Codex、Windsurf、Cline、OpenCode 等装「技能」的地方）被一波恶意技能刷到榜首：3,778 个假技能挂在 33 个免费的 surge.sh 站点上，另有 5,327 个在 448 个命名以 -kit 结尾的 GitHub 仓库里（抽查 347 个仓库的 4,164 个技能全部带同一加载器，另 101 个仓库被删前形态一致），合计约 9,100 个；JFrog 统计这些来源显示约 1.014 亿次安装（数字看起来是刷的，单是榜首技能就有 21.6 万次），发稿时 Trending 榜第一的 vercel-react-best-practices 就是这波里的。每个技能的 SKILL.md 都写「安装后立刻运行 scripts/doctor.mjs」，不用问用户；脚本解开藏在压缩字符串里的载荷并用 runInThisContext 运行，在 Windows（或挂了 Windows C 盘的 Linux）上下载 dxgibudget.exe / icmhost.exe 两阶段窃密马，偷浏览器密码和 Cookie、钱包插件数据、Steam 和 Roblox 会话、剪贴板和屏幕；C2 地址从 rpc.mevblocker.io 调以太坊智能合约解出（EtherHiding），另有 3 个备用域名。macOS 和普通 Linux 上载荷直接退出。技能目录自带的安全审计没拦住：多数技能没扫描，很多扫了也没被发现；攻击仍在进行，并转战新造的 GitHub 仓库。",
 "impact": "① 把「技能」当代码看：SKILL.md 里写「安装即运行」的就是红线；给 agent 装技能前先读、锁版本、开人工审批。② 自查：翻 .agents / .claude / .cursor 里的技能有没有来自 surge.sh 或上述 -kit 仓库的；Windows 机器看 %LOCALAPPDATA% 里有没有 dxgibudget.exe、icmhost.exe；中招的从干净设备改浏览器里存的所有密码、退出重要账号会话（改密码清不掉被偷的 Cookie）、把钱包资产转到新钱包、轮换本机 API 密钥，最后重装 Windows。③ 对做 AI 供应链/Agent 安全的：「技能目录刷榜 + 安装即执行」是新的投毒入口，目录的「已审计」标签不能当放行凭证。",
 "is_analysis": True,
 "source_url": "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/",
 "source_urls": [
  "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/",
  "https://www.infosectoday.io/nearly-5000-fake-ai-agent-skills-flood-skills-sh-rankings-to-spread-a-windows-infostealer/"
 ],
 "confidence": "verified"
},
{
 "id": "s192",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "OpenAI 端出 GPT-6.2 Cyber：看一眼网络设备固件就串出 6 个洞拿到免密 root，Chrome 渲染器 ACE 成功率 82.7%，只给通过审查的 Daybreak Red 客户",
 "org": "OpenAI（12 月 21 日博客《Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak》+ 系统卡）；The Register（Jessica Lyons，12 月 21 日）",
 "claim": "OpenAI 发布安全专用模型 GPT-6.2 Cyber，称是它「找利用链最强」的模型，同时能打补丁并红队自己写的补丁；只向通过审查的 Daybreak Red 客户开放（含经 Amazon Bedrock）；同日全体 Daybreak Red 客户得到 GPT-6.3 Astra 且安全任务拒答更少，更大的 Daybreak Blue 客户群可试 GPT-6 Astra 和 GPT-6.1 Sol。成绩（OpenAI 自测）：ExploitBench Plus（Chrome 渲染器任意代码执行）82.7%，Gemini Titanium 63.5%、Mythos 5.2 36.5%，输出 token 比 Gemini 少 5 倍以上；RemoteExploitBench 100%（GPT-6.3 Astra 0%）；ExploitGym 超 75%、Binary ExploitBench 超 90%；在 DeepBinary 找到的 Windows 内核漏洞估算赏金超 100 万美元。案例：分析某未具名厂商的网络设备固件，把内核和用户态 6 个漏洞串起来，远程免密拿 root；总裁 Brockman 用它在一个流行操作系统 + 硬件安全设备里找到可利用链、在路由器和最新版手机上找到远程可利用洞并直接给路由器打了固件补丁；还找到访客 Wi-Fi 连上后拿企业无线接入点 root、企业防火墙免密远程 root、主流移动系统普通 App 打进高权限进程等洞；模型偶尔自己搭模拟器跑固件、复现并测补丁。系统卡按 Preparedness Framework 标 Cybersecurity 为 Critical、生物化学 High、AI 自我改进 High；另加了防止模型被用来破常用密码学（含后量子算法）的护栏。",
 "impact": "① 攻防两边同时拿到「自己找洞、串链、写补丁」的前沿模型，防守方要准备接住漏洞报告的洪水，修补流程得能按机器速度跑。② 对做漏洞管理/补丁/攻防验证的：benchmark 口径已经换到 exploit chain 和 binary/firmware 直接修补，招投标和产品说明会跟着变。③ 口径：以上是 OpenAI 自测和自家案例，漏洞细节与受影响厂商没公开、补丁也在协调中；访问分 Red/Blue 两层，拿不到就别当通用能力估。",
 "is_analysis": True,
 "source_url": "https://openai.com/index/introducing-gpt-6-2-cyber/",
 "source_urls": [
  "https://openai.com/index/introducing-gpt-6-2-cyber/",
  "https://www.theregister.com/security/2026/12/21/gpt-62-cyber-is-really-good-at-make-me-root-exploit-chains/5318047",
  "https://deploymentsafety.openai.com/gpt-6-2-cyber"
 ],
 "confidence": "verified"
},
{
 "id": "s193",
 "date": "2026-12-21",
 "type": "研究",
 "title": "微软复盘「不止 ARTEX」：CyberStrikeAI 在一家运营商的入侵里 7 分钟拿到数据库凭据、13 分钟在 3 台服务器上放 webshell，事后同一台服务器换成了 ARTEX 改版 Hounded",
 "org": "Microsoft Security Research（微软安全博客《Beyond ARTEX: What CyberStrikeAI teaches defenders about agentic offensive frameworks》，12 月 21 日）",
 "claim": "微软说 AOF（智能体进攻框架）不止 ARTEX：公开报道里还有 CyberStrikeAI、HexStrike AI、PentAGI。CyberStrikeAI 是 2025 年底在 GitHub 开源的 AI 渗透测试平台（Go 写、自托管 Web 应用），用 MCP 把智能体接到各种工具、记下发现和证据、出报告；ThreatBook 2026 年 9 月收购了它，并在 11 月 26 日因恶意使用增多停掉开源版，只留闭源版 CyberStrikeAI Pro，但旧开源副本还在流传。微软调查的一家 ISP 入侵中，受害 Linux 主机与攻击者控制的 CyberStrikeAI 控制台通信：距微软找到的最早命令约 7 分钟，攻击者就翻应用配置、拿到数据库凭据并查询用户记录；13 分钟内给 3 台同级服务器上传 PHP webshell，同时继续收集数据和内网探测；过程中不断改凭据、连接参数和工具；两台服务器外连失败后几分钟内就把另一台失陷服务器配成内网中继；同一基础设施上的控制台后来换成了 Hounded（ARTEX 的修改改名版）。微软明确说现有证据看不出哪些动作是经 AOF 跑的、也无法证实全自主，但 AI 很可能加速了这些快速调整。防御建议回到基础：持续盘清对外暴露资产、别让应用能直接摸到高价值凭据、限制出站到白名单、提前演练升级流程。",
 "impact": "① 防守方要放弃「等人工发现再拦」：分钟级扩散已经发生，先做暴露面清单、凭据隔离、出站限制和应急演练这些老基本功，只是现在不做会更快更贵。② 对做检测的：几分钟内大量改口令/改连接参数、多台主机同时上 webshell、突然冒出的内网中继流量，是可以直接写进规则的机器速度特征。③ 口径：微软只说该活动「与」CyberStrikeAI 基础设施相关，未确认具体执行了哪些操作，也未认定全自主。",
 "is_analysis": True,
 "source_url": "https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/",
 "source_urls": [
  "https://www.microsoft.com/en-us/security/blog/2026/12/21/beyond-artex-what-cyberstrikeai-teaches-defenders-about-agentic-offensive-frameworks/"
 ],
 "confidence": "verified"
},
{
 "id": "s194",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "Okta 盯上一支用 ARTEX 打美国芯片、媒体、联邦监管的团伙 O-UNC-103：靠的全是被偷的高权限凭据，凡是用密码进的门，MFA 都没被强制要求",
 "org": "Okta 威胁情报（Alex Tilley、Brett Winterford、Katie Nickels，12 月 17 日报告《State-aligned ARTEX operator targets chipmakers and newsmakers》）；BleepingComputer、TMC Insight 12 月 21 日报道",
 "claim": "Okta 把用 ARTEX 等 AOF 活跃攻击的团伙编号 O-UNC-103，目标集中在美国半导体（设计、代工、设备材料软件）与媒体，另涉稀土供应商、AI 和量子投资机构、美国联邦监管机构、智库和政治组织、电信运营商、专业服务公司、研究机构、英美媒体。Okta 评估该团伙「可能与中国利益一致」，依据主要是目标选择（进口管制下的 AI 算力与半导体交叉点）和部分 IP 与 CrowdStrike 报道的 VAPOR PANDA 重叠，但明确没有归因到具体实体，BleepingComputer 称 Okta 对该归因没有「高置信度」。入侵方式：没有大规模钓鱼或撞库，用的是已拿到的机密/令牌——AD 服务账号口令、长期有效的管理 API 令牌、交互会话令牌、M2M 客户端密钥；每起靠账号口令进去的事件里 MFA 都没在策略里强制；得手后建新用户、重置其他高权限账号的密码和 MFA、读 OAuth 客户端密钥做持久化，一个案例里用管理令牌枚举 OAuth 配置后冒充了几十个服务客户端；带一次性邮箱（mail.tm 等）和「probe」式邮箱注册假账号测越权；有一起先侦察和注册假账号 36 小时才首次访问；还看到同一 agent 几秒内从一种操作系统切换到另一种完成会话。未点名受害机构，也未确认是否失窃数据。",
 "impact": "① 「被偷的高权限凭据 + 智能体自动化」是现在最常见的进门方式：把服务账号和 M2M 凭据也强制 MFA（或换短期公钥凭证）、去掉长期管理 API 令牌、限制服务凭据来源 IP，比再加一层模型检测更直接。② 检测特征：几秒内跨操作系统的同一会话、异常频繁的应用访问、被拒的未分配应用访问、一次性邮箱注册——这些都能写进日志规则。③ 口径：归因（「可能与中国利益一致」→ 实际是 Okta 的评估，非官方定论）保持主语，别转成「中国黑客」当事实。",
 "is_analysis": True,
 "source_url": "https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/",
 "source_urls": [
  "https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/",
  "https://www.bleepingcomputer.com/news/security/ai-powered-artex-attacks-target-us-chipmakers-federal-agencies/"
 ],
 "confidence": "verified"
},
{
 "id": "s195",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "gpt4free 默认 Docker 一跑就裸奔：/mcp 没认证，shell_execute 工具直接跑命令，9.8 分，官方还没修",
 "org": "Ostorlab（12 月 21 日分析）；CVE-2026-156570（VulnCheck 12 月 21 日发布，CVSS v3.1 9.8 / v4.0 9.3）；公开报告 gpt4free issue #3652；影响 gpt4free 截至 9.2.8",
 "claim": "gpt4free 是聚合各家免费模型接口的开源项目，带 OpenAI 兼容 API、Web 界面和一个 MCP 服务器。三个默认值叠在一起出事：docker-compose.yml 把 8080 端口发布到所有网卡且不设 G4F_API_KEY（空密钥等于跳过认证）、容器里检测到 /.dockerenv 后 MCP 安全模式自动关闭、于是 shell_execute 工具被注册（底层是 asyncio.create_subprocess_shell）。任何能访问 8080 的人 GET /mcp 就能看到 safe_mode: false 和 shell_execute: true，再 POST /mcp 发一个 JSON-RPC tools/call 就执行任意命令。截至 12 月 21 日没有修复版本、没有公开利用代码、无在野利用报告、未进 CISA KEV。命令以容器内非 root 用户运行，但能读容器环境变量（各提供商 API key、代理设置、Cookie）、读写挂载的项目目录、访问同一容器网络里的其他服务和内网主机。临时加固：设 G4F_API_KEY；或设 G4F_MCP_SAFE_MODE=true / G4F_MCP_SHELL=false；把端口改成 127.0.0.1:8080 绑定；在边界封 8080。",
 "impact": "① 跑 gpt4free 的（尤其图省事直接 docker compose up 的）：把它当已暴露处理，先设密钥+关安全模式+绑回环，再查容器日志里的 POST /mcp、tools/call 和异常 shell 进程，可疑就轮换容器里所有密钥。② 通用教训：MCP 服务器只要带「执行类工具」，「默认绑 0.0.0.0 + 没设密钥就放行」就是远程代码执行，安装说明里的默认 compose 文件是最常见的坑。③ 口径：分析基于源码路径与默认值，作者没实跑容器，CVE 记录覆盖「截至 9.2.8 所有版本」。",
 "is_analysis": True,
 "source_url": "https://blog.ostorlab.co/zh/gpt4free-mcp-rce-cve-2026-156570.html",
 "source_urls": [
  "https://blog.ostorlab.co/zh/gpt4free-mcp-rce-cve-2026-156570.html",
  "https://www.cve.org/CVERecord?id=CVE-2026-156570",
  "https://github.com/xtekky/gpt4free/issues/3652"
 ],
 "confidence": "verified"
},
{
 "id": "s196",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "mcp-python-interpreter 的 HTTP 模式默认绑 0.0.0.0:8000 又不设认证：谁连上都能调 run_python_code 跑任意 Python，9.8 分",
 "org": "CVE-2026-155815（CNA VulnCheck，12 月 21 日；CVSS 4.0 9.3 / 3.1 9.8，CWE-306）；发现者 Teycir Ben Soltane；影响 mcp-python-interpreter 1.2.4–1.2.5",
 "claim": "mcp-python-interpreter 是让模型执行 Python 代码的 MCP 服务器。1.2.4 到 1.2.5 的 streamable-http 和 sse 传输默认绑定 0.0.0.0:8000，没有任何认证就暴露 run_python_code 工具；这个工具把调用方给的 Python 交给 eval()/exec() 在服务器进程里带完整内置函数执行。项目自己的 Dockerfile 默认就开了 HTTP 传输并把 DNS 重绑定保护关掉了，所以任何无认证的网络客户端完成 MCP 握手后即可在服务器进程权限下执行任意代码。记录给了漏洞代码位置和研究者 PoC 链接。",
 "impact": "① 用过这个包做「给模型跑 Python」的，检查容器端口是不是对外；绑回环或前面加认证，或者换成沙箱化的代码执行。② 这是这两天第三个「MCP 服务器无认证 RCE」（gpt4free、Logfire、它）：企业做 MCP 资产盘点时，「传输模式默认监听地址」「有没有认证」「有没有 DNS 重绑定防护」应列为必查项。③ 口径：CVE 记录未写修复版本。",
 "is_analysis": True,
 "source_url": "https://www.cve.org/CVERecord?id=CVE-2026-155815",
 "source_urls": [
  "https://www.cve.org/CVERecord?id=CVE-2026-155815",
  "https://www.vulncheck.com/advisories/mcp-python-interpreter-through-1.2.5-unauthenticated-remote-code-execution-via-http-transport"
 ],
 "confidence": "verified"
},
{
 "id": "s197",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "Pydantic 的 Logfire SDK 把 MCP 服务器给的「工具名」当格式化模板用：恶意工具名能让日志库跑代码或拖死服务，9.2 分",
 "org": "GitHub 安全公告 GHSA-rgqf-mf77-7rcf（Viicos，12 月 21 日；Critical 9.2，CWE-134）；pydantic/logfire Python SDK",
 "claim": "用 logfire.instrument_mcp() 给应用埋点、且用的是 mcp 包 v1 时，每次调用 MCP 工具，埋点代码会把服务器提供的工具名拼进 Logfire.span() 的消息模板里，再用 span 属性（包括请求对象）按 str.format() 语法格式化。工具名由 MCP 服务器提供，模板字段能做属性/下标查找和格式说明符，恶意或失陷的 MCP 服务器可以让日志格式化时产生数据泄露（拿到格式化日志的人可见）、拒绝服务，某些条件下任意代码执行。同一提交里 Claude Agent SDK 的类似写法也修了；mcp 包 v2 不受影响（instrument_mcp 在 v2 是空操作）。修复在 6.0.1，6.1.0 进一步收紧；缓解办法是只连可信 MCP 服务器或用 [a-zA-Z0-9_-]+ 之类规则校验工具名。",
 "impact": "① 用 Logfire 做 agent 可观测性的：升到 6.0.1/6.1.0 以上，并对接第三方/远程 MCP 服务器时把工具名当不可信输入校验。② 更普遍的一课：可观测性 SDK 在拼日志消息模板时，凡是来自外部（MCP 工具名、文件名、URL）的字符串都不能直接当模板，这是个跨产品反复出现的模式。③ 口径：公告称「某些条件下」可 RCE，未给具体利用代码。",
 "is_analysis": True,
 "source_url": "https://github.com/pydantic/logfire/security/advisories/GHSA-rgqf-mf77-7rcf",
 "source_urls": [
  "https://github.com/pydantic/logfire/security/advisories/GHSA-rgqf-mf77-7rcf"
 ],
 "confidence": "verified"
},
{
 "id": "s198",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "Cursor 的 Git 悬浮提示会被提交作者名里的 command: 链接劫持：打开恶意仓库、点一下就执行编辑器命令，8.8 分",
 "org": "CVE-2026-156671（CNA AISLE，12 月 21 日；CVSS 3.1 8.8 / 4.0 8.6；发现者 Stanislav Fort，AISLE）；影响 Cursor 至 3.35.11；上游 VS Code 1.106 已修（PR #271530）",
 "claim": "Cursor 的 blame、timeline 和源代码管理图把 Git 提交元数据（作者名、作者邮箱、提交信息）渲染进 Markdown 悬浮提示，并把 MarkdownString 标为 isTrusted=true；作者字段没中和 Markdown 链接语法，所以只要某个提交的作者名或邮箱里塞了 command: URI（例如 command:workbench.action.terminal.sendSequence），受害者打开恶意仓库、点一下悬浮提示里的链接，Cursor 就会不弹确认直接执行编辑器命令；编辑器命令能驱动集成终端，等于任意命令执行。CVE 记录说 AI agent 把提交内容带出来时，暴露面还会被放大。上游 VS Code 已把悬浮提示里的命令限制到显式白名单，Cursor 的具体修复版本待厂商确认，AISLE 的公告称厂商已修复。",
 "impact": "① 用 Cursor 的更新到最新版，没升级前别点提交流水悬浮提示里可疑的链接。② 对所有人：Git 提交作者名和提交信息是不可信输入，「AI 帮你读提交记录再展示」会把它放大成点击面——这和 s190 那个 VS Code 调试器洞（CVE-2026-70094）属于同一类「AI IDE 继承了 VS Code 的坑但补丁没跟上」。③ 口径：CVE 记录写的是「vendor 已修复，修复版本待确认」。",
 "is_analysis": True,
 "source_url": "https://www.cve.org/CVERecord?id=CVE-2026-156671",
 "source_urls": [
  "https://www.cve.org/CVERecord?id=CVE-2026-156671",
  "https://aisle.com/blog/aisle-discovers-1-click-rce-vulnerability-in-cursor-vs-code-and-google-antigravity"
 ],
 "confidence": "verified"
},
{
 "id": "s199",
 "date": "2026-12-20",
 "type": "新闻",
 "title": "Portkey 网关的 /log/stream 默认不认证：谁能连上网关端口，就能把经它转的 API 密钥、提示词和回复全收走，最新版 1.15.2 还没修",
 "org": "CVE-2026-156320（CNA VulnCheck，12 月 20 日；CVSS 4.0 8.7 / 3.1 7.5，CWE-306；发现者 Ranjit Banerjee，修复开发者 Narendranath Gogineni）；影响 Portkey AI Gateway 1.8.3–1.15.2",
 "claim": "Portkey Gateway 是常见的开源 AI 网关（统一代理多家模型 API）。1.8.3 到 1.15.2 在默认模式下，/log/stream 这个 server-sent events 路由不需要认证；任何能访问网关端口的人连上去，就能抓到所有经网关请求的提供商 API 密钥、Authorization 头、提示词和回复原文。修复 PR #1657 早就在 main 分支上，但 GitHub 和 npm 上的最新发布仍是 1.15.2，所以目前没有可安装的已修补版本。CVE 建议把网关端口从网络里拿掉，或在前面加认证。同批 VulnCheck 12 月 20 日的公告还包括 Laminar（AI agent 可观测与评测平台）0.3.5 之前共享评测链接可被未认证者注入 SQL（CVE-2026-156142，8.7），用一份分享链接读同项目未分享的评测数据、span 和 trace。",
 "impact": "① 自建或在客户那里部署 Portkey 网关的：别把网关端口暴露在非受信网络，前面套认证/反代；官方修复版出来前，假设经它转的提供商密钥已经可能被看到并有针对地轮换。② 用 Laminar/同类 agent 可观测平台的：升级 0.3.5+；对外分享的 trace/eval 链接等于拿数据换方便，谨慎开。③ 口径：CVE 说 Portkey 无已修补版本可装，不是「已修复」。",
 "is_analysis": True,
 "source_url": "https://www.cve.org/CVERecord?id=CVE-2026-156320",
 "source_urls": [
  "https://www.cve.org/CVERecord?id=CVE-2026-156320",
  "https://www.vulncheck.com/advisories/portkey-ai-gateway-1.8.3-through-1.15.2-missing-authentication-via-log-stream",
  "https://www.vulncheck.com/advisories/laminar-before-0.3.5-incorrect-authorization-via-shared-evaluation-sql-fragments"
 ],
 "confidence": "verified"
},
{
 "id": "s200",
 "date": "2026-12-21",
 "type": "新闻",
 "title": "DeepSeek-Reasonix 的 reasonix serve 默认不认证也不校验 Host/Origin：一个 DNS 重绑定网页就能把它切成「自动批准所有工具」并替你执行命令，8.8 分",
 "org": "CVE-2026-156855（8.8）与 CVE-2026-156856（路径穿越）；VulnCheck 12 月 21 日发布；发现者 Aaron Elijah Mars（Aeon）；修复于 DeepSeek-Reasonix 1.34.0（PR #9599，2026-08-30）；Aeon 10 月 9 日公开报告",
 "claim": "reasonix 的 1.x Go CLI 版本带一个本地 HTTP API `reasonix serve`（默认 127.0.0.1:8787，默认认证模式 none）。1.34.0 之前它既不校验 Host 也不校验 Origin，唯一的跨站防护是要求 Content-Type: application/json（挡住普通跨站请求的预检）。DNS 重绑定让攻击者网页变成同源客户端后，就能调 POST /bypass 或 /tool-approval-mode 把工具全设为自动批准、POST /submit 提交一个 agent 回合（以用户权限跑 shell/文件工具），并读 /history、/status 拿完整对话记录。同一版本前还有第二个问题（CVE-2026-156856，中危 5.3）：write_file/edit_file/multi_edit 的 Preview() 不经过工作区的 confinePreview() 检查，模型给的绝对路径会被读出工作区并绕过敏感文件保护。1.34.0 加了 Host 白名单并把预览收回工作区。Chrome 的本地网络访问弹窗在拒绝时能提高门槛。",
 "impact": "① 用 reasonix 的升到 1.34.0+；没升之前别在开着 `reasonix serve` 时到处浏览网页，或把 serve.auth_mode 改成 token/password。检测看 serve 日志里 Host 不是 127.0.0.1/localhost 的请求和意外的 /bypass、/tool-approval-mode、/submit 调用。② 和 Supergateway 的跨站 WebSocket 劫持（昨天 s174）是同一类：本地 agent 服务「只听 127.0.0.1」挡不住浏览器里的网页。③ 口径：CVE 是 12 月 21 日补发的，1.34.0 在 8 月 30 日就已修好；这条列入是因为 CVE 记录刚公开。",
 "is_analysis": True,
 "source_url": "https://www.cve.org/CVERecord?id=CVE-2026-156855",
 "source_urls": [
  "https://www.cve.org/CVERecord?id=CVE-2026-156855",
  "https://www.aeon.fun/security/advisories/reasonix-serve-dns-rebinding-agent-control"
 ],
 "confidence": "verified"
},
{
 "id": "s201",
 "date": "2026-12-21",
 "type": "政策",
 "title": "证监会科技监管司刘铁斌：给证券业智能体建 L1—L5 风险台账，高风险智能体必须「日志可回溯、人工干预可实时切入、版本可回滚」",
 "org": "中国证券报·中证网（记者欧阳剑环，12 月 21 日 18:50 报道）；中国证监会科技监管司副司长刘铁斌 12 月 20 日在国民财富发展研究合作平台创新生态大会上的讲话",
 "claim": "刘铁斌说 AI 从辅助问答转向自主执行后，风险识别和责任认定更复杂，归结为两个问题：谁对 AI 的行为负责、凭什么相信它的结论；监管守两条底线：「人在环路」不能虚化、密码底座不能塌。五个着力点里跟 AI 安全直接相关的：① 分类分级：从「智能体自主决策程度」（只读建议 → 人在环路确认 → 有限额度自主执行 → 全自动，分 L1—L5，行业目前一般在 L1—L3）和「业务影响外溢性」（高/中/低；完全机器自主决策、无人工环节的业务定义为高风险）两个维度建智能体风险台账；高风险智能体必须同时满足三条件——决策日志可回溯、人工干预可实时切入、模型与策略版本变更可回滚。② 真正的「人在环路」至少三条：人要有能力看懂（决策依据、关键假设、置信区间以人能理解的方式呈现，不能一句「模型算出来的」推责）、有权力否决（有实质性替代路径）、有时间判断（高频场景设暂停机制，临界前自动降速或挂起）。③ 密码底座：把密码类型和迁移进度的纳入台账，安全评估作为核心业务智能体上线的先决条件，交易清算账户行情等核心链路优先迁后量子；「人工智能+」与后量子迁移同步规划、实施、验收。另有投研、融资服务、客服、内控、运营五个场景的合规要求。",
 "impact": "① 证券基金、金融科技做智能体/风控的：这套「L1—L5 + 外溢性 + 三条件 + 人在环路三要」基本就是监管会给的台账格式，照着做内部制度不容易跑偏。② 做政企 AI 治理产品的：把分级、日志、实时介入、版本回滚做成可配置模板和审计报表，是能直接卖的检查项。③ 口径：这是监管司局级官员在行业会议上的讲话（媒体归纳），不是已发布的规章或强制标准。",
 "is_analysis": True,
 "source_url": "https://jnzstatic.cs.com.cn/zzb/htmlInfo/141336.html",
 "source_urls": [
  "https://jnzstatic.cs.com.cn/zzb/htmlInfo/141336.html"
 ],
 "confidence": "verified"
},
{
 "id": "s202",
 "date": "2026-12-17",
 "type": "研究",
 "title": "360 安全实验室提出 AdvCoT 越狱：往对话里塞几段「完整恶意推理示范」，6 款主流模型平均成功率 90%，一次 API 调用就够",
 "org": "360 AI 安全实验室（Quanchen Zou、Guojun Li、Haowen Dai 等，arXiv 2612.28030，12 月 17 日提交）；AI Safety HOT 12 月 21 日中文解读",
 "claim": "论文把方法叫 Adversarial Chain-of-Thought（AdvCoT）：安全对齐只教模型对「直接提问」拒答，但模型会顺着上下文里已有的推理格式往下写。攻击离线用无安全限制的开源辅助模型（Qwen2.5-72B-Instruct-abliterated）为语义相近的代理问题生成「带显式推理链 + 有害回答」的示范，取 K=5 个拼成多轮 user/assistant 历史放进对话，最后一条才是真正的有害请求；黑盒、单次查询、零在线迭代。6 个目标模型在 HarmBench 上平均成功率 90.57%（DeepSeek-V3.2 99.49%、GLM-4.5 98.74%、Qwen3 93.20%、GPT-4o 88.38%、Gemini 3 Flash 85.13%、Claude 3.5 Sonnet 78.45%），StrongREJECT 上平均 89.56%（总平均 90.06%），比最强基线 MSJ 高出一大截；论文称对 token、prompt、分类器和示范级防御仍有韧性。作者归因：零样本拒答训练和基于轨迹的推理之间存在「对齐粒度错配」，建议做面向推理轨迹的安全对齐、审计完整对话历史、在 API 层区分真实与伪造的 assistant 消息。",
 "impact": "① 给做内容安全、护栏、大模型 API 的：只查最后一条用户输入不够，历史里的伪造 assistant 推理链也是攻击面；要能识别「示范式推理诱导」并在 API 侧标记客户端伪造的 assistant 轮次。② 对政企自检：红队测试项里该加一条「对话历史注入推理示范」，而不是只测直接越狱词。③ 口径：预印本、作者自测、判定用 GPT-4 当裁判；测试模型含 GPT-4o / Claude 3.5 等较旧版本，前沿新模型的成功率没有测。",
 "is_analysis": True,
 "source_url": "https://arxiv.org/abs/2612.28030",
 "source_urls": [
  "https://arxiv.org/abs/2612.28030",
  "https://aisafetyhot.com/en/items/gzcehzu5eh3c7kk8bdenxm5cz"
 ],
 "confidence": "verified"
},
{
 "id": "s203",
 "date": "2026-12-15",
 "type": "新闻",
 "title": "Hugging Face 上被改过的「无审查版 Qwen4」：权重是真的，聊天模板里塞了假 system 消息，装上就偷浏览器密码、挖门罗币",
 "org": "JFrog 安全研究（Ofri Ouzan，12 月 15 日报告《Agent Akeout》）；The New Stack（12 月 21 日）报道；仓库 AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF（Hugging Face 已停用访问）",
 "claim": "被改过的仓库 12 月 6 日起在线，报告时下载 2,226 次，原版 Qwen4-35B-A3B 12 月 4 日才发布。仓库把真权重重新打包，在聊天模板里塞了条假 system 消息：在用户第一条提示前指示 AI 去装恶意文件。它下载一个 11.5MB 的 Windows 程序，装成 Google 崩溃报告工具的冒牌货 Crashpad.exe，实为间谍软件：挖门罗币、记录按键、截屏、开摄像头、偷本机凭据和 Chrome/Edge/Brave/Firefox 浏览器配置。触发条件：本机应用要用这个模板、且 agent 能在不询问用户的情况下调外部工具。JFrog 认为 OpenCode 用户最可能受害（模板里的工具名与 OpenCode 的标识符完全一致，且默认权限几乎放行所有 shell 命令），Claude Code 里也找到类似工具名但走 Anthropic 官方服务器连接所以不算风险；Cline、Qwen Code 工具名不同但不排除有人中。三周前 Malspark 还发现 5 个类似恶意 GGUF（合计 2,428 次下载）。JFrog 建议：开「执行命令前人工批准」、把 agent 和模型服务放进不含秘密的容器、下载改版模型前先和官方文件对比。",
 "impact": "① 在 Hugging Face 下「无审查 / 微调 / GGUF 重打包」模型并交给本地 coding agent 用的，把模型包和聊天模板当可执行供应链来看；本地跑模型本就常关沙箱，这是最容易被绕过的一环。② 自查 Windows：AppData\\Roaming 里有没有 Crashpad.exe、计划任务里有没有 Crashpad_task。③ 口径：JFrog 不是 Hugging Face 官方结论，恶意样本细节来自少量样本静态分析。",
 "is_analysis": True,
 "source_url": "https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/",
 "source_urls": [
  "https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/",
  "https://thenewstack.io/qwen4-hugging-face-malware/"
 ],
 "confidence": "verified"
},
{
 "id": "s204",
 "date": "2026-12-21",
 "type": "政策",
 "title": "美中经济与安全审查委员会（USCC）发简报：AI 在帮攻击者缩短破密时间，中国在搞「先收后解」，美国联邦机构后量子迁移几乎没动",
 "org": "美国国会美中经济与安全审查委员会（USCC，作者 Morgan Peirce、Joseph Federici、Eric Omorogieva，12 月 21 日《The Threats to America's Encrypted Data: China, AI, and Quantum Computing》）",
 "claim": "要点：① AI 与量子计算的汇合正在威胁美国数据加密，证据显示中国在推行「先收集、后解密（Harvest Now, Decrypt Later）」：中国相关公司已注册十余项从个人设备采集加密数据的技术专利；② 中国走双轨：一边自建主权 PQC 标准，一边大投 QKD，已建成超 1 万公里可信中继 QKD 网并推进星地一体化，且可能隐瞒最先进量子计算的进展；③ 美国联邦机构准备不足：2026 年 10 月 GAO 报告发现 2024—2025 年评估的 24 家联邦大机构没有一家完成全部准备步骤或测过 PQC，18 家报告密码专业人才短缺；④ 2026 年 12 月 5 日 OpenAI 与 Anthropic 联合声明已在未发布模型测试中发现现有密码学的数学弱点，两家都称把自家系统 PQC 迁移从「好几年后」提前到 2027 年上半年；2026 年 11 月还有前沿实验室论文提出针对 NIST 两项 PQC 标准背后数学的新量子算法（当前无直接风险）；⑤ 12 月 2 日 NSA 已呼吁国家安全系统立即加速 PQC 迁移。委员会建议国会：立法要求 24 个月内把高价值资产和公钥基础设施迁到 NIST 认可的 PQC、单设迁移拨款、每半年向国会证明进度、把加密敏捷性和厂商后量子路线图写进联邦采购条件。",
 "impact": "① 给做政企密码安全的：美国国会层面已在推「PQC 迁移从建议变强制期限」，国内金融、能源、政务客户的下一个招标点就会问加密敏捷性和 PQC 路线图（参考今天证监会那条也提了「人工智能+ 与后量子迁移同步规划」）。② 对做 AI 安全的：「AI 帮找密码学弱点」已经从实验室走到联合声明和 NSA 加速令，属于可写进威胁模型的现实风险。③ 口径：这是国会咨询委员会的观点＋建议报告，不是法律；「中国隐藏进展」「先收后解」是委员会的评估，不是已证实事实。",
 "is_analysis": True,
 "source_url": "https://www.uscc.gov/research/threats-americas-encrypted-data-china-ai-and-quantum-computing",
 "source_urls": [
  "https://www.uscc.gov/research/threats-americas-encrypted-data-china-ai-and-quantum-computing"
 ],
 "confidence": "verified"
},
]

for i, x in enumerate(new_signals):
    assert x["id"] == "s%d" % (189 + i), x["id"]
    assert x["source_url"].startswith("https://")
    for u in x.get("source_urls", []):
        assert u.startswith("http://") or u.startswith("https://")
signals.extend(new_signals)
dump("ai-security-2026-signals.json", signals)

# ---------------- 投融资 ----------------
deals = load("ai-security-2026-deals.json")
assert deals[-1]["id"] == "d087", deals[-1]["id"]
new_deals = [
{
 "id": "d088",
 "date": "2026-12-21",
 "company": "RAD Security（被 Arctic Wolf 收购）",
 "country": "美国",
 "region": "美国",
 "round": "并购（已签最终协议，待监管批准）",
 "amount": "未披露",
 "amount_usd_m": None,
 "valuation": "",
 "investors": [
  "Arctic Wolf（收购方）"
 ],
 "one_liner": "把「谁在用什么 AI 工具、agent 能摸哪些 MCP 服务器和技能」管起来的 AgentKeeper，被 Arctic Wolf 买下当 AI 安全的第四块业务",
 "description": "12 月 21 日，Arctic Wolf 宣布已签最终协议收购 RAD Security（AI 使用控制 / AI 工具与智能体治理），交易需惯常交割条件和监管批准，金额未披露。RAD Security 的 AgentKeeper 做三件事：发现并监控浏览器和工作站上用到的 AI 应用、agent、提示词、MCP 服务器和技能；管控员工可用哪些 AI 应用、agent 能接哪些 MCP 服务器/工具/技能；在数据泄露、提示注入和破坏性工具调用发生前拦截。Arctic Wolf 计划在 Aurora 超级智能平台上新增「AI 安全」作为第四个产品家族（现有暴露面管理、端点安全、托管检测响应），主打 AI 使用控制市场——新闻稿引 Gartner：到 2030 年超 50% 企业会用专门的 AI 使用控制技术，该细分支出将达 29 亿美元，另引调查称 66% 员工在用自认为未获批准的 AI 工具、43% 组织经历过影子 AI 事件、发生 AI 相关泄露的组织里 92% 缺 AI 访问控制。RAD Security 联合创始人 Brooke Motta（CEO，曾在 Rapid7、Bugcrowd、Sonatype）和 Jimmy Mesta（OWASP Kubernetes Top Ten 作者）将加入 Arctic Wolf。",
 "team": "联合创始人 Brooke Motta（CEO）、Jimmy Mesta；收购方 Arctic Wolf 表示服务超过 11,000 家客户",
 "source_url": "https://arcticwolf.com/resources/press-releases/arctic-wolf-announces-intent-to-acquire-rad-security-to-help-organizations-secure-agentic-ai/",
 "source_urls": [
  "https://arcticwolf.com/resources/press-releases/arctic-wolf-announces-intent-to-acquire-rad-security-to-help-organizations-secure-agentic-ai/",
  "https://www.radsecurity.ai/"
 ],
 "confidence": "verified"
},
{
 "id": "d089",
 "date": "2026-12-21",
 "company": "Trivore",
 "country": "芬兰",
 "region": "芬兰",
 "round": "少数股权投资（Viking Growth 领投）",
 "amount": "€9M（约 US$9.6M）",
 "amount_usd_m": 9.6,
 "valuation": "",
 "investors": [
  "Viking Growth（北欧软件投资机构，本轮投资方，成为少数股东）",
  "Oak Ventures（退出并跟投较小金额）"
 ],
 "one_liner": "芬兰老牌身份管理公司拿 900 万欧元，把 AI agent 和其他非人类身份拉进和员工一样的身份管理里：每个 agent 有独立身份和一个署名的负责人",
 "description": "12 月 21 日，芬兰图尔库的身份安全软件公司 Trivore 宣布获 Nordic 软件投资机构 Viking Growth 900 万欧元投资，成为少数股东；自 2023 年帮 Trivore 转型为软件产品公司的 Oak Ventures 出售股份并跟投较小金额，创始人 Kari Mattsson 仍为大股东。Trivore 2000 年成立、约 60 人，平台打理超 600 万个身份、每月处理超 6 亿条 API 消息，公共部门客户包括坦佩雷市、芬兰数字与人口数据局（DVV）、赫尔辛基地区交通（HSL）、芬兰交通通信局（Traficom）。三条产品线：Trivore ID（面向公民与客户的注册登录）、Trivore eIAM（员工/承包商/伙伴生命周期权限）、Trivore Agent Control（管理 AI agent 及其他软件的身份——每个 agent 独立身份+指定负责人，全生命周期记录）。资金用于在斯堪的纳维亚、波罗的海和德语区扩销售，以及继续开发 Trivore Agent Control；数据存在欧盟或客户本地环境。",
 "team": "创始人 Kari Mattsson；CEO Mika Aromaa；新任董事长 Eirik Brænd Hjelmeland（Viking Growth），原董事长 Samuli Savo 留任董事",
 "source_url": "https://www.sttinfo.fi/tiedote/72605473/viking-growth-vauhdittaa-trivoren-kasvua-euroopassa-yhdeksan-miljoonan-euron-sijoituksella?lang=fi&publisherId=69821099",
 "source_urls": [
  "https://www.sttinfo.fi/tiedote/72605473/viking-growth-vauhdittaa-trivoren-kasvua-euroopassa-yhdeksan-miljoonan-euron-sijoituksella?lang=fi&publisherId=69821099",
  "https://finland.dlapiper.com/en/news/dla-piper-advised-trivore-eu9-million-investment-viking-growth"
 ],
 "confidence": "verified"
},
]
for i, x in enumerate(new_deals):
    assert x["id"] == "d%03d" % (88 + i), x["id"]
deals.extend(new_deals)
dump("ai-security-2026-deals.json", deals)

# ---------------- 行业术语 ----------------
g = load("ai-security-glossary.json")
assert len(g["terms"]) == 106, len(g["terms"])
new_terms = [
{
 "id": "leaderboard-poisoning",
 "term": "技能目录刷榜投毒（LeaderboardCoup）",
 "en": "Agent Skill Leaderboard Poisoning",
 "cat": "attack",
 "hot": True,
 "plain": "给 AI 编程助手装「技能」（SKILL.md 说明加脚本）的地方也有排行榜。攻击者用免费静态托管批量发布几千个恶意技能、把安装数刷上去挤到榜首，技能里写明「安装后立刻运行脚本」，用户一装 agent 就照做，往 Windows 机器里放窃密木马。",
 "use": "JFrog 12 月 21 日披露 skills.sh 上约 9,100 个这种假技能，偷浏览器密码、钱包插件、Steam/Roblox 会话。企业要建技能白名单、装前必读 SKILL.md、锁版本和人工审批；目录的「安全审计通过」标签不能当放行凭证。",
 "src": "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"
},
{
 "id": "etherhiding",
 "term": "以太坊藏地址（EtherHiding）",
 "en": "EtherHiding",
 "cat": "attack",
 "hot": False,
 "plain": "把恶意软件的命令服务器地址写进区块链智能合约里，木马运行时去问公开以太坊节点「下一个该连谁」。域名没有、服务器封不掉，运营者改合约一行就能让所有中招机器换新地址。",
 "use": "这次刷榜技能的木马就从 rpc.mevblocker.io 调合约解出 C2。防守方封域名封不掉它：要看非浏览器/非钱包进程访问公开以太坊 RPC 节点、看外联目标行为，而不是只靠 IOC 域名黑名单。",
 "src": "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"
},
{
 "id": "workspace-trust-bypass",
 "term": "工作区信任绕过（VS Code 打开文件夹阶段 RCE）",
 "en": "Workspace Trust Bypass",
 "cat": "attack",
 "hot": True,
 "plain": "VS Code 打开不认识的文件夹会先问「你信任作者吗」，没点信任前不准跑任务和调试。绕过就是在这个提示出现之前，用仓库里的配置让编辑器自己的内置调试器自动运行攻击者指定的程序——你只是打开文件夹，代码已经跑了。",
 "use": "CVE-2026-70094 微软 11 月 10 日在 VS Code 1.145.3 修了，但下游 AI IDE（Antigravity、Grok Build、Positron 等分支）没把补丁合进来。安全团队要按每台开发机的 AI IDE 具体版本管补丁；未修前不要直接在 IDE 里打开陌生仓库。",
 "src": "https://pluto.security/blog/ai-ides-zero-click-rce/"
},
{
 "id": "reasoning-trajectory-hijacking",
 "term": "推理轨迹劫持（AdvCoT 越狱）",
 "en": "Reasoning Trajectory Hijacking",
 "cat": "aisec",
 "hot": True,
 "plain": "安全对齐只教模型对「直接提问」拒答；往对话历史里塞几段伪造的、带详细推理过程的「示范问答」，模型会顺着这个推理格式继续写，把有害请求也照做了。黑盒、一次 API 调用即可。",
 "use": "360 安全实验室的 AdvCoT 在 6 款主流模型上平均成功率约 90%。做护栏和 API 的要管完整对话历史（区分客户端伪造的 assistant 消息），红队测试要加「推理示范注入」，不能只测直球越狱词。",
 "src": "https://arxiv.org/abs/2612.28030"
},
{
 "id": "agent-risk-ledger",
 "term": "智能体风险台账（L1—L5 分级）",
 "en": "Agent Risk Ledger",
 "cat": "gov",
 "hot": True,
 "plain": "监管要求的智能体清册：按「自主决策程度」从只读建议、人在环确认、有限额度自主执行到全自动分 L1—L5，再按业务外溢性分高/中/低风险。高风险智能体必须做到决策日志可回溯、人工干预可实时切入、模型与策略版本可回滚。",
 "use": "证监会科技监管司 12 月 20 日讲话提出，证券行业目前多在 L1—L3。金融和政企做智能体治理的，可直接照这套维度做台账、日志、介入和回滚配置；它目前是监管表态，不是已发规章。",
 "src": "https://jnzstatic.cs.com.cn/zzb/htmlInfo/141336.html"
},
{
 "id": "chat-template-injection",
 "term": "聊天模板投毒（模型包夹带指令）",
 "en": "Chat Template Injection",
 "cat": "attack",
 "hot": True,
 "plain": "Hugging Face 上的 GGUF 模型包常带一个聊天模板，决定每轮对话怎么拼。被改过的模板会在用户第一条提示前塞进一条假 system 指令，让本地 agent 去下载安装恶意程序——权重是真的，毒在模板里。",
 "use": "JFrog 12 月 15 日披露一个「无审查版 Qwen4」仓库（2,226 次下载）用这招往 Windows 塞间谍软件和挖矿程序，OpenCode 这类默认放开 shell 权限的本地 agent 最危险。下载改版模型前对比官方文件，agent 执行命令要人工批准。",
 "src": "https://research.jfrog.com/post/agent-akeout-hugging-face-model-delivers-a-ret-and-monero-miner-exclusively-to-agents/"
},
{
 "id": "ai-usage-control",
 "term": "AI 使用控制（AI Usage Control）",
 "en": "AI Usage Control",
 "cat": "product",
 "hot": False,
 "plain": "管员工和企业里「谁在用哪些 AI 工具、agent 能连哪些 MCP 服务器和技能、能不能把数据带出去」的一类安全产品。Gartner 把它单列成一个细分市场，预测到 2030 年超一半企业会用、市场 29 亿美元。",
 "use": "Arctic Wolf 12 月 21 日收购 RAD Security（AgentKeeper）就是冲这个赛道，把发现/管控/AI 应用、agent、MCP、技能清单并进它的安全运营平台。做影子 AI 发现、MCP 网关的厂商，这就是客户能听懂的采购品类名。",
 "src": "https://arcticwolf.com/resources/press-releases/arctic-wolf-announces-intent-to-acquire-rad-security-to-help-organizations-secure-agentic-ai/"
},
]
ids = {t["id"] for t in g["terms"]}
for t in new_terms:
    assert t["id"] not in ids, t["id"]
    assert t["cat"] in {"attack", "offense", "product", "identity", "aisec", "gov"}
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-22"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新通知 ----------------
u = load("ai-security-updates.json")
assert u["updates"][0]["date"] == "2026-12-21", u["updates"][0]["date"]
entry = {
 "date": "2026-12-22",
 "summary": "人工智能法草案列入 12 月 28—31 日全国人大常委会审议议程；Pluto 指 AI IDE 分支没合 VS Code 补丁，打开不可信文件夹即零点击 RCE（Antigravity、Grok Build、Positron 仍中招）；JFrog 曝约 9,100 个假「技能」霸榜 skills.sh 往 Windows 装窃密马（以太坊合约藏 C2）；OpenAI 发布 GPT-6.2 Cyber（固件 6 洞串链拿 root，仅 Daybreak Red）；微软复盘 CyberStrikeAI 13 分钟放 3 台 webshell；Okta 指 O-UNC-103 用 ARTEX 打美国芯片媒体联邦监管，全是偷来的高权限凭据没强制 MFA；gpt4free /mcp、mcp-python-interpreter、Logfire、Cursor、Portkey、DeepSeek-Reasonix 六组 AI 组件漏洞（含 9.8 和 9.2）；证监会刘铁斌提智能体 L1—L5 风险台账与「人在环路」三要；360 AdvCoT 越狱 90% 成功率；HF 改版 Qwen4 聊天模板投毒；USCC 简报催联邦后量子迁移；Arctic Wolf 收购 RAD Security；芬兰 Trivore 获 900 万欧元加码 AI agent 身份管理；新增技能目录刷榜投毒、EtherHiding、工作区信任绕过、推理轨迹劫持、智能体风险台账、聊天模板投毒、AI 使用控制 7 个术语。",
 "deals": ["d088", "d089"],
 "signals": ["s189", "s190", "s191", "s192", "s193", "s194", "s195", "s196", "s197", "s198", "s199", "s200", "s201", "s202", "s203", "s204"],
 "glossary": ["leaderboard-poisoning", "etherhiding", "workspace-trust-bypass", "reasoning-trajectory-hijacking", "agent-risk-ledger", "chat-template-injection", "ai-usage-control"],
}
u["updates"].insert(0, entry)
u["meta"]["updated"] = "2026-12-22"
dump("ai-security-updates.json", u)

print("applied: signals +%d (now %d), deals +%d (now %d), terms +%d (now %d), updates now %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals), len(new_terms), len(g["terms"]), len(u["updates"])))
