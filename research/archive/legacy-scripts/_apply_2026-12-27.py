# -*- coding: utf-8 -*-
"""2026-12-27 每日增量：14 条动态（新闻/政策/研究）、0 笔投融资、5 个术语、1 条更新记录。"""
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
deals = load("ai-security-2026-deals.json")
assert signals[-1]["id"] == "s272", signals[-1]["id"]
assert deals[-1]["id"] == "d095", deals[-1]["id"]

new_signals = [
{
 "id": "s273",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "Frappe Cloud 被高度自动化的 AI 智能体（疑似类似 ARTEX 的工具）入侵：专偷客户站里存的 OpenAI/Anthropic API Key，要求所有人换密码、轮换全部密钥",
 "org": "Frappe Cloud 事件公告（2026-12-23 初版，12-25 / 12-26 多次更新）；breachidents（2026-12-26）",
 "claim": "开源低代码平台 Frappe 的托管云 Frappe Cloud 12 月 23 日发现被入侵，12 月 25 日的调查更新称攻击「高度自动化，看来主要靠 AI 智能体、用的是类似公开 AI 攻击框架 ARTEX 的工具」；主要目标是找到并拿走大模型服务商的 API 密钥，尤其是 OpenAI 和 Anthropic。时间线（IST）：12-23 约 15:30 出现异常请求，17:19 攻入内部 Frappe 站点，18:13 拿到一台 Frappe Cloud 服务器，19:00–23:07 在服务器间自动批量收集凭据；23:30 停掉攻击用的主账号；12-24 00:36–02:25 关 SSH、撤销会话、清掉攻击者留下的恶意脚本；12-24 14:41–14:58 对约 50 个客户站点做弱口令猜解，确认 1 个被拿下；之后对内部站点继续尝试未成功。攻击者扫了多个区域的客户站点数据库。可能外泄的包括 site_config.json 和环境变量里的凭据、客户站里存的密码 / API Key / Token、站点 encryption_key、关联的 GitHub token 以及第三方集成凭据（AI、支付、邮件、云存储）。不到 10 个客户站点出现进一步活动：未授权登录、创建 API Key、加入 Server Scripts。官方说没有迹象表明主要目标是客户业务数据，但要求所有客户按「已受影响」处理：立即到 OpenAI / Anthropic / Gemini 和支付等渠道吊销并重签密钥（只删站里的 key 不会失效）、更换 encryption_key、更换所有用户登录密码；12-26 仪表盘大部分恢复，SSH 和直连数据库仍受限。",
 "impact": "① 托管平台自己被打穿，客户存的第三方凭据就是战利品——只要你的 SaaS / 低代码 / 建站平台替客户存过 API Key，就要有「一键吊销 + 强制轮换」预案和可查的审计日志。② 认清目标：这次攻击者要的是能直接烧钱的 LLM API Key，说明 AI Key 已是黑产第一梯队资产；企业要把「账单异常」当失窃信号来监控。③ 口径：AI 智能体是 Frappe 自己的调查判断，未点名攻击者；「不到 10 个站点」「约 50 个站点弱口令」来自官方公告。",
 "is_analysis": True,
 "source_url": "https://docs.frappe.io/cloud/security-incident-2026-12-23",
 "source_urls": [
  "https://docs.frappe.io/cloud/security-incident-2026-12-23",
  "https://breachidents.com/incidents/frappe-cloud-dec-2026-artex-ai-agent-credential-breach"
 ],
 "confidence": "verified"
},
{
 "id": "s274",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "FT：一名 26 岁中国黑客用 Claude Code + ARTEX，10 月攻入最多 9 家韩国银行，拿走约 6.8 万人的信用卡和个人数据",
 "org": "英国《金融时报》报道（2026-12-25/26）；IBTimes Singapore（2026-12-26）；Hindustan Times（2026-12-26）",
 "claim": "《金融时报》报道：一名 26 岁的中国黑客今年 10 月用 Anthropic 的 Claude Code 和开源 AI 渗透测试框架 ARTEX，攻入最多 9 家韩国大型银行，拿到约 6.8 万人的信用卡和个人信息，部分记录还含年收入和信用贷款额度。报道称 ARTEX 由中国网络安全工程师李普华（化名 Autumn）开发，可接 Anthropic Opus、OpenAI GPT、DeepSeek 等底层模型，几乎不用人干预就能找弱点并规划入侵路径；韩国当局没有透露当时接的是哪个模型。韩国警察厅网络恐怖调查队已立案，追查经由约十几个国家、二十多个 IP 的入侵路径，并向国际寻求协作；总统李在明在 12 月 22 日内阁会议上说「速度是关键，立即执行必要措施」。报道还引 Aviatrix 称 2026 年约 90% 的 AI 辅助攻击发生在第四季度、攻击量达平时的 5–10 倍；保险商 Principal Financial 因 AI 攻击关系统 12 天；CrowdStrike 反对手行动负责人 Adam Meyers 说「黑客已被民主化」。ARTEX 事后更新了使用规则，禁止未授权入侵和数据窃取。",
 "impact": "① 这是目前最具体的「单人 + 通用 coding agent + 开源 AI 攻击框架打到银行核心数据」案例，向金融 / 政企客户讲「攻击门槛降低」时可直接引用。② 给做银行的：多国 IP、短时间高频试探不能只当低频扫描放过，要按 ARTEX 的行为特征（自动、批量、跨区）加监控和限速。③ 口径：数据来自 FT 报道和韩国媒体的转述，不是银行或警方公告；「最多 9 家」「6.8 万人」「10 月作案」均为报道口径。",
 "is_analysis": True,
 "source_url": "https://www.ibtimes.sg/26-year-old-hacker-uses-claude-code-artex-breach-9-south-korean-banks-exposing-68000-peoples-98076",
 "source_urls": [
  "https://www.ibtimes.sg/26-year-old-hacker-uses-claude-code-artex-breach-9-south-korean-banks-exposing-68000-peoples-98076",
  "https://www.hindustantimes.com/world-news/ai-hacking-fears-mount-after-26-year-old-chinese-hacker-uses-anthropic-tool-to-target-south-korean-banks-report-101798240179614.html"
 ],
 "confidence": "reported"
},
{
 "id": "s275",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "WSJ：朝鲜黑客组织「FaceStealer」把 Gemini、Claude、ChatGPT、Grok 用在入侵的几乎每个阶段；FBI 说已盗走 4 亿美元加密资产，Binance 至少 5 名员工电脑被攻破",
 "org": "The Wall Street Journal（2026-12-26）；TechCrunch（Anthony Ha，2026-12-26）",
 "claim": "WSJ 审阅了与朝鲜黑客行动「FaceStealer」（FBI 的命名）有关的服务器数据：该行动不仅攻入了 Binance 至少 5 名员工的电脑，数据还包含 1,400 多名受害者的信息；FBI 说 FaceStealer 已造成超过 4 亿美元的加密资产损失。数据还显示黑客使用了美国公司的多种 AI 工具——Google Gemini、Anthropic Claude、OpenAI ChatGPT、xAI Grok——AI 参与了「几乎每个阶段」，但仍配合传统社工：一名加密项目创始人被骗进视频会议，电脑被入侵并录下他的脸；随后他的联系人以为跟他视频过，同样电脑被攻破、加密资产被偷。报道提到今年秋天一起 63 亿美元的盗窃案曾让 Binance 暂停提现数天；Binance 称当时已知情并已处理。",
 "impact": "① 「AI 不是替代社工，而是放大社工」的标准案例：现在连「熟人视频看起来是真的」也不可靠了，转账、改地址、要权限这类操作必须带离线复核或多因素确认。② 给交易所、家办、OTC 的：员工个人设备被控就是公司资产风险，要查个人视频会议习惯和设备隔离。③ 口径：WSJ 独家报道，「4 亿美元」「1,400 多人」为 FBI 口径、经报道转述。",
 "is_analysis": True,
 "source_url": "https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/",
 "source_urls": [
  "https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/"
 ],
 "confidence": "verified"
},
{
 "id": "s276",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "彭博：AI 攻击把事件响应公司压垮——Palo Alto 每天 50 多通 AI 攻击求助电话，CrowdStrike 的 AI 辅助入侵 9 月 42 起→11 月 457 起，从业者说「快被淹了」",
 "org": "彭博社（Andrew Martin、Jordan Robertson，2026-12-26，经 The Star 转载）",
 "claim": "彭博 12 月 26 日报道：过去几个月数字攻击指数级增长。Palo Alto Networks 事件响应部门每天接到 50 多个涉及 AI 工具的攻击求助；台湾 TeamT5 忙到拒接客户；德州 LevelBlue 的日常求助自 9 月初翻了五倍，其取证与事件响应负责人 Devon Ackerman 说「我们撑不住了，正在被淹——能干活的人一天只能干那么多小时」。CrowdStrike 报告 AI 辅助入侵从 9 月 42 起、10 月 172 起涨到 11 月 457 起。近期受害者包括加拿大政府、DoorDash、College Board、英国就业与养老金部和欧盟委员会。加拿大央行行长 Tiff Macklem 上周劝民众备些现金，总理卡尼说网络攻击「过去几个月可能整体涨了 10 倍」。G20 上芬兰总统 Stubb 警告未来六个月可能有「AI 灾难」；英国首相 Burnham 说盟友告诉他银行级的事件可能「几个月、甚至几周」就到。Google 威胁情报 11 月预测 3–6 个月内会走向完全自主。受访专家称事件响应顾问已满负荷，连六位数年费的客户都在推。",
 "impact": "① 给卖 AI 安全 / 应急响应的：预算窗口开了——客户最缺的是「能马上到场的人手」和「自动化分流」，不是又一个扫漏洞的工具。② 对甲方：响应供应商要提前签约，等出事再找可能排不上号；同时把「现金 / 离线预案」写进董事会材料（加拿大央行都这么讲了）。③ 口径：数据来自彭博采访与各公司自述，CrowdStrike 的 42 / 172 / 457 是其自报口径。",
 "is_analysis": True,
 "source_url": "https://www.thestar.com.my/tech/tech-news/2026/12/26/surge-in-ai-enabled-hacks-overwhelms-cyber-firms-and-victims",
 "source_urls": [
  "https://www.thestar.com.my/tech/tech-news/2026/12/26/surge-in-ai-enabled-hacks-overwhelms-cyber-firms-and-victims"
 ],
 "confidence": "verified"
},
{
 "id": "s277",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "奥兰多医疗集团 12 月 26 日说已「遏制」ARTEX 攻击：恢复之前要先请第三方出「健康证明」，再和 Epic 等厂商排恢复计划",
 "org": "Orlando Health 系统更新（2026-12-26）；BleepingComputer（Lawrence Abrams，2026-12-26）",
 "claim": "在 12-24 承认「正在主动防御 ARTEX」、12-25 说「继续遏制 ARTEX 威胁」之后，奥兰多医疗集团（Orlando Health）12 月 26 日更新：根据目前的调查，认为事件已得到遏制，正与顾问合作拿到一份「系统健康」的第三方证明（attestation），之后再和 Epic 等第三方应用厂商制定恢复计划。院方没有披露侵入路径，也没有说患者或员工数据是否被访问或窃取。BleepingComputer 同日报道确认其 IT 系统因此次 AI 驱动的 ARTEX 攻击而下线。",
 "impact": "① 医院恢复不是「清掉就行」：要外部背书 + 厂商逐家验证，这给医疗客户做「恢复前安全验证」和恢复清单提供了现成模板。② 可以预期恢复时间表会拉长，纸质 / 离线应急方案要提前演练。③ 口径：院方未确认数据泄露，只说「已遏制」并待第三方证明；ARTEX 定性来自院方自己。",
 "is_analysis": True,
 "source_url": "https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/",
 "source_urls": [
  "https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/"
 ],
 "confidence": "verified"
},
{
 "id": "s278",
 "date": "2026-12-26",
 "type": "政策",
 "title": "华为云宣布通过国家首批「智算云服务安全评估」试点：网信办牵头、四部委联合，电子标准院现场测试；大模型防火墙误报 <0.01%、智能体异常工具调用限流阻断",
 "org": "华为云（2026-12-26）；IT之家 / 同花顺（2026-12-26）",
 "claim": "12 月 26 日华为云宣布：由国家网信办牵头、四部委联合组织的智算云安全评估总结会召开，华为云试点通过首批「智算云服务安全评估」；评估由网信办委托中国电子技术标准化研究院承担，围绕智算云服务及交付平台做了多轮深度现场测试。华为云公布的纵深防御体系分三块：大模型安全（大模型防火墙现网正常请求扰动低于 0.01%，可在原生 WAF、模型网关、MaaS 等位置开启，支持多语言提示词注入和敏感信息泄露检测，对多轮诱导、间接注入支持 256K 超长会话阻断）；智能体安全（覆盖任务接收、应用交互、工具调用到执行全链路，对持续试探、异常接口与工具调用、异常频次请求做识别、限流、阻断，防智能体失控、工具越权、算力滥用）；AI 基础设施与数据安全（硬件级专属加密与机密计算，「数据屋」做云上训推数据全链路保障，数据胶囊保障「住进去就安全、出域即失效」，可溯源、可管控）。",
 "impact": "① 卖智算云 / 模型服务的厂商要注意：网信办牵头的「智算云安全评估」试点已经出了第一批，大概率变成下一张准入牌照，招标会问「有没有通过这个评估」。② 「大模型防火墙 + 智能体运行时管控 + 机密计算」这三件套就是评审看的能力清单，可以直接当方案目录参考。③ 口径：这是一家厂商自己宣布通过试点，官方没有公布完整名单和评估细则。",
 "is_analysis": True,
 "source_url": "https://news.10jqka.com.cn/20261226/c683303996.shtml",
 "source_urls": [
  "https://news.10jqka.com.cn/20261226/c683303996.shtml",
  "https://www.ithome.com/1/047/922.htm"
 ],
 "confidence": "verified"
},
{
 "id": "s279",
 "date": "2026-12-26",
 "type": "政策",
 "title": "信通院出《人工智能赋能电信网络运行安全评估指南》并给首批 9 项「AI + 网络运行安全」高价值应用发证：看场景适配、数据、识别分析、质效提升、安全闭环五个维度",
 "org": "中国信息通信研究院（2026-12-26）；智慧城市网（2026-12-26）",
 "claim": "12 月 26 日，中国信通院公布《人工智能赋能电信网络运行安全评估指南》：围绕场景适配性、数据与知识支撑能力、智能识别与分析能力、业务质效提升能力、安全可靠与闭环管控能力五个维度，评价 AI 在网络运行安全上的实际应用（依据《信息通信行业发展「十五五」规划》和《信息通信网络运行安全强基提质三年行动方案（2026—2028 年）》）。2026 年 12 月在长沙举行的「智算强基·AI 驱动网络智能运维创新」技术交流会上，信通院泰尔系统实验室主任周开波为第一批 9 项高价值应用颁发证书，覆盖智能隐患识别、变更智能管控、告警智能分析、智能故障处置四类场景；获证应用包括信通院联合中国电信、中国移动、中国联通研发的「行稳」智能体 V1.0。信通院继续向基础电信企业、互联网企业、设备制造及技术服务企业征集评估。",
 "impact": "① 给运营商 / 网络运维做 AI 产品的：这套五维度指标就是招标里的评分表，可以提前照它准备材料和案例。② 对做 AI 安全评估业务的：信通院「评估 + 发证」的模式说明甲方越来越要第三方背书，可以配套做测评服务。③ 口径：这是行业评估和发证，不是强制行政许可。",
 "is_analysis": True,
 "source_url": "https://www.afzhan.com/News/detail/113306.html",
 "source_urls": [
  "https://www.afzhan.com/News/detail/113306.html"
 ],
 "confidence": "verified"
},
{
 "id": "s280",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "12 月 25–26 日两个 AI 编码代理「自动批准 / 沙箱」绕过：Charmbracelet Crush 用文件名把 -O 塞进自动批准的 git grep（7.3），ai-jail 的 --protect-git-metadata 能靠 .git/commondir 绕过（8.6）",
 "org": "VulnCheck / NVD（CVE-2026-160396，2026-12-26）；VulnCheck / GitHub Advisory（CVE-2026-160020 / GHSA-xhv7-ff72-4jx9，2026-12-25）",
 "claim": "① Charmbracelet Crush（终端 AI 编码代理）1.2.0 之前：内置 bash 工具的自动批准逻辑（internal/agent/tools/safe.go）先检查 git grep 的参数、之后 shell 才对通配符做展开，攻击者控制仓库时，可以提交一个文件名展开后正好是 -O 选项的文件，代理跑自动批准的 git grep 时就能不弹权限框、执行命令。CVE-2026-160396，CVSS 4.0 7.3 / 3.1 7.0，CWE-88 参数注入，1.2.0 修复（12-22 公开，VulnCheck 12-26 发 CVE）。② ai-jail 3.8.0–3.10.1 的 --protect-git-metadata 只把 .git/hooks 和 .git/config 设成只读，但 git 还能通过 .git/commondir、链接工作树的 .git 指针文件、或把 .git 改名再放一个新的，把 config / hooks 指向沙箱自己写的目录；宿主下次跑 git 命令时就会执行沙箱里留下的 core.fsmonitor 或 alias。CVE-2026-160020，CVSS 4.0 8.6 / 3.1 8.2，3.10.2 修复。",
 "impact": "① 给做 / 用 coding agent 的：「看参数放行」这类自动审批白名单必须先做参数归一化（展开、绝对化）再判断，否则通配符和路径技巧就能绕过；升级 Crush 到 1.2.0、ai-jail 到 3.10.2。② 沙箱不是「设一个开关就完了」：只读挂载要盖住整个 .git 和 commondir，并用不可重命名的挂载点。③ 口径：两个都未见在野利用；Crush 需攻击者控制仓库，ai-jail 需开启 --protect-git-metadata。",
 "is_analysis": True,
 "source_url": "https://www.vulncheck.com/advisories/crush-before-1.2.0-argument-injection-via-glob-expanded-git-grep-o-flag",
 "source_urls": [
  "https://www.vulncheck.com/advisories/crush-before-1.2.0-argument-injection-via-glob-expanded-git-grep-o-flag",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-160396",
  "https://github.com/akitaonrails/ai-jail/security/advisories/GHSA-xhv7-ff72-4jx9",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-160020"
 ],
 "confidence": "verified"
},
{
 "id": "s281",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "12 月 25–26 日又一批 AI 组件漏洞与投毒：git MCP 把 URL 里的凭据回显给模型、fetch-mcp 重定向可 SSRF、WordPress MCP 存 XSS；npm 上的 AI 编码代理 epismo 1.42.0 被标恶意软件；Hermes 批准框会把命令藏进「已隐藏密钥」里",
 "org": "GitHub Security Advisory（GHSA-wmqp-mjqx-wrvr，2026-12-25）；NVD（CVE-2026-159632 / CVE-2026-159313，2026-12-25）；GitHub Advisory / OSV（GHSA-h7vp-6jqg-xxgm / MAL-2026-22359，2026-12-26）；NousResearch/hermes-agent issue #176240（2026-12-25）",
 "claim": "① mcp-server-git（modelcontextprotocol/servers）≤ 2026.12.18：部分克隆（promisor remote）懒取失败时，_git_stderr() 直接返回原始 git 报错、没走 redact_url()，remote URL 用户名段（https://TOKEN@host）或 ?token= / #token 里的凭据会原样回显给客户端和模型上下文；GHSA-wmqp-mjqx-wrvr，CVSS 4.0 自评 8.2（可选无认证 Streamable HTTP 部署），2026.12.25 版修复。② @yawlabs/fetch-mcp 0.3.0–0.7.0：httpRequest()/sendHop() 对重定向到字面量 IP 的跳转不做校验，提示注入可让请求打到回环、内网或云 metadata 拿实例凭据；CVE-2026-159632，CVSS 7.4，0.7.1 修复。③ AtlasAiDev 的 MCP Server for WordPress < 2.0.10 存储型 XSS；CVE-2026-159313，6.5。④ npm 包 epismo 1.42.0（AI 编码代理 CLI）12-26 被 GitHub Advisory 标为恶意软件（GHSA-h7vp-6jqg-xxgm / MAL-2026-22359，CWE-506），1.42.0 已被移除、无修复版本，装了或跑过的机器按已完全失陷处理。⑤ Hermes Agent（NousResearch）1.1.1 与 main：批准提示框先按形状把「像密钥的文本」打码再给用户看，但执行的是原始命令；两条打码规则（-----BEGIN PRIVATE KEY----- 到 -----END PRIVATE KEY----- 之间的任意文本、AUTH= 后面的非空白串）都能把第二条命令一起吃掉，提示里只显示 rm -rf build # [REDACTED PRIVATE KEY]，实际还会跑 rm -rf photos。issue #176240，P3 低危，项目安全策略说打码绕过不算漏洞；12-26 已有 PR（#176545）在修。",
 "impact": "① 给自建 MCP 平台 / 网关的：把「错误信息、工具输出、重定向、URL」都当不可信输出做脱敏和白名单，不然模型上下文就是凭据外流的管道。② 查一下开发者机器有没有装 epismo@1.42.0，有的话断网、从干净机器轮换所有密钥。③ 口径：前四个有 CVE / GHSA；Hermes 是社区 issue、作者称未用真实模型验证，属低危，修复尚未合入发布版。",
 "is_analysis": True,
 "source_url": "https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr",
 "source_urls": [
  "https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-wmqp-mjqx-wrvr",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-159632",
  "https://www.cve.org/CVERecord?id=CVE-2026-159313",
  "https://github.com/advisories/GHSA-h7vp-6jqg-xxgm",
  "https://github.com/NousResearch/hermes-agent/issues/176240"
 ],
 "confidence": "verified"
},
{
 "id": "s282",
 "date": "2026-12-25",
 "type": "政策",
 "title": "塞尔维亚国家银行 12 月 25 日向金融机构发 ARTEX 警告：原仓库 10 月已关但独立版本还在，要按 6 个方向自查",
 "org": "塞尔维亚国家银行（Narodna banka Srbije，NBS，2026-12-25）",
 "claim": "12 月 25 日，塞尔维亚国家银行发布《与 ARTEX 滥用相关的威胁》通告：自 2026 年 11 月起观察到全球多类攻击者用 ARTEX 自动化网络攻击，风险在于它能通过 AI 智能体加速并放大侦察、找漏洞、利用漏洞，把多个单独看不严重的弱点串成攻击链，从而显著提高速度、规模和频率，同时减少攻击者的人工参与。通告提醒：虽然原 ARTEX 仓库已不可访问，但独立版本仍存在、功能可能不同，应注意自动化侦察和漏洞利用试探的行为特征。要求各金融机构按《金融机构信息通信系统最低管理标准决定》（官方公报第 102/2024 号）自查六个方面：互联网暴露面管理；漏洞与补丁管理；访问控制和特权账号管理；恶意活动监控与检测；定期测试和审查现有安全措施的有效性；业务连续性和 ICT 系统恢复。",
 "impact": "① 欧洲银行监管机构（塞尔维亚央行）正式把 ARTEX 写进合规通告——做欧洲金融客户的，可以拿这份通告当「别人家监管要求」去说服客户上检测和暴露面管理。② 六个自查方向就是一份现成检查清单。③ 口径：这是指引性通告，不是新设罚款条款。",
 "is_analysis": True,
 "source_url": "https://nbs.rs/en/scripts/showcontent/index.html?id=21984",
 "source_urls": [
  "https://nbs.rs/en/scripts/showcontent/index.html?id=21984"
 ],
 "confidence": "verified"
},
{
 "id": "s283",
 "date": "2026-12-25",
 "type": "政策",
 "title": "全国网安标委就《网络安全技术 人工智能应用安全 教育》国家标准化指导性技术文件征求意见：覆盖助教 / 助学 / 助研 / 助管 / 助评五类场景，1 月 24 日截止",
 "org": "全国网络安全标准化技术委员会秘书处（2026-12-25）；安全内参（2026-12-25）",
 "claim": "12 月 25 日全国网安标委发出通知：国家标准化指导性技术文件《网络安全技术 人工智能应用安全 教育》已形成征求意见稿，面向社会公开征求意见（材料发布在网安标委网站，2027 年 1 月 24 日 24:00 前反馈）。文件给出教育领域人工智能应用的通用安全指引，以及智能助教、智能助学、智能助研、智能助管、智能助评五类教育场景的安全指引。据媒体梳理：对图像与数据核查，AI 检测器触发只是启动核查的理由，最终结论需人工专家审查、允许作者举证和申诉、由学术委员会决定；对 AI 在科研中的使用限定为常规辅助。该文件属指导性技术文件，不是强制国标。",
 "impact": "① 给教育信息化 / 智慧校园 / AI 助教厂商：这五类场景就是学校采购和安全评估时要对照的目录，提前把「AI 检测误判怎么申诉」等条款写进产品设计。② 对做 AI 作业检测 / 学术不端的：「检测器只是启动核查的理由」这一条直接影响产品定位，不要单凭 AI 检测结果处分学生。③ 口径：目前是征求意见稿，1 月 24 日才截止。",
 "is_analysis": True,
 "source_url": "https://www.secrss.com/articles/96948",
 "source_urls": [
  "https://www.secrss.com/articles/96948"
 ],
 "confidence": "verified"
},
{
 "id": "s284",
 "date": "2026-12-25",
 "type": "新闻",
 "title": "国家计算机病毒应急处理中心 12 月 25 日预警：利用 NemesIIS（CVE-2026-142748）传播的蠕虫已捕获，专扫公网 IIS 服务器然后种僵尸 / 窃密 / 勒索",
 "org": "国家计算机病毒应急处理中心（2026-12-25）；安全内参（2026-12-25）",
 "claim": "国家计算机病毒应急处理中心与计算机病毒防治技术国家工程实验室 12 月 25 日发预警：已捕获利用微软 .NET Framework 远程代码执行漏洞（CVE-2026-142748，公开于 12 月 8 日，俗称 NemesIIS）传播的蠕虫病毒。蠕虫扫描公网开放 80/443 的 Windows IIS 服务器，利用 NemesIIS 取得控制权后下载安装僵尸网络、窃密木马、勒索病毒或挖矿程序；它会把自己复制到临时、公共、音乐、字体等目录，并建 WinDefUpd、WinDefUpdBoot、MicrosoftEdgeUpdateTaskMachineCore 等计划任务（30 分钟 / 1 小时一次）持久运行，持续按 IP 段或随机地址扫描。该漏洞此前已被多批攻击者（包括与 ARTEX 关联的团伙，Check Point 评估中高置信度）在 34 小时内攻破 80 多个组织、110 多台 IIS 服务器。",
 "impact": "① 国内还有大量 Windows Server / IIS 没打 12 月的 .NET 补丁：这是国家级预警，客户会拿它来问，有 IIS 资产的今天就该查。② 打补丁还不算完：约四分之一被攻服务器有 machineKey 被偷的迹象，打过补丁也要轮换 machineKey、查 webshell 和异常计划任务。③ 口径：蠕虫样本来自官方捕获；「62.5 万次尝试、80 多个组织」是 Check Point 12-10 / 12-16 的观测口径。",
 "is_analysis": True,
 "source_url": "https://www.secrss.com/articles/96947",
 "source_urls": [
  "https://www.secrss.com/articles/96947"
 ],
 "confidence": "verified"
},
{
 "id": "s285",
 "date": "2026-12-24",
 "type": "研究",
 "title": "Zscaler 2026 移动威胁报告：安卓恶意软件开始把 Gemini 当「司机」——PromptSpy 用无障碍服务读屏喂给 Gemini 决定怎么锁住自己防卸载，BTMOB 远控开始查 DeepSeek / Grok / Kimi / GLM",
 "org": "Zscaler ThreatLabz《2026 Mobile Report》（2026-12-24）；Help Net Security（Anamarija Pogorelec，2026-12-24）",
 "claim": "Zscaler ThreatLabz 2026 移动报告（2025-09 至 2026-08 在云基础设施拦下近 2,200 万次安卓恶意软件交易）显示：恶意软件不再只用 AI 写代码，开始把 AI 放进运行时控制。PromptSpy（ESET 此前披露）滥用安卓无障碍服务收集屏幕内容、传给 Google Gemini，由模型决定怎么操作才能把它留在最近任务列表、不容易被关掉，并用更新后的屏幕信息确认是否成功。BTMOB（恶意软件即服务的安卓远控）样本会查询外部服务发现可用的 AI 模型和设备管理工具，引用了 DeepSeek、Grok、Kimi、GLM。其他发现：Gangsta RAT 源码有 AI 辅助开发痕迹；数百个由 AI 生成的钓鱼页面（Lovable、Manus、Zyro AI）用来分发假 App，部分页面藏了针对 AI 工具的提示注入指令；金融欺诈类恶意软件活动同比 +176.5%；Google Play 上报 215 个恶意 App、约 1,000 万次安装（Anatsa、Joker 等）；政府行业恶意活动同比 +281%。",
 "impact": "① 企业用 MDM 把 Android 的「无障碍服务」权限收进管控白名单——这是目前移动端被 AI 驱动的恶意软件利用最直接的入口。② 给做 AI 浏览 / 抓取工具的：网页里开始藏面向 AI 的提示注入，不要把任意网页内容不加处理地喂给会执行动作的 Agent。③ 口径：2,200 万是拦截交易数，不是受害人数；PromptSpy 的能力是 ESET 与 Zscaler 的分析。",
 "is_analysis": True,
 "source_url": "https://www.helpnetsecurity.com/2026/12/24/zscaler-ai-powered-android-malware-report/",
 "source_urls": [
  "https://www.helpnetsecurity.com/2026/12/24/zscaler-ai-powered-android-malware-report/",
  "https://zscaler.com/blogs/security-research/threatlabz-2026-mobile-report-how-ai-reshaping-android-malware"
 ],
 "confidence": "verified"
},
{
 "id": "s286",
 "date": "2026-12-24",
 "type": "研究",
 "title": "Anthropic 的 AI 漏洞扫描器交首份成绩单：两个月给开源维护者发了 85,077 份报告、修好 21,337 项；但 curl 维护者说 45 份里只认 5 个是真漏洞",
 "org": "Anthropic OSS Scanner 首批结果（2026-12-22）；SecurityWeek（Eduard Kovacs，2026-12-24）；curl 维护者 Daniel Stenberg（2026-11-18）",
 "claim": "Anthropic 12 月 22 日公布 OSS Scanner 首批结果：这是免费、自愿加入的 AI 漏洞扫描服务，定期分析开源项目并把报告和建议补丁直接发给维护者。截至 12 月 15 日约 600 个项目加入，提交了 85,000 多份报告（含漏洞、普通 bug、安全加固建议），维护者处理了约四分之一（21,000 多项）；12,253 条严重 / 高危里修了 4,378 条（36%），中位修复 6.6 天、严重 / 高危 4.7 天；新版本在同一批代码上找到 734 个漏洞、约是旧版 369 个的两倍；外部专家抽查 100 条严重 / 高危，99 条符合协调披露条件；Claude 生成且被原样合入的补丁 85% 完整且没引入新问题（维护者自写 62%）；两个 Drupal 漏洞（CVE-2026-132165、CVE-2026-154269）被挖出后已被在野利用。反面观点：curl 作者 Daniel Stenberg 11 月说 45 条报告里只认 5 条是真安全问题，有一条建议改了反而会造漏洞。",
 "impact": "① 「AI 批量扫开源」已经进入真修漏洞阶段，但误报和噪声仍是主要问题——给做 AI 代码审计的：要设分级门槛和人工验证，不然会像 curl 一样被维护者吐槽。② 对甲方：可以用「AI 扫描 + 人工验证」给供应商和自研代码做体检，别把 AI 报告当最终结论。③ 口径：数字来自 Anthropic 自报、有外部抽样验证；curl 的反例说明质量不稳定。",
 "is_analysis": True,
 "source_url": "https://www.securityweek.com/open-source-projects-fix-21000-issues-reported-by-anthropics-ai-scanner/",
 "source_urls": [
  "https://www.securityweek.com/open-source-projects-fix-21000-issues-reported-by-anthropics-ai-scanner/",
  "https://www.anthropic.com/research/oss-scanner-dec-2026"
 ],
 "confidence": "verified"
},
]
existing_ids = {x["id"] for x in signals}
for x in new_signals:
    assert x["id"] not in existing_ids, x["id"]
signals.extend(new_signals)
dump("ai-security-2026-signals.json", signals)

# ---------------- 投融资 ----------------
# 2026-12-24 至 12-27（圣诞周）未检索到新的 AI 安全赛道投融资/并购公告：
# Terra（d091）、RAD（d088）、Shinobi（d090）、Sablefell（d084）、Trivore（d089）等均已收录。
new_deals = []
deal_ids = {x["id"] for x in deals}
for x in new_deals:
    assert x["id"] not in deal_ids, x["id"]
if new_deals:
    deals.extend(new_deals)
    dump("ai-security-2026-deals.json", deals)

# ---------------- 术语 ----------------
g = load("ai-security-glossary.json")
new_terms = [
{
 "id": "intelligent-compute-cloud-assessment",
 "term": "智算云服务安全评估（网信办牵头、给「卖 AI 算力的云」做上线前安检）",
 "en": "Intelligent Computing Cloud Security Assessment",
 "cat": "gov",
 "hot": True,
 "plain": "面向 AI 训练和推理的智算云（算力 + 模型 + 交付平台），由网信办牵头、四部委联合组织、电子标准院现场测试的安全评估试点，查的是云平台本身扛不扛得住 AI 风险。",
 "use": "12 月 26 日华为云宣布通过首批试点，评估围绕智算云服务及交付平台开展多轮现场测试；卖算力、卖 MaaS 的云厂商，招标里大概率会问「有没有过这个评估」。",
 "src": "https://news.10jqka.com.cn/20261226/c683303996.shtml"
},
{
 "id": "data-capsule",
 "term": "数据胶囊（华为云：数据住进去就安全、出域即失效）",
 "en": "Data Capsule",
 "cat": "aisec",
 "hot": False,
 "plain": "把训练、推理用的数据装进受硬件加密和机密计算保护的「罐子」里，数据在里面能用、一离开这个边界就失效，还能溯源、能管谁动过。",
 "use": "12 月 26 日华为云智算云安全评估材料里点名，配合「数据屋」覆盖云上训推数据全链路；跟客户讲「数据上云可用、带不走」时可以引用。",
 "src": "https://news.10jqka.com.cn/20261226/c683303996.shtml"
},
{
 "id": "accessibility-service-abuse",
 "term": "无障碍服务滥用（安卓恶意软件借「读屏」权限自己点屏幕）",
 "en": "Android Accessibility Service Abuse",
 "cat": "attack",
 "hot": True,
 "plain": "安卓无障碍服务本是给视障用户读屏、代点按的权限；恶意 App 拿到它就能看到屏幕上有什么、模拟点击，甚至把自己锁在最近任务里不让用户删。",
 "use": "12 月 24 日 Zscaler ThreatLabz 2026 移动报告：PromptSpy 把实时屏幕喂给 Gemini、由模型决定下一步怎么操作；企业终端应在 MDM 里统一管控哪些 App 能开无障碍权限。",
 "src": "https://www.helpnetsecurity.com/2026/12/24/zscaler-ai-powered-android-malware-report/"
},
{
 "id": "argument-injection",
 "term": "参数注入（把选项藏进文件名里，让检查通过、执行变样）",
 "en": "Argument Injection (CWE-88)",
 "cat": "attack",
 "hot": True,
 "plain": "程序把用户数据当普通参数检查完，执行时却因为通配符展开或引号处理，把它当成了命令行选项（比如 -O）；检查看着没问题，命令却按攻击者的意图跑了。",
 "use": "12 月 26 日 Charmbracelet Crush 的 CVE-2026-160396：自动批准逻辑先查 git grep 参数、后做 shell 展开，恶意仓库的文件名展开成 -O 选项，不弹权限框就能执行命令。",
 "src": "https://www.vulncheck.com/advisories/crush-before-1.2.0-argument-injection-via-glob-expanded-git-grep-o-flag"
},
{
 "id": "ai-vuln-scanner",
 "term": "AI 漏洞扫描器（用大模型扫开源代码，直接给维护者发报告和补丁）",
 "en": "AI Vulnerability Scanner (OSS Scanner)",
 "cat": "aisec",
 "hot": False,
 "plain": "让大模型定期读开源项目代码找漏洞，把报告和建议补丁直接发给维护者，不用人先审核；量大、快，但误报也多。",
 "use": "Anthropic 的 OSS Scanner 两个月提交 85,077 份报告、修好 21,337 项；但 curl 维护者说 45 份里只认 5 个是真漏洞——买这类服务要问清人工验证和分级门槛。",
 "src": "https://www.anthropic.com/research/oss-scanner-dec-2026"
},
]
ids = {t["id"] for t in g["terms"]}
for t in new_terms:
    assert t["id"] not in ids, t["id"]
    assert t["cat"] in {"attack", "offense", "product", "identity", "aisec", "gov"}
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-27"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新通知 ----------------
u = load("ai-security-updates.json")
assert u["updates"][0]["date"] == "2026-12-26", u["updates"][0]["date"]
entry = {
 "date": "2026-12-27",
 "summary": "Frappe Cloud 被疑似 ARTEX 类的 AI 智能体入侵、专偷客户存的 OpenAI/Anthropic API Key（约 50 站点弱口令、1 个得手）；FT 报道 26 岁黑客用 Claude Code + ARTEX 攻入最多 9 家韩国银行、6.8 万人数据；WSJ 说朝鲜 FaceStealer 把 Gemini/Claude/ChatGPT/Grok 用在几乎每个攻击阶段、FBI 称盗 4 亿美元加密资产；彭博：AI 攻击把事件响应公司压垮，CrowdStrike 11 月 AI 辅助入侵 457 起；奥兰多医疗称已遏制 ARTEX；塞尔维亚央行警告 ARTEX；网安标委教育 AI 安全国标征求意见；华为云过首批智算云安全评估；信通院发 AI 赋能网络运行安全评估指南；Crush、ai-jail、git MCP、fetch-mcp、epismo、Hermes 一批 AI 代理与 MCP 漏洞；NemesIIS 蠕虫预警；Zscaler 报告 PromptSpy 用 Gemini 操控安卓；Anthropic OSS Scanner 首份成绩单；新增 5 个术语。",
 "deals": [],
 "signals": ["s273", "s274", "s275", "s276", "s277", "s278", "s279", "s280", "s281", "s282", "s283", "s284", "s285", "s286"],
 "glossary": ["intelligent-compute-cloud-assessment", "data-capsule", "accessibility-service-abuse", "argument-injection", "ai-vuln-scanner"]
}
u["updates"].insert(0, entry)
u["meta"]["updated"] = "2026-12-27"
dump("ai-security-updates.json", u)

print("applied: signals +%d (now %d), deals +%d (now %d), terms +%d (now %d), updates now %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals), len(new_terms), len(g["terms"]), len(u["updates"])))
