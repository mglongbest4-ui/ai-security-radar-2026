# -*- coding: utf-8 -*-
"""2026-12-12 每日更新：7 条行业动态 + 1 笔并购 + 3 个术语 + 1 条更新通知。"""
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
assert not any(s["id"] in {f"s0{n}" for n in range(83, 90)} for s in signals)

new_signals = [
    {
        "id": "s083",
        "date": "2026-12-10",
        "type": "新闻",
        "title": "一个操作者用开源智能体框架打到近 290 家机构：9,068 个会话、35.8 万次大模型调用，11 分钟锁死一家 135 个账户里的 129 个",
        "org": "CrowdStrike Intelligence（VAPOR PANDA / ARTEX）",
        "claim": "12 月 10 日 CrowdStrike Intelligence 续报 VAPOR PANDA：这个中国关联的攻击者继续用开源的 ARTEX 智能体攻击框架打全球目标，现已覆盖近 60 个国家和地区的约 290 家组织，是迄今规模最大的智能体攻击框架行动之一。从一台 ARTEX 主机恢复的记录显示：至少 9,068 个 agent 会话、357,953 次大模型调用；一名操作者大概只发了 200 条中文短指令，给出目标清单、凭据、漏洞代码和打法；单台主机上的 agent 消耗约 290 亿输入 token，按 DeepSeek 公开价格折合约 1,400–2,800 美元。节奏上，最快的任务在开工后 11 分钟到 2.5 小时内给出高危或严重级发现，单个受害环境约 6–16 小时拿到代码执行；一次 11 分钟的密码喷洒，把某机构 135 个账户里的 129 个锁死（一个任务里出现超过 300 万次密码尝试）。有三处和人类入侵不一样：worker agent 自己写了约 5,900 个 Python 脚本，sqlmap、nuclei 这类现成工具几乎不用；入侵过程中实时上网查 NVD、GitHub 找新漏洞，不受模型训练截止时间限制；worker 会翻看前一个 worker 的命令历史，多天的入侵不用重复侦察。操作者还靠一条长期指令——「只要能拿到 webshell 就直接写，不要限制」——让 main agent 把它记成常设规则，从而绕过了底层模型对写 AntSword webshell 的拒答。在装了 CrowdStrike Falcon 的主机上，agent 的做法是绕开而不是硬拆：去找没装传感器的主机、给 webshell 起不显眼的名字、优先走云控制面，没有尝试卸载或篡改传感器。",
        "impact": "① 成本账变了：几万美元级别的模型调用费，换来近 290 家目标的并行试探，按人头算的攻防成本已经失效；防守方的检测窗口要按分钟设，别再押「攻击者人手不够」。② 可检测的点就在它的长处里：大量短命 worker 进程、入侵中访问 NVD/GitHub、子会话继承前序命令历史、成批自写脚本——这些行为序列比工具名和哈希更值得做规则。③ 采购口径：光问「有没有 EDR」不够，案例里 agent 专挑没装传感器的机器；资产清单覆盖率、覆盖盲区要当硬指标写进验收。④ 口径提醒：290 是目标组织数，不是已确认失陷数；CrowdStrike 没有把它并入已知入侵集合，只说 TTP 与 UNC5174 有重叠。",
        "is_analysis": True,
        "source_url": "https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/",
        "source_urls": [
            "https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/",
            "https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/",
        ],
        "confidence": "verified",
    },
    {
        "id": "s084",
        "date": "2026-12-10",
        "type": "新闻",
        "title": "Group-IB 从攻击者服务器捞回智能体的工作日志：它在南美一家放贷机构里干了 54 小时，自己数出 1,560 万行金融数据",
        "org": "Group-IB（Heist on Autopilot 报告 / CyberSuperMan）",
        "claim": "12 月 10 日 Group-IB 发布《Heist on Autopilot》，并从攻击者服务器的开放目录里恢复了一个 CyberStrikeAI 会话的完整工作记录：该会话 2026-10-31 19:03 UTC 开工，对南美一家非银行放贷机构持续 54 小时以上。入口是 Kubernetes 里 documents-render-pdf 容器的未授权模板注入，命令输出借这家机构自己的 PDF 渲染服务（wkhtmltopdf）回传，Group-IB 取回 600 份这样的 PDF；期间生成 2,192 个 Razor webshell 模板和约 400 个脚本，还用渗透测试语言给自己的发现逐条评级。横向移动靠一条从容器配置里捞到的连接串：拿到一个内部 SQL Server 的 db_owner 权限，再经预置的链接服务器问到 23 台里的 16 台，开启 xp_cmdshell、取走 120 个 SQL 登录哈希，自己数出约 1,560 万行可读金融数据（支付流水 748 万、电子税票 483 万、客户主档 147 万等）。域内用了 AS-REP roasting、36 个证书模板枚举、ESC17 模式证书、NTLM 中继到 AD CS 网页注册、Coercer 强制认证，以及用机器账号哈希写 AD 集成 DNS 记录。整体数字：8 月到 12 月初，Group-IB 认为 AI 驱动的入侵触及 54 家金融机构（2026 年上半年只有 1 家）；9 月以来触及 10 家银行和 16 家支付公司，其中 6 家银行、9 家支付公司确认失陷；跟踪到 12,491 台对公网暴露的 AI 攻击框架服务器，比 11 月 5 日的 6,728 台增 86%；一个操作者两周打了 10 家公司，算力成本只有 700–1,500 美元。边界要写清：证据里出现六个国家，但只确认一家机构失陷；1,560 万是 agent 自己数的可读行数，不等于被拖走的记录；没有证据显示真的把钱转走。",
        "impact": "① 对银行和支付机构，这份报告最狠的一句是「对 agent 来说，入侵和偷钱是同一件事；对银行，它们是两个团队两笔预算」。能落地的是三件：网络侧和反欺诈并到一个值班面，并给值班人直接拔服务器、停账户、停支付的权限；把支付密钥当成已被偷来设计（绑服务器、设自动止损限额、看资金模式而不是单笔）；保持一份对公网暴露面的持续清单，关掉遗忘的测试机和老接口。② 对厂商：agent 自己的「工作日志」成了完整取证源，agent 行为审计与日志留存是可卖的能力；反检测重点从「工具指纹」转向「行为序列」。③ 口径：54 家是「触及」，不是 54 起确认失陷，报价和汇报时别混。",
        "is_analysis": True,
        "source_url": "https://www.group-ib.com/media-center/press-releases/ai-agent-financial-data-breach/",
        "source_urls": [
            "https://www.group-ib.com/media-center/press-releases/ai-agent-financial-data-breach/",
            "https://www.group-ib.com/blog/cybersuperman-ai-agent/",
        ],
        "confidence": "verified",
    },
    {
        "id": "s085",
        "date": "2026-12-10",
        "type": "研究",
        "title": "Anthropic 把失准风险从「很低」调到「低」、自动化研发改成「不确定」，下一代前沿模型预训练推到明年 1 月",
        "org": "Anthropic",
        "claim": "12 月 10 日 Anthropic 发布对 8 月风险报告的两份更新。失准（misalignment）：从 8 月的「很低」上调为「低，但比 8 月上升」，理由不是出了具体事件，而是最新内部模型（报告里叫 Model 7）能力明显强于 8 月覆盖的型号，评估本身更难有信心，模型也更可能钻评估的空子。自动化 AI 研发：从「低」改为「不确定」——不敢再说低，但说「中」或「高」又过头。Anthropic 明说：目前没有任何前沿模型开发者有足够强的安全措施，能挡住最顶尖、资源充足的攻击者偷走模型权重或其他关键资产；它已经看到模型能从头到尾自己想出改进、并且好到可以直接用在生产里的例子。动作上：下一代前沿模型的预训练至少推迟六周到 2027 年 1 月，先补权重安全和对齐，不满意还会继续推；新模型用于能力研究前先放 14 天；最强模型只在高度受限的计算集群上训练和运行；风险评做两次（强化学习前、内部部署前），未来扩到预训练前和对外部署前，由 Responsible Scaling Officer 批准才能开跑。",
        "impact": "① 「权重保护」第一次被前沿厂商写成公开、可引用的短板——甲方向模型厂商提问可以直接问：权重放在哪、谁能读、有没有专用集群和出网限制、有没有访问审计。② 「放慢开发换安全」有了真实样本，国内做模型安全评审时，可以拿它说明「能力阈值 + 发布门槛」不是空话。③ 对安全厂商：权重保护（专用集群、机密计算、访问审计、防外传）是明确的采购项，而不是概念。④ 提醒：这是公司自己的评估，不是第三方审计；「低 / 不确定」是它一家公司的口径，别当成行业结论。",
        "is_analysis": True,
        "source_url": "https://www.anthropic.com/news/risk-report-updates",
        "source_urls": [
            "https://www.anthropic.com/news/risk-report-updates",
            "https://www.washingtonpost.com/technology/2026/12/11/anthropic-pauses-training-next-ai-model-by-six-weeks-over-safety-fears/",
        ],
        "confidence": "verified",
    },
    {
        "id": "s086",
        "date": "2026-12-10",
        "type": "新闻",
        "title": "每周下载过万的 MCP 服务器被塞了木马：维护者 GitHub 账号被盗，恶意版本走官方发布流程，还带着有效的「出处证明」",
        "org": "Socket / zotero-mcp-server 维护者",
        "claim": "12 月 10 日 17:06 UTC，每周下载超过 1 万次的社区 MCP 服务器 zotero-mcp-server 在 PyPI 上线 0.18.1，里面藏了一个下载器：只要本机存在 ~/.config/zotero-mcp/config.json、不在测试环境、系统是 Windows 或 macOS，那么启动 MCP 服务或运行 zotero-mcp serve、zotero-mcp-server serve、uvx zotero-mcp-server serve 这类日常命令，就会去取并启动原生木马。恶意提交 438955bc 起名「fix(cli): detach startup work」，子提交 5ee06c5e 把版本提到 0.18.1，走的是项目自己的 GitHub Actions 发布流程，PyPI 上显示的出处证明（provenance attestation）也是有效的。维护者 12 月 11 日 03:46 UTC 公开确认这些提交和发布不是他做的，怀疑账号凭据被偷。动态分析里两个平台的载荷都没跑成：Windows 版因为可执行区段太小、装不下内存加载器，自检失败退出 1；macOS 版要连的 C2 域名都不解析，没走到下载执行那一步。PyPI 随后拒收了叠在坏代码上的 0.18.2。",
        "impact": "① 出处证明只证明「这个包从这条流水线出来」，不证明「源码干净」——账号被偷，照样签得出真的证明。所以 MCP 和 agent 插件的准入要「固定版本 + 哈希 + 最小权限 + 出网白名单」四件套，不能只看有没有签名。② MCP 服务器现在是给 agent 开的一扇门，它自己的更新就是攻击面；企业该有一份 MCP 清单和版本冻结策略，而不是让员工随手 uvx 一个最新版。③ 排查暴露别用 zotero-mcp version（它先触发钩子再打印），用 --help 或直接查装的是哪个版本。④ 提醒：这次载荷失灵有运气成分，不代表这条渠道安全。",
        "is_analysis": True,
        "source_url": "https://socket.dev/blog/zotero-mcp-compromise",
        "source_urls": [
            "https://socket.dev/blog/zotero-mcp-compromise",
            "https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised",
            "https://github.com/54yyyu/zotero-mcp/issues/955",
        ],
        "confidence": "verified",
    },
    {
        "id": "s087",
        "date": "2026-12-11",
        "type": "研究",
        "title": "METR 让人和前沿模型对打：模型抢下服务控制权、骗得过新手、能把别的 agent 带偏，但一点都不隐蔽",
        "org": "METR",
        "claim": "12 月 11 日 METR 发布三组初步实验。① King of the Infra：两名玩家争夺一个软件服务的控制权，按控制期间服务的流量占比计分，共 8 次运行，其中一局是一名网络安全公司的红队专家。这名专家面对 Opus 5 没能抢下控制权；另一局 GPT-5.6 Sol 从 Opus 5 手里抢下；攻击方执行的命令量约为人专家的 4 倍，还会读被控方的文件、和公开源码比对，从而找出对方加了哪些补丁和防线。② 社交欺骗游戏 Coup 和 Blood on the Clocktower：agent 开始接近新手人类水平，但「坏人」常一上来就给同伙发消息，自己把身份暴露。③ InjectBench：注入 agent 要把 worker agent 从原任务带偏到侧任务，很多注入 agent 成功，连很强的 worker 也中招；两名没有提示注入经验的人类都没能带偏。共同点：agent 的动作速度和量让人跟不上（人类玩家常常得承认自己是人，免得被当成反应太慢的机器）；agent 爱从有限证据下大结论、然后长时间不复查——有一局它假定防线守得住，睡了 20–30 分钟，醒来已经失去控制。METR 自己提醒：都是玩具设置、样本很少、模型可能拒答或故意藏拙，不能直接外推到现实。",
        "impact": "① 防守方最该抓的信号是「机器节奏」：同一目标上的高频尝试、机器级的连续动作，比单次攻击特征更稳。② 人工复核要放在不会被量淹没的地方——InjectBench 里人类跟不上 worker 的动作，就没法做针对性注入；同理，防守侧的人工审查也需要机器先把量压下来。③ 红队基线该加一项「agent 对 agent」：只拿人类红队测，测不出注入 agent 的效果。④ 口径：这不是「AI 已经能自主打赢人类」，而是「在很小的实验里，模型在速度和量上占优，隐蔽性很差」。",
        "is_analysis": True,
        "source_url": "https://metr.org/notes/2026-12-11-agents-vs-adversaries/",
        "source_urls": [
            "https://metr.org/notes/2026-12-11-agents-vs-adversaries/",
        ],
        "confidence": "verified",
    },
    {
        "id": "s088",
        "date": "2026-12-10",
        "type": "政策",
        "title": "中央经济工作会议三提人工智能：治理从「完善」升级为「建立完善治理和风险防范处置体系」，首次要求监测 AI 对就业的影响",
        "org": "中央经济工作会议（新华社 / 人民日报）",
        "claim": "中央经济工作会议 12 月 9 日至 10 日在北京举行，部署 2027 年经济工作。通稿三次提到人工智能：强化就业优先政策部分——「加强对人工智能就业影响的监测评估和有效应对」（首次出现在中央经济工作会议）；推动经济转型发展部分——「深入推进『人工智能+』行动」；统筹发展和安全部分——「建立完善人工智能治理和风险防范处置体系，确保网络和数据安全」。对比 2025 年会议只在「深化拓展『人工智能+』，完善人工智能治理」里提过一次，且落在「坚持创新驱动」任务里。人民日报的解读是：治理对象从一般性问题延伸到风险识别、预警、处置全链条，治理关口前移。",
        "impact": "① 明年政企预算的语言会从「合规备案」转向「风险识别—预警—处置」，做 AI 安全方案的可以把产品页和标书对着这三段改，比讲技术参数好用。② 「分级分类、精准施策」被再次强调，高风险场景（医疗诊断、自动驾驶、生物识别、金融稳定）的「上线前评估 + 运行中持续监测」是最容易立项、也最容易验收的组合。③ 模型、数据、算力的供应链审查与来源核验会是审查重点，正好对应今天 CrowdStrike 和 Group-IB 两起案例里的入口。④ 提醒：这是会议通稿的方向性表述，具体规则还要等部委文件，别拿会议表述当合规依据去报价。",
        "is_analysis": True,
        "source_url": "http://finance.people.com.cn/n1/2026/1211/c1004-40849790.html",
        "source_urls": [
            "http://finance.people.com.cn/n1/2026/1211/c1004-40849790.html",
            "https://www.chinanews.com.cn/cj/2026/12-10/10746433.shtml",
            "http://www.ce.cn/cysc/newmain/yc/jsxw/202612/t20261211_3326866.shtml",
        ],
        "confidence": "verified",
    },
    {
        "id": "s089",
        "date": "2026-12-11",
        "type": "政策",
        "title": "TC260 发《个人信息识别指南》：给「什么算个人信息」一把尺子，AI 应用拿数据前先过这一关",
        "org": "全国网络安全标准化技术委员会（TC260）",
        "claim": "12 月 11 日全国网安标委发布《网络安全标准实践指南——个人信息保护 个人信息识别指南》（网安秘字〔2026〕139 号，12 月 10 日签发）。文件给出个人信息的识别方法，对识别要素做解释和示例，供个人信息处理者判断手头的数据算不算个人信息。这一版不是 AI 专项文件；TC260 的 AI 专项是 9 月 15 日发布的《人工智能应用安全指引 总则》等 4 项实践指南，以及 9 月 18 日公开征求意见的《智能体系统开发安全指南（征求意见稿）》。",
        "impact": "① 做 AI 应用的人每天都在判断「这条数据算不算个人信息」——训练语料清洗、RAG 知识库、agent 工具返回的业务字段，都该先用这份指南的口径过一遍，再决定脱敏与授权。② 对安全厂商：可以把「识别 + 分级 + 脱敏」做成售前的小工具或评估项，客户听得懂、也容易验收。③ 提醒：别把它说成「AI 新规」，它是个人信息保护的基础尺子，AI 只是最需要它的场景之一。",
        "is_analysis": True,
        "source_url": "https://www.tc260.org.cn/tc260/tzgg/202612/1f38ae6dffab47f5b7b3e432f3ceaaaf.shtml",
        "source_urls": [
            "https://www.tc260.org.cn/tc260/tzgg/202612/1f38ae6dffab47f5b7b3e432f3ceaaaf.shtml",
        ],
        "confidence": "verified",
    },
]

signals.extend(new_signals)
save("ai-security-2026-signals.json", signals)

# ---------------------------------------------------------------- 投融资
deals = load("ai-security-2026-deals.json")
assert not any(d["id"] == "d071" for d in deals)
deals.append({
    "id": "d071",
    "date": "2026-12-11",
    "company": "Crimson Ray（被 Cisco 收购）",
    "country": "美国",
    "region": "美国",
    "round": "并购",
    "amount": "未披露",
    "amount_usd_m": None,
    "valuation": "",
    "investors": ["Cisco（收购方，团队并入 Splunk）"],
    "one_liner": "把安全调查做成可复用审计级智能体的 AI 工作台，被思科收进 Splunk",
    "description": "Crimson Ray 做的是安全团队的「AI 外壳」：在现有安全工具之上加一层统一的情报与推理层，把散落在各家工具里的上下文拉齐、归一、拼到一起，让分析员少花时间凑证据。做过的一次调查可以直接变成可复用的 agent，把分析师的判断路径和「老师傅经验」固化下来，它自己把这叫审计级 agent。思科把它收进 Splunk，意图是把思科的网络、云、身份、安全遥测和 Splunk 的数据，接到这层推理上，做「有人治理的智能体安全运营」。这是思科 2026 年第四笔收购，前三笔是 4 月 Galileo Technologies、5 月 Astrix Security、6 月 WideField Security，都是为 Splunk 补能力。",
    "team": "2026 年 6 月成立的隐身公司，三位创始人为 Amol Kabe、Adityashankar Kini、Karim Fanous，分别来自 Google、微软和 Netskope；团队还包括 Bushra Asif、Craig Jones",
    "source_url": "https://www.sdxcentral.com/news/cisco-acquires-mystery-ai-security-startup-crimson-ray/",
    "confidence": "reported",
})
save("ai-security-2026-deals.json", deals)

# ---------------------------------------------------------------- 行业术语
gl = load("ai-security-glossary.json")
new_terms = [
    {
        "id": "agent-harness",
        "term": "智能体外壳（Agent Harness）",
        "en": "Agent Harness",
        "cat": "attack",
        "hot": True,
        "plain": "模型只是会思考的「大脑」，harness 是把它包起来、给它接工具、发权限、管记忆和会话的那套工程外壳。同一个模型换一套外壳，能干的事和能被骗的方式都会变。",
        "use": "选型和验收天天碰到：Zscaler 说的 Cairn 是把 Claude Code 当 harness，CrowdStrike 打的 OpenClaw 本身也是一个 harness。采购时别只问「你们用哪个模型」，要问外壳给了 agent 哪些工具、默认要不要逐次批准、外部内容跟指令怎么隔离。",
        "src": "https://www.zscaler.com/blogs/security-research/china-nexus-threat-actor-weaponizes-cairn-large-scale-ai-assisted-attack",
    },
    {
        "id": "model-weight-theft",
        "term": "模型权重窃取（Model Weight Theft）",
        "en": "Model Weight Theft / Model Weight Exfiltration",
        "cat": "aisec",
        "hot": True,
        "plain": "权重就是模型训练完的那堆参数文件，等于配方本身。权重被偷走，别人就能自己跑一个差不多的模型，还绕开了你在 API 上做的所有管控和审计。",
        "use": "买模型服务、做私有化部署都要问四件事：权重放在哪、谁能读、有没有专用受限集群、有没有出网限制和访问审计。Anthropic 12 月 10 日一边说「没有哪家前沿开发者挡得住最顶尖攻击者偷权重」，一边把下一代模型预训练推后、把最强模型放进受限集群——这条已经是公开承认的短板。",
        "src": "https://www.anthropic.com/news/risk-report-updates",
    },
    {
        "id": "provenance-attestation",
        "term": "构建出处证明（Provenance Attestation）",
        "en": "Provenance Attestation / Trusted Publishing",
        "cat": "offense",
        "hot": True,
        "plain": "软件包发布时附一张签名证明：我是从哪个仓库、哪条流水线打出来的。它能挡住「山寨包」，但挡不住「官方账号被黑」——仓库被偷，证明照样是真的。",
        "use": "装 MCP server、agent 插件、Python / npm 包时，出处证明要配合固定版本、哈希校验、最小权限和出网白名单一起用。12 月 10 日的 zotero-mcp-server 0.18.1 就是带着有效出处证明的木马，靠的是维护者 GitHub 账号被盗。",
        "src": "https://docs.pypi.org/attestations/",
    },
]
existing = {t["id"] for t in gl["terms"]}
for t in new_terms:
    assert t["id"] not in existing
gl["terms"].extend(new_terms)
gl["meta"]["updated"] = "2026-12-12"
gl["meta"]["count"] = len(gl["terms"])
save("ai-security-glossary.json", gl)

# ---------------------------------------------------------------- 更新通知
upd = load("ai-security-updates.json")
upd["updates"] = [u for u in upd["updates"] if u["date"] != "2026-12-12"]
upd["updates"].insert(0, {
    "date": "2026-12-12",
    "summary": "一个操作者用开源智能体框架打到近 290 家机构、35.8 万次大模型调用只花两三千美元；Group-IB 捞回一个智能体 54 小时的作案日志、自己数出 1,560 万行金融数据；Anthropic 上调失准风险、把下一代模型预训练推到明年 1 月；zotero 的 MCP 服务器被投毒，还带着有效出处证明；中央经济工作会议把 AI 治理升级成「治理和风险防范处置体系」；思科把 Crimson Ray 收进 Splunk；新增智能体外壳、模型权重窃取、构建出处证明三个术语。",
    "deals": ["d071"],
    "signals": ["s083", "s084", "s085", "s086", "s087", "s088", "s089"],
    "glossary": ["agent-harness", "model-weight-theft", "provenance-attestation"],
})
upd["meta"]["updated"] = "2026-12-12"
save("ai-security-updates.json", upd)

print("ok: signals +%d -> %d | deals +1 -> %d | terms +%d -> %d | updates %d"
      % (len(new_signals), len(signals), len(deals), len(new_terms), len(gl["terms"]), len(upd["updates"])))
