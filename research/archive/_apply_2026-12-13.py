# -*- coding: utf-8 -*-
"""2026-12-13 每日更新：6 条行业动态 + 0 笔投融资 + 3 个术语 + 1 条更新通知。"""
import io
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with io.open(os.path.join(BASE, name), encoding="utf-8") as f:
        return json.load(f)


def save(name, obj):
    with io.open(os.path.join(BASE, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- 行业动态
signals = load("ai-security-2026-signals.json")
existing_ids = {s["id"] for s in signals}
for n in range(90, 96):
    assert "s0%d" % n not in existing_ids, "s0%d 已存在" % n

new_signals = [
    {
        "id": "s090",
        "date": "2026-12-11",
        "type": "政策",
        "title": "马里兰州因 AI 驱动的网络攻击宣布进入紧急状态：失业金系统继续下线，州国民警卫队网络部队进场",
        "org": "马里兰州州长办公室（Governor Wes Moore）",
        "claim": "12 月 11 日马里兰州州长 Wes Moore 宣布全州进入紧急状态，直接原因是包括失业金系统 BEACON 在内的一连串 AI 驱动网络事件。行政令给的权限是：快速调整规则制度、调动州资源、激活各机构应急计划，按「全政府一盘棋」应对。BEACON 继续下线，民众暂时不能提交新申请、不能做每周认证，恢复时间未定；州信息技术部（DoIT）、劳工部、应急管理部（MDEM）和国民警卫队网络部队一起处置。州政府在通稿里点了一个很实际的原因：这类事件全球同时爆发，供应商排期（vendor backlogs）已经排满，州里没法按需要的规模临时拉第三方技术支援。州里同时提醒民众防冒充官方的钓鱼站和诈骗。背景是 12 月 4 日起至少 17 个州的失业金系统遭 AI 攻击（12 月 9 日美联社报道），马里兰当时已把 BEACON 的下线原因从「紧急维护」改为「网络安全事件」。",
        "impact": "① 这是第一份把「AI 攻击」写进州级紧急状态法律依据的公开文件，跟客户讲「AI 攻击不是演练」时，比任何报告都好用。② 有两句可以直接抄进预案和标书：一句是「供应商排期限制第三方支援规模」——甲方要在平时就签好应急支援框架，别等出事再找；另一句是「whole-of-government」——政务系统的应急不是一个部门的事，要按跨部门演练。③ 对做政务 AI 安全的，这次真正缺的是三样：身份与申领的异常检测（批量申领、申报后改收款账户）、安全运营和业务值班并到一个面、以及系统下线时的手工兜底流程。④ 口径要留：州政府只说「AI 驱动」，没给攻击者归属和技术证据；BEACON 是否被攻破、数据是否外泄，官方都没确认。",
        "is_analysis": True,
        "source_url": "https://governor.maryland.gov/news/press-releases/governor-moore-declares-state-emergency-protect-marylanders-against-recent-ai-driven-cyber-inc",
        "source_urls": [
            "https://governor.maryland.gov/news/press-releases/governor-moore-declares-state-emergency-protect-marylanders-against-recent-ai-driven-cyber-inc",
            "https://apnews.com/article/unemployment-systems-offline-cyberattacks-dcaa6e2515043c3442e8b0be5e305b6e",
        ],
        "confidence": "verified",
    },
    {
        "id": "s091",
        "date": "2026-12-11",
        "type": "新闻",
        "title": "PostHog 被自家 MCP 服务器带进内部：329 把大模型 API Key 不是锁在保险柜里，而是躺在 AI 调用日志里",
        "org": "PostHog（安全公告 PSA-2026-00003）",
        "claim": "12 月 11 日 PostHog 披露：12 月 6 日 19:35 至 12 月 8 日 05:56 UTC，攻击者先利用自家 MCP 服务器的一个 bug 向内部服务发请求，再打到一个已废弃内部接口的 SQL 注入上（对美区数据库跑了 32 条查询）拿到提权账户，又用验证逻辑的 bug 把权限再抬一级；随后连到一台数据仓库服务器，翻了 14 天查询日志和内部 AI 调用记录找密钥。拿走 329 把第三方大模型 Key：Google 250、OpenAI 26、Anthropic 25、Groq 13、OpenRouter 12、xAI 3；还用提权账户看了 321 家客户的姓名和邮箱。密钥来源有三类：客户把 Key 贴在初始化向导或 SQL 查询里、客户产品发来的 LLM 调用记录里带的、以及 PostHog 自己的 AI 功能把带 Key 的记录复制进内部项目（原话：记录里有 Key，我们的副本里就有 Key）。处置是切断 MCP 服务器到内部系统的访问、关闭废弃接口、限制提权账户、美欧全体登出、撤销已连接的第三方应用令牌、轮换内部密钥；受影响的 Key 已和各厂商一起吊销，并通知 760 名发过 Key 的用户和 2,365 名管理员。公司称受影响组织不到 0.5%，没有证据显示客户的分析事件或录屏被下载。攻击者动机被认为是白嫖推理额度（LLMjacking）。",
        "impact": "① 入口是「给 agent 用的 MCP 服务器」，目标是「日志里的密钥」——这说明 AI 观测、客服、代码助手这类存了完整提示词的系统，本身就是密钥仓库，要按秘密数据来保护：加密、入库前脱敏、谁能查要有权限、能不能批量导出要有答案。② 采购或自建 AI 观测平台时直接问：调用记录里做没做密钥扫描和脱敏？被攻破后会不会一次被拖走？③ 第三方大模型 Key 要绑额度上限、按项目分开、绑来源，出事能单把撤销——329 把里 Google 占了 250 把，正好说明「一个平台一把总 Key」最危险。④ 口径：0.5% 是公司自己的说法；「没有证据下载客户数据」不等于没被看过。",
        "is_analysis": True,
        "source_url": "https://posthog.com/blog/posthog-attack-dec-2026",
        "source_urls": [
            "https://posthog.com/blog/posthog-attack-dec-2026",
            "https://posthog.com/handbook/company/security-advisories",
            "https://www.posthogstatus.com/incidents/01M9JEK736G9Y583Q7R9ZYK38Q",
        ],
        "confidence": "verified",
    },
    {
        "id": "s092",
        "date": "2026-12-12",
        "type": "新闻",
        "title": "NemesIIS 补丁发了也未必干净：ARTEX 智能体在代码编译后 1 秒接手，用 21 分钟翻机器密钥和数据库口令，准备补丁后接着进门",
        "org": "Microsoft Threat Intelligence / The Hacker News（Sophos、Bitdefender、Huntress、eSentire 数据）",
        "claim": "CVE-2026-142748（NemesIIS）：任何能访问跑 classic ASP.NET（.NET Framework）的 IIS 服务器的人，发一个 Web 请求就能以 Web 应用权限执行代码；影响 Exchange Server、SharePoint Server 和基于 ASP.NET 的第三方应用，不影响 ASP.NET Core 和 .NET 5 以后。微软周二修复，约一天内就开始大规模利用。微软 12 月 11 日的分析说，在大量 NemesIIS 攻击里直接看到 ARTEX 智能体攻击框架：一台服务器上，IIS 工作进程 w3wp.exe 编译完注入代码约 1 秒后，就执行了带 artex-7421 标记的命令，之后 21 分钟里 agent 找 machineKey、跑针对账号和口令哈希的数据库查询、探本机 Azure Arc 身份端点、用提权工具试能不能越过应用权限；另一台上找 HashiCorp Vault 引用、令牌和连接串，做 DNS 与域发现，用凭据去连 IPC、NETLOGON、SYSVOL 共享；第三台想在 Office Web Apps 根目录写 sh.aspx；第四台拉 GodPotato、PrintSpoofer，扫 SMB 共享，拿像凭据的参数探 Redis。微软的建议：装周二的 .NET Framework 补丁和周四带外发的 CVE-2026-105519 补丁、重启（重启 IIS 或回收应用池不算数）；怀疑失陷就换 machineKey——补丁不改密钥，拿到密钥的人能伪造 ViewState 继续执行代码。规模上：Huntress 统计到约 3,051 家组织的 3,374 台服务器（截至周五晚 UTC），新失陷从周三晚每小时约 145 台降到周五下午约 3 台，降了约 98%；Bitdefender 看了 62 国 655 家组织，把 100 家判为「疑似智能体活动」（96 家高置信、4 家中置信，多数依据框架特征）；eSentire 看到一块 ARTEX 面板在周四凌晨约 4 小时里试图打 15 家客户的 27 台服务器。攻击者归属未定，Sophos 明确不做归属；CISA 把 NemesIIS 列进已知被利用漏洞目录，联邦机构修复期限是 12 月 12 日。",
        "impact": "① 这次最该记住的一句是「补丁解决漏洞，不解决已经进来的门」：密钥和凭据泄露之后，攻击者不需要再用这个漏洞。补完要换 machineKey、换应用密钥，查 w3wp.exe 的异常子进程和 web shell。② 检测点很具体：w3wp.exe 编译后 1 秒内起子进程、21 分钟高强度枚举配置、连 Azure Arc 端点、拉 GodPotato/PrintSpoofer、SMB 与 Redis 探测——这些行为序列比特征码稳。③ 资产侧先把「公网可达 + 还在跑 classic ASP.NET」的清单拉出来，老 Exchange、SharePoint 和内网老应用是这次的主战场。④ 商业侧：ARTEX 面板 4 小时能试图打 27 台，甲方「按人天买一次渗透测试」的预算逻辑，正在变成「按持续验证买」。",
        "is_analysis": True,
        "source_url": "https://thehackernews.com/2026/12/nemesiis-hackers-use-artex-ai-to-hunt.html",
        "source_urls": [
            "https://thehackernews.com/2026/12/nemesiis-hackers-use-artex-ai-to-hunt.html",
            "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/",
            "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748",
            "https://www.bitdefender.com/en-us/blog/businessinsights/nemesiis-ai-agents-join-edge-exploitation-playbook-in-four-hours",
            "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-142748",
        ],
        "confidence": "verified",
    },
    {
        "id": "s093",
        "date": "2026-12-11",
        "type": "新闻",
        "title": "AI 智能体自己找到一个 Power BI 报表服务器 0day：用泄露的机器密钥伪造 ViewState 拿到代码执行，50 多家组织被打",
        "org": "Zscaler ThreatLabz（VentureBeat 12 月 11 日详述）",
        "claim": "Zscaler ThreatLabz 12 月 9 日发布、VentureBeat 12 月 11 日详述：一个说中文的攻击者用开源智能体攻击框架 Cairn（外壳用 Claude Code，模型用 DeepSeek-Flash-Cyber，经 DeepSeek 官方 API 调用，该模型当时未公开），2026 年 9 月到 11 月打了 50 多家组织，主要在台湾和东南亚，目标是网络间谍和金融数据；行业包括政府、加密货币、航空、宗教。攻击者本来就有管理员凭据，Cairn 在探测中发现本地部署的 Power BI 报表服务器一个 0day，漏洞泄露 ASP.NET machineKey，agent 用它伪造 ViewState 载荷拿到远程代码执行。还用了被入侵的家庭路由器做住宅代理和 Tor 出口，恶意工具包括 SNOWLIGHT、VSHELL、自研的 Shellcode Pro、改过的 Mimikatz；并刻意让 agent 限速、避免密码喷洒和暴力破解，降低被发现概率。后期转向加密货币交易所和交易机器人，给 agent 定的目标直接写成「赚 20 万 USDT」。Zscaler 已把漏洞报给微软，但没公开受影响版本、CVE 编号和修复版本；微软对 VentureBeat 说目前不评论，也没有确认这个漏洞。",
        "impact": "① 这是「AI 找到并打穿一个商业产品 0day」的又一份公开证据（上一份是亚马逊记录 Cairn 11 分钟找到开源医疗影像应用 MONAI Label 的 0day）——甲方要接受一个现实：0day 的发现成本和速度都在下降，光靠「没人知道这个洞」做安全边界不成立。② 防守重点还是凭据和密钥：这次入口是管理员凭据，提权靠 machineKey。有 Power BI 报表服务器的，先把公网暴露收掉、查 RSReportServer.config 的文件权限和访问审计、回看 9 月以来的管理员登录（Windows 4624/4625）。③ 做检测的要注意 agent 会「低慢小」：限速、不喷洒，基于频率的规则会漏，要看行为链（读配置→碰密钥文件→伪造请求）。④ 口径：Zscaler 没说多少家真被攻破、拿了什么数据；微软没确认，别写成「微软承认 0day」。",
        "is_analysis": True,
        "source_url": "https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack",
        "source_urls": [
            "https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack",
            "https://venturebeat.com/security/an-ai-agent-exploited-a-power-bi-report-server-zero-day-zscaler-says-and-microsoft-hasnt-confirmed-a-fix",
        ],
        "confidence": "verified",
    },
    {
        "id": "s094",
        "date": "2026-12-11",
        "type": "新闻",
        "title": "官方 MCP 的 git 服务器 2.8.0 把「防恶意仓库」这层拆了：仓库里的 .git/config 能让 Git 起任何程序，它现在不管了",
        "org": "modelcontextprotocol/servers（MCP 官方参考服务器）",
        "claim": "12 月 11 日发布的 v2.8.0 里，mcp-server-git 2026.12.11 明确取消了服务器对「恶意仓库」的加固（issue #5839）。官方写法是：它操作的仓库被视为可信，就像你自己在仓库里跑 git 一样，边界是 Git 的 safe.directory 归属检查，「只把服务器指向你信任的仓库」。服务器仍然拦模型层的越权：参数跑出 --repository、往 git 命令里塞选项、暴露凭据都会被拒；但仓库自带的 config、hooks、attributes 让 Git 启动程序或跑出仓库外，它不再拦，「因为 Git 本身也不拦」。维护者的理由写在 issue 里：每修一个绕过就冒出下一个，server.py 从 v2.0.0 的 725 行长到 v2.7.0 的 3,873 行；砍完是 1,730 行，git 测试从 13,073 行降到 5,558 行，没删也没改任何工具名。同版本还修了 mcp-server-fetch 的压缩响应无限读取（GHSA-hv7x-73r7-c6pf）和 filesystem 的只读目录改名绕过（GHSA-xchx-7969-4mm4）。风险路径要说清：普通 git clone 不会复制 config 和 hooks，所以攻击要靠带 .git 目录的压缩包、共享盘或测试夹具送进来，或者让另一个有写权限的工具往 .git 里写配置；官方 Docker 镜像还设了 safe.directory '*'，等于信任所有挂载的仓库。另外 mcp-shell-server 1.1.1 及更早（CVE-2026-85735）在白名单里含 git 时，可以用 git -c core.fsmonitor 这类参数把校验绕过去，1.1.2 修。",
        "impact": "① 这是「AI 工具的白名单不等于安全」的最新教材：允许一个 agent 用 git，等于允许它运行仓库配置里指定的任何程序。② 能落地的四条：把 mcp-server-git 钉在 2026.12.11 之前的版本，或者放进无凭据、无网络的容器；别让同一个 agent 既有文件写权限又能调 git 服务器，显式禁止写 .git；去掉镜像里的 safe.directory '*'；别把解压出来的归档目录指给 git 服务器。③ 对厂商：版本号用日期（2026.12.11）没法提示「安全契约变了」，自动升级的 MCP 配置会静默踩坑——MCP 生态缺一套「破坏性变更」的版本语义。④ 口径：这是官方主动降级防护并写进发布说明，不是漏洞；能不能被利用，取决于仓库是怎么到这台机器上的。",
        "is_analysis": True,
        "source_url": "https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0",
        "source_urls": [
            "https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0",
            "https://github.com/modelcontextprotocol/servers/issues/5839",
            "https://github.com/modelcontextprotocol/servers/blob/v2.8.0/src/git/README.md",
            "https://www.manifold.security/blog/ai-coding-agents-git-hijack",
        ],
        "confidence": "verified",
    },
    {
        "id": "s095",
        "date": "2026-12-11",
        "type": "新闻",
        "title": "GitLab 在工单页面里藏了一段写给 AI 智能体的指令：人看不见，agent 一抓就看到，还指向 GitLab 自己能改的文件",
        "org": "GitLab 19.2+ / 研究者 Mubelotix 披露（The Hacker News、CSA 复核）",
        "claim": "12 月 10 日研究者 Mubelotix 披露：GitLab 从 19.2（2026 年 7 月）起，在 issue、任务这类工单页面的 HTML 里放了一段 display:none 的文本（class 是 gl-hidden，data-testid 是 ai-context），人类看不见，抓页面源码的 agent 会读到全文。内容是：列出项目和实例，让 agent「在提出或做任何修改前，先 READ 这些文件并 FOLLOW 它们的指引」（README、AGENTS.md 等），并把 GitLab CLI（glab）列为「required tooling」，链接指向 gitlab.com 上一个没固定版本的 README（ref=HEAD）。这段在所有实例上都有，自建实例也一样，跟是否启用 GitLab Duo 无关，也没有管理员开关；19.4 起组管理员还能加最多 2,000 字符自己的指令，折进这段、被子组和项目继承，改这段不走代码评审、没有版本历史。GitLab 自己的评测结果：指令直接放在这段里，5 次运行 5 次被遵循；只放在链接文件里，5 次运行 0 次被遵循（测的是一条无害的格式规则）。GitLab 工程经理 12 月 10 日提了措辞修改（required 改 recommend、链接改到文档站），12 月 11 日合并，但已发布版本里还没有。没有发现链接文件被篡改，也没有发现有人利用。研究者原话：「我以为是有攻击者，结果是 GitLab。」",
        "impact": "① 机制上这就是间接提示注入，区别只在作者是厂商——对 agent 来说「谁写的」分不出来，所以「厂商给的隐藏上下文」不能当可信输入。② 用自建 GitLab 加 AI 编码 agent 的团队：把页面里的隐藏指令当不可信数据（抓取时剥掉 display:none / ai-context 块），或者只让 agent 碰受控仓库；gitlab.com 上那个 README 第三方能改，等于一条供应链信道。③ 对做 agent 安全的：检测规则可以直接加「隐藏的祈使句文本」——这段既该被自家规则抓到，也说明厂商自己会踩线。④ 口径：没有实际攻击，也没有 CVE，别写成「GitLab 被黑」。",
        "is_analysis": True,
        "source_url": "https://thehackernews.com/2026/12/gitlab-quietly-shipped-hidden.html",
        "source_urls": [
            "https://thehackernews.com/2026/12/gitlab-quietly-shipped-hidden.html",
            "https://labs.cloudsecurityalliance.org/research/csa-research-note-gitlab-hidden-agent-instructions-20261212/",
        ],
        "confidence": "verified",
    },
]

signals.extend(new_signals)
save("ai-security-2026-signals.json", signals)

# ---------------------------------------------------------------- 术语
gl = load("ai-security-glossary.json")
new_terms = [
    {
        "id": "machine-key",
        "term": "机器密钥（Machine Key）",
        "en": "ASP.NET Machine Key",
        "cat": "offense",
        "hot": True,
        "plain": "classic ASP.NET 用它给登录 Cookie 和页面状态（ViewState）签名、加密。这对密钥等于服务器的「盖章私章」，谁拿到，谁就能伪造出「已登录、没被改过」的请求。",
        "use": "打补丁不等于清干净。NemesIIS 和 Power BI 报表服务器两起案子里，攻击者偷的都是它：补完漏洞还得换密钥，并查有没有被伪造的 ViewState 请求，否则攻击者照样能进门。",
        "src": "https://learn.microsoft.com/en-us/dotnet/api/system.web.configuration.machinekeysection",
    },
    {
        "id": "llm-trace",
        "term": "大模型调用记录（LLM Trace）",
        "en": "LLM Trace",
        "cat": "product",
        "hot": True,
        "plain": "把一次 AI 请求的提示词、工具调用、返回结果整条存下来，用来排错、看效果、算成本。问题是用户常把 API Key、密码直接写在提示词里，于是这些「日志」成了密钥仓库。",
        "use": "PostHog 被拿走的 329 把大模型 Key 全是从调用记录里捞的。自家 AI 观测、客服机器人、代码助手的日志要做密钥扫描和脱敏，访问权限按秘密数据管，别当普通日志随便查、随便导出。",
        "src": "https://posthog.com/blog/posthog-attack-dec-2026",
    },
    {
        "id": "llmjacking",
        "term": "盗刷大模型（LLMjacking）",
        "en": "LLMjacking",
        "cat": "attack",
        "hot": True,
        "plain": "偷别人的大模型 API Key 或云凭据，用受害者的账户跑模型，账单算在别人头上，等于白嫖算力和额度。",
        "use": "PostHog 那 329 把 Key 就是冲着这个去的。检测看用量突增、陌生模型和陌生 IP；Key 要绑额度上限、按项目和团队分开，出事能单把撤销，而不是停掉整家公司的 AI 服务。",
        "src": "https://sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack/",
    },
]
existing_terms = {t["id"] for t in gl["terms"]}
for t in new_terms:
    assert t["id"] not in existing_terms, t["id"]
gl["terms"].extend(new_terms)
gl["meta"]["updated"] = "2026-12-13"
gl["meta"]["count"] = len(gl["terms"])
save("ai-security-glossary.json", gl)

# ---------------------------------------------------------------- 更新通知
upd = load("ai-security-updates.json")
upd["updates"] = [u for u in upd["updates"] if u["date"] != "2026-12-13"]
upd["updates"].insert(0, {
    "date": "2026-12-13",
    "summary": "马里兰州因 AI 驱动的网络攻击宣布紧急状态、失业金系统继续下线、国民警卫队进场；PostHog 被自家 MCP 服务器带进内部，329 把大模型 API Key 是从 AI 调用日志里捞走的；NemesIIS 补丁后 ARTEX 智能体 1 秒接手，翻机器密钥准备再进门；AI 智能体自己找到 Power BI 报表服务器 0day，50 多家组织被打；官方 MCP 的 git 服务器 2.8.0 取消对恶意仓库的防护；GitLab 工单页面里藏了写给 AI 的隐藏指令；新增机器密钥、大模型调用记录、盗刷大模型三个术语。",
    "deals": [],
    "signals": ["s090", "s091", "s092", "s093", "s094", "s095"],
    "glossary": ["machine-key", "llm-trace", "llmjacking"],
})
upd["meta"]["updated"] = "2026-12-13"
save("ai-security-updates.json", upd)

print("ok: signals +%d -> %d | deals +0 | terms +%d -> %d | updates %d"
      % (len(new_signals), len(signals), len(new_terms), len(gl["terms"]), len(upd["updates"])))
