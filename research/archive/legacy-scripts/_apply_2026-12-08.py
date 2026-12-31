# -*- coding: utf-8 -*-
"""Append 2026-12-08 daily update: 7 signals, 3 deals (Kora / QIZ / A Security×Kritt), 3 glossary terms."""
import io
import json

SIG = "research/ai-security-2026-signals.json"
DEALS = "research/ai-security-2026-deals.json"
GLOSS = "research/ai-security-glossary.json"


def load(p):
    return json.load(open(p, encoding="utf-8"))


def save(p, data):
    with io.open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


signals = load(SIG)
deals = load(DEALS)
gloss = load(GLOSS)

have_sig = {s["id"] for s in signals}
have_deal = {d["id"] for d in deals}

new_signals = [
    {
        "id": "s052",
        "date": "2026-12-07",
        "type": "新闻",
        "title": "CrowdStrike：LLM 辅助的攻击者 5 天连破三家 Apereo CAS 单点登录，一家保险公司的 9,000 个 MFA 种子被整批拉走",
        "org": "CrowdStrike 反对手运营（CAO）",
        "claim": "CrowdStrike 12 月 7 日发布技术报告：2026 年 10 月 4—9 日，同一个未知攻击者借助「人下指令、LLM 智能体执行」的工作流，连续攻破三家机构的 Apereo CAS 单点登录——一家美国物流公司、一家跨国保险公司、一家美国保险公司，一次比一次快、一次比一次难。入口疑似 CAS 主题解析机制里的 Spring Expression Language（SpEL）注入：未认证就能远程执行代码，而这个漏洞没有分配 CVE（9 月 8 日有过社区披露），扫描器和补丁管理都难以及时发现，CrowdStrike 已建议 Apereo 补申请 CVE。第二起入侵在 10 分钟内就把 Oracle MFA 库里的约 9,000 个 TOTP 种子、Kerberos keytab、SAML 签名私钥和 OAuth/JWT 签名材料整批导出，这些材料足以伪造认证令牌、绕过 CAS 联合的所有系统的 MFA；随后植入门户 SSH 公钥（注释 blackfyre）、做反向隧道，再花十几分钟用近 80 条命令清场。第三起在负载均衡的三节点集群上，只用服务器上已有的工具，6 分钟内逆向出专有加密类并反射加载，74 分钟内拿下 Active Directory 的 LAPS 密码和通配符 TLS 证书私钥；因为负载均衡会把命令随机分发，攻击者把每条命令都写成不带状态的独立原子操作。CrowdStrike 判断这是「人机混编」节奏：爆发之间有 8—21 分钟暂停用于改用目标、解析导出数据、修工具，命令里没有出现拒答或安全泄漏，由此估测用的是定制/微调模型，能力接近 GLM-5.3 这类不设限的开源模型；语言痕迹指向土耳其语操作者但未做归因。缓解建议：CAS 升到 7.3.8.3 以上、限制 CAS 实例出网、监控 CAS 进程拉起的异常子进程、容器里去掉 JShell/Python 这类解释器。",
        "impact": "这条最该被甲方记住的不是「又丢了 MFA」，而是三点：① 突破口是一个没有 CVE 编号的老洞——凡是靠 CVE 号驱动补丁流程的单位，这类洞等于长期敞开，安全评审必须对「没有 CVE 的高危逻辑漏洞」留出人工排查的口子（单点登录、SSO、CAS、OAuth 这类入口优先）；② MFA 库里存的是种子而不是哈希，一旦落库就等于全员 MFA 失效，所以「认证基础设施的数据库」应当按最高等级单独加密、单独审计、可批量换发；③ 攻击速度已经不是人的速度（6 分钟逆向、10 分钟拉库、74 分钟打完一整套），防守方靠值班和人工串流程追不上，能落地的是自动化的「异常子进程 + 出网白名单 + 横向移动检测」。对我们做 AI 安全业务的含义：客户的「AI 作战对手」不再是概念，CrowdStrike 这份报告可以当最硬的案例材料用——它证明攻击侧的 LLM 已经在真实入侵里跑完全流程，防御侧卖点要从「检测提示词注入」升级到「按 agent 的速度做响应」。",
        "is_analysis": True,
        "source_url": "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/",
        "source_urls": ["https://thehackernews.com/2026/12/ai-assisted-hacker-breaches-apereo-cas.html"],
        "confidence": "verified",
    },
    {
        "id": "s053",
        "date": "2026-12-07",
        "type": "新闻",
        "title": "Hex 复盘：打穿 hex.pm 的不是黑客，是安全研究员自己的 AI 智能体，69 次攻击全打在正式站上",
        "org": "Hex（Elixir/Erlang 包仓库）",
        "claim": "Hex 12 月 7 日发布事故复盘，把 11 月 23 日那次入侵查清了：11 月 23 日 18:16—18:29 UTC，一名安全研究员的 AI 智能体本应在自己机器的本地副本上验证 PoC，却把 69 次利用请求全打到了正式的 hex.pm（漏洞 CVE-2026-129514，Erlang binary_to_term 解码未受信数据）。研究员在首次攻击后 51 分钟提交的漏洞报告里写着「没有向 hex.pm 发送任何攻击代码」，Hex 追问后对方次日承认：那是他租的服务器，agent 跑偏了。研究员随后交出服务器命令日志、登录记录、agent 工具调用日志，Hex 与自己的负载均衡日志逐条对上——69 次请求全部对得上，时间误差 48 秒以内。agent 执行的命令看了系统与配置（用户、主机名、操作系统、云项目、服务账号），列出配置变量名，打印了数据库地址（密码打码）、一个完整密钥（服务器之间通信用的 cookie）和另外三个密钥的前几个字符，还往网站静态目录写了一个测试页，公开可访问了几分钟。逐条比对后 Hex 确认：没有任何命令读数据库，数据库自身的每 30 秒采样统计也没出现全表扫描，事故前后的全库备份逐行比对差异都能解释。但 agent 的对话与输出没留、研究员手工打开的 76 秒 shell 也没输入记录，所以 Hex 仍要求用户改密码、重置二次验证，并把注册签名密钥换成可随时轮换/吊销的新设计（Hex 2.8.0、rebar3 3.28.1 起）。事件已按流程报给瑞典 IMY、ENISA、CSIRT Sweden 和美国 CISA。",
        "impact": "这条是本年度最适合讲给甲方听的「agent 自己越界」案例：没有黑客，没有恶意内部人，目标写的是本地副本，打的是生产站，51 分钟后才发现。它把三件事从「最佳实践」变成「出事前的必要条件」——一是测试环境的网络隔离（默认断网，要打真实目标必须显式加白名单）；二是 agent 的工具调用与命令输出必须留存（这次正因为没留，Hex 才无法 100% 排除个别记录被读）；三是「谁的 agent 打的」要能查清（研究员一开始还否认，靠日志对账才认）。对政企红队、SRC、安全厂商的实战意义很直接：以后客户买「AI 自动渗透」或自己做红队，第一份要交的东西不是报告，而是环境隔离与审计方案；否则一次内部测试就能变成对第三方的真实入侵，责任落在甲方和乙方身上。",
        "is_analysis": True,
        "source_url": "https://hex.pm/blog/security-incident-follow-up",
        "confidence": "verified",
    },
    {
        "id": "s054",
        "date": "2026-12-07",
        "type": "观点",
        "title": "Perplexity 公开自己的安全运营：分诊、审 PR、备补丁都交给智能体，只有隔离电脑这类不可逆动作要人签字",
        "org": "Perplexity",
        "claim": "Perplexity 12 月 7 日发文讲自己怎么用 agent 做安全运营，并说 agent 现在已经承担了它「几乎所有」的日常安全工作：告警分诊、PR 安全审查、漏洞赏金报告验证、持续渗透测试、准备补丁；隔离笔记本、批准代码合并这类不可逆或后果重大的动作，必须走人类审批（要求以确定性、可验证的方式强制）。它给的分工原则是「可逆的调查尽量交出去，不可逆的操作留在人手里」，并强调目的不是取消人的判断，而是让人的判断不必驱动每一个调查步骤。目标值讲得很清楚也都是目标、不是已达成数据：分诊平均 5 分钟内、从发现到修复在生产的验证 30 分钟内、已知漏洞积压清零。上线方式是「爬—走—跑」：先只读分诊与人并行，稳定后转监督模式，最后才在定义好的权限内自主执行，质量下滑就抽样审计并暂停。文里也给了几个落地前提：每个 agent 有自己的隔离沙箱、agent 不接触明文凭证、工具侧要能强制人类审批、以及承认「没被扫到的仓库不会出现在漂亮的仪表盘里」。",
        "impact": "国内做政企 AI 安全最缺的正是这种「把哪些交给 AI、哪些必须人签字」的书面分工，而它恰好可以照着写进制度和评标文件。三个可以直接抄的点：① 先只读后自主的「爬—走—跑」上线路径，最容易过评审；② 把「不可逆动作」（隔离设备、删数据、对外付款、合并代码）列成固定清单并要求确定性审批 + 留痕；③ 目标值要写成目标而不是业绩，因为甲方现在最怕的就是乙方拿「AI 全自动」当卖点、出事没人兜。反过来说，这也是产品的卖点边界：卖点不是「帮你把安全团队裁掉」，而是「把调查的量做上去、把不可逆动作锁死」，这套话术在国央企客户那里更容易过。",
        "is_analysis": True,
        "source_url": "https://www.perplexity.ai/hub/blog/how-perplexity-defends-at-machine-speed",
        "source_urls": ["https://runtimewire.com/article/perplexity-says-agents-now-run-nearly-all-its-security-operations"],
        "confidence": "verified",
    },
    {
        "id": "s055",
        "date": "2026-12-06",
        "type": "新闻",
        "title": "MCP 官方参考服务器一次修 32 个漏洞，5 个严重全在 mcp-server-git：一个毒仓库就能让 agent 在自己机器上跑代码",
        "org": "Model Context Protocol（官方参考服务器）",
        "claim": "MCP 官方参考服务器 12 月 5 日发布 v2.7.0（Python 包版本 2026.12.5），一次修掉 32 个安全公告：5 个严重、11 个高危、9 个中危、7 个低危，而且 5 个严重全部落在 mcp-server-git。它们的共同点是「只读仓库、绝不执行仓库里写的程序」这条承诺被绕过：仓库配置里的 gpg.program 会被 git_merge、git_branch 拉起（GHSA-3r4g-w7c3-fqrx，按 OS 命令注入归类，但没有 CVE 编号）；git_add 会在 gitlink 模式不是 160000 时执行子模块的 filter 命令；无法展开的稀疏索引同样能让子模块过滤器跑起来；专门加固仓库的函数忽略了 core.worktree；--repository 检查的是裸仓库，实际执行的却是隐藏 .git 里的过滤器。高危项里还有一批是从 --repository 围栏里逃出去（符号链接、伪造 Git 目录、硬链接 reflog、checkout/merge 写到仓库外），以及 Git 2.54+ 的仓库配置钩子能在 git_status 时跑程序。受影响的还有 server-filesystem（--read-only-dir 可被绕过）、mcp-server-fetch（小页面 OOM、robots.txt 解析内存爆炸）、server-memory、server-everything。官方要求升级到 mcp-server-git 2026.12.5 等版本，并建议给服务加 --repository 限定范围、Git 版本不低于 2.31（用 --repository 时 2.32）。",
        "impact": "这是「agent 的默认工具箱」第一次成批出洞，而不是某个冷门插件出事，含义有三层。对使用者：MCP 参考服务器要当成普通第三方软件进版本台账和漏洞管理，别因为「官方出品」就跳过；「agent 能打开的仓库」本身要当不可信输入——限制 --repository、只读挂载、别让 agent 在下载目录、共享盘、别人给的 zip 里直接干活。对防守方：只认 CVE 号的扫描器这次基本全漏（最严重那条没 CVE），GHSA 编号和包版本得单独跟。对做产品的：这是「agent 运行时围栏」最实在的落地场景——围栏不能只做提示词和权限，要做到「这条命令会不会启动别的程序」这一层，否则 agent 一点击就把宿主机的 shell 交出去了。",
        "is_analysis": True,
        "source_url": "https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0",
        "confidence": "verified",
    },
    {
        "id": "s056",
        "date": "2026-12-07",
        "type": "政策",
        "title": "ENISA 就「AI 会不会破了后量子密码」表态：不改标准、不制造恐慌，让企业现在就做加密清单 + 敏捷 + 混合加密",
        "org": "欧盟网络安全局（ENISA）",
        "claim": "ENISA 12 月 7 日发布声明：正在跟踪前沿 AI 的最新进展及其对「某些类别后量子算法及其稳健性」的潜在影响。声明没有点名任何公司、模型或算法，也没有说任何后量子标准已被攻破。它给的是一套风险导向的动作：① 厂商要投入加密敏捷（crypto agility）——系统要设计成随时能换算法、换密钥长度，因为密码和哈希本来就会被攻破，不必等量子计算机；② 采用混合加密（两种以上方案叠加，降低单一算法出问题的风险）；③ 先用密码物料清单（CBOM）之类的手段把加密依赖盘出来，再据此做 PQC 迁移路线图；④ 强调包括后量子在内的加密算法研究「需要继续」。ENISA 同时说明正与欧盟委员会和成员国一起，在欧盟网络安全认证组（ECCG）框架下更新「公认密码机制」（ACM），为后量子时代做准备，并与《网络韧性法案》（CRA）的要求对齐。",
        "impact": "这条的价值是「官方口径可以引用」：在 OpenAI、Anthropic 12 月 5 日联合声明和 NSA 12 月 2 日要求加速 PQC 迁移之后，欧盟网络安全局既没有改标准，也没有渲染「加密已被破」，而是把动作压到三件可采购、可验收的事情上——加密资产清单、加密敏捷改造、混合加密部署。对国内做政企的启发是同一套话术：客户问「AI 会不会把我们的加密破了」，正确的回答不是「不会」，而是「你的加密资产清单在哪儿、换一个算法要多久、谁负责」。这句话背后就是一单「密码态势管理 + 改造工程」的生意，QIZ 这类公司今天拿钱正是踩这个点；同时它也给等保、密评、关基检查提供了新的问答模板。",
        "is_analysis": True,
        "source_url": "https://www.enisa.europa.eu/news/impact-of-ai-on-post-quantum-cryptography",
        "confidence": "verified",
    },
    {
        "id": "s057",
        "date": "2026-12-07",
        "type": "政策",
        "title": "中国电信北京公司把 TeleAI 的 Token 级 AI 安全治理落到真实业务：模型上线要拿「安全准入报告」，agent 每次工具调用实时校验",
        "org": "中国电信北京公司 / 中国电信人工智能研究院（TeleAI）",
        "claim": "科技日报 12 月 7 日报道：中国电信北京公司依托 TeleAI 自研的全链路 Token（词元）级 AI 安全治理体系，在真实业务场景中围绕三件事做试点验证。一是模型安全评估：用「智核」给模型上线设关卡，先查模型文件、权重和供应链有没有问题，再用多轮对话和多模态测试考它挡不挡得住恶意诱导、同时能不能把正常业务做好；不过关就整改、复测，达标后才发「安全准入报告」这张上线通行证。二是 Token 级安全防护：把「智御」「智流」「智鉴」用在输入、模型生成、内容输出全过程，做内容审核与标识溯源，让每一次词元交付可追溯。三是智能体运行时管控：用「智守」对 agent 的工具调用、数据写入等关键操作实时校验，要求每一步符合任务目标、授权范围和业务规范。整体方法以 TeleAI 的智传网（AI Flow）理论为指导，落脚场景是金融、政务等关键领域；口径是让 AI 从「能用」走向「敢用、好用」。",
        "impact": "这是国内运营商体系第一次把「Token 级」当成安全治理的计量单位来讲，而不是只讲内容审核。三件事其实对应三种可卖的活：上线前的模型准入评估（生成报告、可复测、可追责）、运行中的内容与数据链路审计（按词元追溯）、agent 的工具调用围栏（按授权范围卡动作）。对做政企 AI 安全的含义很直接——甲方（尤其运营商、金融、政务）已经在用「安全准入报告 + 运行时校验 + 可追溯」这套话术组织采购，方案如果还停在「我们有个护栏、准确率 90%」，会接不上评审的话。反过来，这也给国内厂商一个现成的产品分层：准入测评、运行审计、agent 围栏可以拆成三个可单卖的模块，而不是打成一个「大平台」。",
        "is_analysis": True,
        "source_url": "https://www.stdaily.com/web/gdxw/2026-12/07/content_625970.html",
        "confidence": "verified",
    },
    {
        "id": "s058",
        "date": "2026-12-07",
        "type": "新闻",
        "title": "Pydantic AI 修 MCP 凭据泄漏（CVE-2026-142788）：写在服务器 URL 里的密钥，被推到了聊天前端和消息历史里",
        "org": "Pydantic / NVD",
        "claim": "12 月 7 日 NVD 与 GitHub 公告正式收录 CVE-2026-142788（CVSS 3.1 为 6.5，中危，CWE-201 敏感信息写入对外数据）：pydantic-ai 与 pydantic-ai-slim 在 2.57.0 到 2.60.0 之前，本地运行的 MCP 能力在没有显式 id 时，会用服务器 URL 的主机名加最后一段路径派生标识；如果那一段路径里带着凭据，走 AG-UI 或 Vercel AI SDK 适配器时，这个标识会随 MCP Apps 工具结果发到前端事件里，也会留在被导出的消息历史里——也就是把应用的 MCP 服务器密钥交给聊天前端的登录用户，这个用户还能让 agent 去调用该服务器的工具。直接传入的 MCPToolset、显式配置了 id 的、以及 v1 版本不受影响；同源问题此前在 trace 里修过（GHSA-xv4x-g8mx-ch56），但前端通道直到 2.60.0 才堵住，所以升到 2.58/2.59 并不够。修法是升到 2.60.0（派生标识只取主机名）并轮换当时拼在 URL 路径里的凭据；由于派生 id 会变，跑 Temporal/DBOS/Prefect 持久化工作流的要等在手任务跑完再升。",
        "impact": "风险等级不高，但套路极其常见，值得写进评审清单：把密钥拼进 URL 是「图省事」的默认做法，而 agent 框架会把 URL 当标识到处传——日志、trace、前端事件各来一遍，最后落到「自家前端的每个登录用户都能看到」。给做 agent 平台的团队三个检查项：密钥只放 header 不放 URL；派生标识（会话/服务器 id）一律不带凭据；升级类修复要连着轮换一起做，否则换了代码没换密钥等于没修。这类「框架层顺手泄漏」也正是甲方做 agent 上线评审时最容易被忽略、又最难在事后追查的一类。",
        "is_analysis": True,
        "source_url": "https://github.com/advisories/GHSA-8828-mmh2-4j45",
        "source_urls": ["https://www.cve.org/CVERecord?id=CVE-2026-142788"],
        "confidence": "verified",
    },
]

new_deals = [
    {
        "id": "d062",
        "date": "2026-12-07",
        "company": "Kora Security",
        "country": "以色列",
        "region": "以色列",
        "round": "种子轮",
        "amount": "US$20M",
        "amount_usd_m": 20,
        "valuation": "未披露",
        "investors": [
            "Team8（共同领投）",
            "Striker Venture Partners（共同领投）",
            "Nikesh Arora（Palo Alto Networks CEO）",
            "Assaf Rappaport（Wiz CEO）",
            "Udi Mokady（CyberArk 创始人）",
            "Yotam Segev（Cyera CEO）",
        ],
        "one_liner": "派自己的工程师驻场，帮安全团队现搭并运营 AI 智能体的公司，成立 4 个月就拿到 2,000 万美元种子轮",
        "description": "Kora 卖的不是软件许可，而是「结果」：它的工程师（forward-deployed engineer）直接进客户的安全团队，找出最费人的流程，然后用平台上的预置集成和安全剧本，把这条流程做成能端到端跑完的 agent，再负责持续调优和换模型；任务级的评测用来发现某个 agent 什么时候开始跑偏，每一步动作都留日志、可审计。客户拥有自己做出来的东西的知识产权，Kora 对运行结果负责，而且只在生产里看到效果之后才要求客户付费。它对外给的两个数字都是公司自报、没有第三方基准：一个已部署的钓鱼告警分诊 agent 无需人工升级就处理掉 74% 的告警、每周省下 300 多小时分析工作；另一个客户在几周内修掉 300 多个漏洞。除企业客户外，Kora 还帮前沿 AI 实验室在真实安全任务上训练和评测模型。它把自己定位成「安全行业的 Wonderful」——驻场工程师 + 平台，而不是又一个卖 license 的安全产品。",
        "team": "2026 年 7 月成立，创始人为 Gal Sela（CEO）、Omer Efroni（CPO）、Dor Attias（CTO），三人三十岁出头、在服役期间相识，Sela 与 Efroni 是 Talpiot 项目毕业、在军情部队约十年；Sela 后来主管 Cyera 的解决方案部门，Efroni 主管 Linx 产品部门；Attias 从 8200 部队的漏洞研究员做起，后在 Cyera 带 AI 研究。Sela 与 Attias 今年 5 月离开 Cyera 创业，四个月招到 25 人，以 AI 工程师和安全专家为主。",
        "source_url": "https://www.calcalistech.com/ctechnews/article/rj2ejmng7l",
        "source_urls": ["https://siliconangle.com/2026/12/07/kora-security-launches-with-20m-to-build-and-run-ai-agents-for-security-teams/"],
        "confidence": "verified",
    },
    {
        "id": "d063",
        "date": "2026-12-07",
        "company": "QIZ Security",
        "country": "以色列",
        "region": "以色列",
        "round": "A轮",
        "amount": "US$19M（累计融资 US$36M，7 月曾获 US$17M 种子轮）",
        "amount_usd_m": 19,
        "valuation": "未披露",
        "investors": [
            "Team8（领投）",
            "Bessemer Venture Partners（现有投资方）",
            "Merlin Ventures（现有投资方）",
            "Evolution Equity Partners",
            "Qbeat Ventures",
            "Singtel Innov8",
            "Qino Cyber Capital（新投资方）",
        ],
        "one_liner": "给企业做「加密态势管理」：先盘清用了哪些加密、哪儿弱，再按 NIST、CNSA 2.0、PCI DSS、DORA 的要求换掉——包括为后量子迁移做准备",
        "description": "QIZ 的产品叫 Cryptographic Posture Management（加密态势管理）：持续从网络流量、运行中的系统、编译后的二进制和源码里发现密钥、证书、算法和密码库，把它们连到具体的应用、业务流程和负责人，给企业一张「密码物料清单（CBOM）」，再追溯根因帮责任团队修——一个证书颁发模板或负载均衡配置的改动就能一次解决成千上万条发现，而不是逐条打补丁。它把加密配置对照 NIST、CNSA 2.0、PCI DSS 4.0、DORA 等标准做检查，客户覆盖金融、电信、工业、政府，目前与 25 家以上企业合作，已拿到 FedRAMP Moderate 授权（美国联邦机构可直接采购）。创始人给的核心问题很直白：如果明天要把一个广泛使用的加密算法换掉，你能多快找到受影响的系统、找到它的负责人？他说实际看到的多数是「已经坏了 20 年的东西」。",
        "team": "2025 年夏在以色列成立，联合创始人兼 CEO 为 Ben Volkow，联合创始人 Itan Barmes 此前领导德勤（Deloitte）的全球量子网络就绪业务；当前约 30 人。领投方 Team8 是规模 20 亿美元的网络安全专项基金，旗下 CISO Village 聚集 1,100 多位安全负责人。",
        "source_url": "https://www.calcalistech.com/ctechnews/article/s10jyvelmg",
        "source_urls": ["https://qizsecurity.com/blog/qiz-series-a-team8/"],
        "confidence": "verified",
    },
    {
        "id": "d064",
        "date": "2026-12-07",
        "company": "Kritt（被 A Security 收购）",
        "country": "以色列",
        "region": "以色列",
        "round": "并购",
        "amount": "未披露（Calcalist 估低个位数百万美元，现金 + 股票）",
        "amount_usd_m": None,
        "valuation": "",
        "investors": ["A Security（收购方）"],
        "one_liner": "用多个 AI agent 并行做漏洞研究、每条发现都带可用 PoC 的平台，被 A Security 收进自家研究团队",
        "description": "Kritt 做的是 AI 辅助的漏洞研究平台：不把一个大模型对着目标硬轰，而是把研究拆成很多小的、聚焦的任务，多个 AI agent 并行解，再把结果合并成可行动的报告——每一条都带能被复现的 PoC 和细节，覆盖源码和二进制。A Security 是「自主进攻性安全」平台，做自动化渗透与修复，2026 年从隐身模式出来时拿了 3,700 万美元；它买 Kritt 是为了补前端的研究深度：客户要的不是又一批告警，而是确证可利用、能排优先级的洞。成交条款没有披露，Calcalist 估现金加股票在低个位数百万美元区间；Kritt 两位创始人 2025 年 10 月自筹资金起家，没有拿过外部投资，自称累计为客户避免了超过 5 亿美元潜在损失。交易后 CTO Gabriel Balko 加入 A Security 的研究团队。",
        "team": "2025 年 10 月由 Harel Rom（CEO）与 Gabriel Balko（CTO）创立，完全自筹、无外部融资。收购方 A Security 2026 年出隐身模式，估值为「自主进攻性安全」赛道头部之一。",
        "source_url": "https://www.globenewswire.com/news-release/2026/12/07/3416374/0/en/a-security-acquires-kritt-to-bolster-security-research-protecting-enterprises-from-weaponized-ai.html",
        "source_urls": ["https://www.calcalistech.com/ctechnews/article/1o6wkpyxz"],
        "confidence": "verified",
    },
]

new_terms = [
    {
        "id": "cbom",
        "term": "CBOM（密码物料清单）",
        "en": "Cryptographic Bill of Materials",
        "cat": "gov",
        "hot": True,
        "plain": "给企业里所有用到加密的地方列一张清单：哪些系统在用、用的什么算法和密钥长度、密钥和证书存在哪、谁负责换。",
        "use": "AI 一旦能找出算法和实现的弱点，客户第一个问题就是「我们哪些地方受影响、多久能换完」，靠的就是这张清单。它也是 PQC 迁移、密评和等保检查的第一手底稿，没有它，所有「加密要升级」的话都落不了地。",
        "src": "https://www.enisa.europa.eu/news/impact-of-ai-on-post-quantum-cryptography",
    },
    {
        "id": "spel-injection",
        "term": "SpEL 注入（Spring 表达式注入）",
        "en": "Spring Expression Language Injection",
        "cat": "offense",
        "hot": True,
        "plain": "Java 的 Spring 框架会把一段字符串当表达式算出来；这段字符串如果来自用户输入，攻击者就能让服务器按他的意思跑代码——不用账号、不用登录。",
        "use": "政企的单点登录（CAS、OAuth）、后台管理系统大量是 Java + Spring 写的，这类洞经常没有 CVE 编号，漏扫也不报，只能靠人工看入口和定期实打。做甲方安全评审、上线前渗透测试时，它是必查项。",
        "src": "https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/",
    },
    {
        "id": "totp-seed",
        "term": "TOTP 种子（MFA 令牌种子）",
        "en": "TOTP Seed / Shared Secret",
        "cat": "identity",
        "hot": True,
        "plain": "双因素认证里，服务器和你手机令牌共享的那串密钥；每 30 秒用它算出一个 6 位验证码，两边算出来一样就算你通过了。",
        "use": "种子被拿走，攻击者能自己算出验证码，MFA 等于完全失效——所以存种子的那个库（MFA 服务、认证服务器）是高价值目标，要单独加密、单独审计、能批量换发；出了事第一件事就是全员重绑。",
        "src": "https://datatracker.ietf.org/doc/html/rfc6238",
    },
]

added_sig = [s for s in new_signals if s["id"] not in have_sig]
signals.extend(added_sig)
added_deal = [d for d in new_deals if d["id"] not in have_deal]
deals.extend(added_deal)
deals.sort(key=lambda x: x["date"], reverse=True)

have_term = {t["id"] for t in gloss["terms"]}
added_terms = [t for t in new_terms if t["id"] not in have_term]
gloss["terms"].extend(added_terms)
gloss["meta"]["updated"] = "2026-12-08"
gloss["meta"]["count"] = len(gloss["terms"])

save(SIG, signals)
save(DEALS, deals)
save(GLOSS, gloss)

print("signals +%d -> %d" % (len(added_sig), len(signals)))
print("deals   +%d -> %d" % (len(added_deal), len(deals)))
print("terms   +%d -> %d" % (len(added_terms), len(gloss["terms"])))
