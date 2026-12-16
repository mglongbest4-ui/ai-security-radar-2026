# -*- coding: utf-8 -*-
import json

D = []

def add(**kw):
    D.append(kw)

# ---------------- 1月 ----------------
add(id="d-2025-0128-token", date="2025-01-28", company="Token Security", country="以色列", region="以色列",
    round="A轮", amount="US$20M（累计 US$27M）", amount_usd_m=20, valuation="",
    investors=["Notable Capital（领投）", "TLV Partners", "Palo Alto Networks、CrowdStrike、Check Point、Venafi 等公司高管（天使）"],
    one_liner="非人类身份安全平台，管住机器凭证与 AI agent 的身份",
    description="Token 做的是企业里「非人身份」的发现与治理：API key、服务账号、令牌、证书这些机器凭证散落在云、SaaS 和本地系统里，通常远多于人类账号，却少有明确的归属人。平台接入现有身份源与各类技术栈，把机器身份全部盘点出来，标出每个身份由谁负责、被怎么使用，再据此做收敛和处置。它把「AI agent 正在成为日常劳动力」作为需求主线：agent 要调用系统和数据，就会不断复制出新的机器身份，成为攻击者绕开人类账号的入口。客户包括 HPE、Hibob。",
    team="未公开（公司总部在特拉维夫，本轮距其结束隐身约 8 个月）",
    source_url="https://www.prnewswire.com/news-releases/token-security-raises-20m-to-secure-enterprises-machine-identities--from-legacy-applications-to-ai-agents-302361620.html",
    confidence="verified")

add(id="d-2025-0130-clutch", date="2025-01-30", company="Clutch Security", country="以色列", region="以色列",
    round="A轮", amount="US$20M（累计 US$28.5M）", amount_usd_m=20, valuation="",
    investors=["SignalFire（领投）", "Lightspeed Venture Partners", "Merlin Ventures"],
    one_liner="把零信任延伸到非人类身份，覆盖 API key 与 AI agent 凭证",
    description="Clutch 的出发点是「边界消失后，非人身份成了新边界」：云原生、DevOps 自动化以及 AI agent，让 API key、密钥、服务账号、令牌和证书成为企业运转的核心，同时因为权限高、可从任何地方调用而成为首要攻击目标。平台做非人身份的全生命周期管理——发现、归属、权限收敛、轮换与吊销，并把零信任原则套到机器身份上。公司认为靠定期轮换密钥已经不够：暴露的密钥往往在几分钟内就被利用。",
    team="CEO 为 Ofir Har-Chen（官网博客署名），其余创始成员未在该页披露",
    source_url="https://www.clutch.security/blog/clutch-security-20M-series-a",
    confidence="verified")

add(id="d-2025-0130-operant", date="2025-01-30", company="Operant AI", country="美国", region="美国",
    round="A轮", amount="US$10M（累计 US$13.5M）", amount_usd_m=10, valuation="",
    investors=["SineWave Ventures（领投）", "Felicis（领投）", "Alumni Ventures", "Massive", "Calm Ventures", "Gaingels"],
    one_liner="云原生运行时防护，含 AI 应用与数据在使用中的实时拦截",
    description="Operant 做的是应用内部的运行时防护：在云原生应用里用「自适应内部防火墙」实时阻断攻击，而不是在边界上加一层规则。近一年新增的能力包括对「使用中的数据」的全链路保护——数据在应用内从进入到流出都被监控，并能自动脱敏 PII，让安全能力直接嵌进业务数据流。它把 AI 应用也纳入同一套运行时防护范围，强调在攻击发生前、中、后都能拦截。",
    team="2021 年由 Vrajesh Bhavsar 与 Priyanka、Ashley 共同创立（官网博客只给名字）",
    source_url="https://www.operant.ai/art-kubed/operant-ai-series-a",
    confidence="verified")

add(id="d-2025-0107-orchid", date="2025-01-07", company="Orchid Security", country="美国", region="美国",
    round="种子", amount="US$36M", amount_usd_m=36, valuation="",
    investors=["Team8（共同领投）", "Intel Capital（共同领投）", "Capital One", "Jeff Williams、Dror Davidoff、Zohar Alon 等天使"],
    one_liner="用大模型梳理碎片化身份系统，自动评估应用的认证与授权流",
    description="企业平均要管 1,200 个应用，身份与访问管理工具层层叠叠且不断变化，Orchid 想解决的就是这种碎片化带来的「看不清」。它的身份优先编排平台持续发现自建与 SaaS 应用，评估其认证与授权流程，找出暴露面并给出修复路径，不需要改应用代码。大模型在这里承担的是理解运行中应用的代码与身份流、做上下文推理并给出可解释判断。客户包括 Costco、Repsol；公司称客户上线速度提升 90%、专业服务成本下降 75%。",
    team="CEO 为 Roy Katmor；公司由 Team8 孵化，2025 年 1 月宣布种子轮",
    source_url="https://www.orchid.security/blog/press-release-introducing-orchid-security",
    confidence="verified")

add(id="d-2025-0122-dryrun", date="2025-01-22", company="DryRun Security", country="美国", region="美国",
    round="种子", amount="US$8.7M", amount_usd_m=8.7, valuation="",
    investors=["LiveOak Ventures（领投）", "Work-Bench（领投）", "Cannage Capital"],
    one_liner="用大模型做代码变更级安全审查，策略用自然语言写",
    description="DryRun 把安全审查前移到代码提交这一层：每次变更都结合静态上下文、变更上下文与应用上下文做「上下文安全分析」，判断这次改动是否引入风险，并直接给出处置建议。它同时推出自然语言代码策略（NLCP），让安全团队用业务语言描述规则，不必再维护大量脚本化策略，从而覆盖各种语言和框架的代码库。定位是替 AppSec 团队从海量变更里挑出真正需要人看的那一小部分。",
    team="未公开",
    source_url="https://www.prnewswire.com/news-releases/dryrun-security-secures-8-7m-launches-natural-language-code-policies-to-save-time-and-decrease-risk-in-application-security-302357155.html",
    confidence="verified")

# ---------------- 2月 ----------------
add(id="d-2025-0212-zilla", date="2025-02-12", company="Zilla Security（被 CyberArk 收购）", country="美国", region="美国",
    round="并购", amount="US$165M 现金 + 最高 US$10M 对价", amount_usd_m=165, valuation="",
    investors=["CyberArk（收购方，NASDAQ: CYBR）"],
    one_liner="AI 驱动的身份治理与权限自动化，被 CyberArk 收入",
    description="Zilla 做的是云原生的身份治理（IGA）：把用户的开通、权限申请、合规复核这些过去靠人力和表格完成的流程自动化，卖点是「用 AI 把 IGA 做简单」。CyberArk 把它并入身份安全平台后，以 Zilla Comply、Zilla Provisioning 等独立产品对外销售，补上现代化 IGA 这一块，并把权限治理往 AI 与自动化方向推。交易对价 1.65 亿美元现金，另有最高 1,000 万美元的业绩对价。",
    team="2019 年成立于波士顿，由 Deepak Taneja（CEO）与 Nitin Sonawane 创立；Taneja 此前创办的 Aveksa 曾被 RSA 收购",
    source_url="https://www.gunder.com/en/news-insights/client-news/zilla-security-announces-acquisition-by-cyberark",
    confidence="verified")

add(id="d-2025-0224-rad", date="2025-02-24", company="RAD Security", country="美国", region="美国",
    round="A轮", amount="US$14M（累计 US$20M）", amount_usd_m=14, valuation="",
    investors=["Cheyenne Ventures（领投）", "Forgepoint Capital", "Lytical Ventures", "Akamai", ".406 Ventures", "Vertex Ventures", "Gula Tech Adventures"],
    one_liner="以运行时行为基线防护云与 AI 工作负载",
    description="RAD 从云检测与响应（CDR）起步，用运行时安全与行为指纹给云环境建立基线，识别偏离基线的可疑行为，如数据外泄、异常身份使用与内部威胁。新一轮融资把它扩展成「AI 驱动的防御平台」：除了保护云基础设施，还监控 AI/LLM 工作负载，检测影子 AI、提示注入、数据外泄与合规问题，并用 AI 做告警分诊、压低平均响应时间。公司称平台面向有混合云与 AI 部署的企业安全团队。",
    team="CEO 兼联合创始人 Brooke Motta",
    source_url="https://forgepointcap.com/perspectives/rad-security-raises-14-million-in-series-a-to-launch-ai-driven-cybersecurity-platform/",
    confidence="verified")

add(id="d-2025-0225-dreadnode", date="2025-02-25", company="Dreadnode", country="美国", region="美国",
    round="A轮", amount="US$14M", amount_usd_m=14, valuation="",
    investors=["Decibel（领投）", "Next Frontier Capital", "In-Q-Tel（IQT）", "Sands Capital", "Indie VC"],
    one_liner="攻防一体的「进攻性 AI」平台，做 AI 红队与网络能力评测",
    description="Dreadnode 把自己定义为「进攻性 AI」公司：目标是让 AI 在网络攻防上达到甚至超过人类水平。产品有三块——Strikes 用来构建和执行网络能力评测，既测模型能力也为模型与 agent 生成训练数据；Spyglass 是 AI 红队工具箱，用来探测 AI 系统漏洞；Crucible 是 AI 攻防沙箱，供研究者练手。客户与合作方包括政府、企业和 AI 实验室，团队称平台是与这些伙伴共同打磨出来的。",
    team="2023 年由 Will Pearce（CEO，曾在微软与 NVIDIA 组建 AI 红队）与 Nick Landers（ offensive security 工程师与培训作者）创立",
    source_url="https://dreadnode.io/company/newsroom/series-a/",
    confidence="verified")

add(id="d-2025-0225-edera", date="2025-02-25", company="Edera", country="美国", region="美国",
    round="A轮", amount="US$15M（累计 US$20M）", amount_usd_m=15, valuation="",
    investors=["M12（微软风投，领投）", "Mantis VC", "In-Q-Tel（IQT）", "Eniac Ventures", "645 Ventures", "FPV Ventures", "Precursor Ventures", "Rosecliff Ventures"],
    one_liner="容器与 AI 工作负载的强隔离，防 GPU 共享带来的横向移动",
    description="Edera 做的是工作负载强隔离：容器共享内核带来的提权与横向移动风险，在 AI 场景里被共享 GPU 进一步放大。它的 Edera Protect 用架构级隔离让容器默认安全，开发者不用改工作流；本轮资金用于把能力扩到 AI 基础设施，并推出 Edera Protect AI，自动配置并隔离 GPU。触发点是 NVIDIA 容器工具链暴露的漏洞，说明 AI 环境的隔离不能靠默认配置。",
    team="CEO 兼联合创始人 Emily Long",
    source_url="https://edera.dev/stories/series-a",
    confidence="verified")

add(id="d-2025-0205-7ai-seed", date="2025-02-05", company="7AI", country="美国", region="美国",
    round="种子", amount="US$36M", amount_usd_m=36, valuation="",
    investors=["Greylock Partners", "Spark Capital", "CRV"],
    one_liner="用一群「蜂群式」AI agent 接管安全运营里的重复劳动",
    description="7AI 的判断是：把 AI 当「更快的 L1 分析师」方向错了，应该把本不该由人做的「非人类工作」整体交给 agent。平台由多组专职 agent 组成：先判断告警属于 EDR、云、邮件还是身份类问题，再分派给对应 agent 并行调查，最后汇总成可执行的结论，并计算影响面。它强调 agent 要理解企业内部的策略与角色，才能做出规则引擎做不到的判断。公司称发布时已在数十家企业生产环境运行。",
    team="2024 年由 Cybereason 创始人 Lior Div（CEO）与 Yonatan Striem-Amit（CTO）创立",
    source_url="https://www.prnewswire.com/news-releases/7ai-launches-agentic-security-platform---offloading-non-human-work-to-swarming-ai-agents-for-unprecedented-security-outcomes-302367591.html",
    confidence="verified")

# ---------------- 3月 ----------------
add(id="d-2025-0306-crogl", date="2025-03-06", company="Crogl", country="美国", region="美国",
    round="A轮", amount="US$25M A 轮 + US$5M 种子（累计 US$30M）", amount_usd_m=30, valuation="",
    investors=["Menlo Ventures（A 轮领投）", "Tola Capital", "Firestreak Ventures", "S3 Ventures", "AV8 Ventures"],
    one_liner="把「安全大模型」做成分析师的自主调查助手",
    description="Crogl 把大模型与知识图谱结合，做成能自己完成端到端调查的 agent：从告警分诊、威胁狩猎到合规文档，不需要预写剧本，也不需要把数据搬出客户环境。它的知识图谱让 agent 能跨异构安全数据源推理，把分析师的意图翻译成针对每个工具的精确查询。产品支持本地、私有云与气隙部署，三种模式功能一致；创始团队称目标是给分析师一套「钢铁侠战衣」，而不是再造一个告警面板。",
    team="创始人兼 CEO 为 Monzy Merza（前 Splunk 安全负责人）",
    source_url="https://www.crogl.co/resources/press/series-a-launch",
    confidence="verified")

add(id="d-2025-0327-straiker", date="2025-03-27", company="Straiker", country="美国", region="美国",
    round="A轮", amount="US$21M", amount_usd_m=21, valuation="",
    investors=["Lightspeed Ventures", "Bain Capital Ventures"],
    one_liner="AI 应用与 agent 的红队评估 + 运行时护栏",
    description="Straiker 从隐身状态发布，主打「AI 原生」的安全平台：Ascend AI 做 AI 专用的攻击模拟，用一套持续更新的 AI 安全威胁集给应用和 agent 做一次性或持续评估；Defend AI 把防护从提示词层扩展到模型、应用、agent、身份与数据各层，并对评估发现的风险自动阻断。底层引擎由一组小型微调模型组成，跨层推理，强调低延迟与隐私保护。公司同时设有 AI 安全研究团队 STAR。",
    team="CEO 兼联合创始人 Ankur Shah、CTO 兼联合创始人 Sreenath Kurupati",
    source_url="https://www.straiker.ai/blog/straiker-launches-with-21-million-to-safeguard-ai",
    confidence="verified")

add(id="d-2025-0326-getreal", date="2025-03-26", company="GetReal Security", country="美国", region="美国",
    round="A轮", amount="US$17.5M", amount_usd_m=17.5, valuation="",
    investors=["Forgepoint Capital（领投）", "Ballistic Ventures", "Evolution Equity", "K2 Access Fund", "In-Q-Tel（IQT）", "Cisco Investments", "Capital One Ventures"],
    one_liner="深伪与 AI 仿冒内容的检测、取证与实时防御",
    description="GetReal 面向生成式 AI 带来的新型攻击：深伪视频、AI 克隆语音、伪造身份与合成媒体。它的平台统一处理图片、音频、视频，既能对文件做取证式鉴定，也能对实时音视频流做检测，帮助企业在会议、客服、转账等场景识别「对面是不是真人」。公司由数字取证学者与安全行业人士共同创办，客户覆盖金融、科技等对身份核验要求高的行业。",
    team="联合创始人兼首席科学家 Hany Farid（UC Berkeley 数字取证专家）；联合创始团队来自安全与学术界",
    source_url="https://www.getrealsecurity.com/press/press-releases/getreal-security-raises-17-5m-series-a-led-by-forgepoint-capital-to-address-rapidly-growing-threats-associated-with-generative-ai-and-malicious-digital-media",
    confidence="verified")

# ---------------- 4月 ----------------
add(id="d-2025-0428-protectai", date="2025-04-28", company="Protect AI（被 Palo Alto Networks 收购）", country="美国", region="美国",
    round="并购", amount="未披露（Globes 报道约 US$650–700M）", amount_usd_m=700, valuation="",
    investors=["Palo Alto Networks（收购方，NASDAQ: PANW）"],
    one_liner="AI 安全态势管理与模型扫描，被 Palo Alto 收购",
    description="Protect AI 是「Securing AI」方向的早期代表：AI Radar 做 AI/ML 供应链的资产盘点、模型扫描与 AI-SPM，帮企业看清用了哪些模型、数据集与组件，以及哪里存在风险；此前还收购 SydeLabs，补上 GenAI 攻击模拟。Palo Alto 收购它的目的是加速 Prisma AIRS——覆盖模型扫描、风险评估、GenAI 运行时防护、态势管理与 agent 安全的一体化平台。官方未披露金额，Globes 等媒体报道约 6.5–7 亿美元。",
    team="联合创始人兼 CEO Ian Swanson；2022 年成立，2024 年 8 月完成 6,000 万美元 B 轮、累计融资 1.085 亿美元",
    source_url="https://investors.paloaltonetworks.com/news-releases/news-release-details/palo-alto-networks-announces-intent-acquire-protect-ai-game",
    confidence="verified")

add(id="d-2025-0428-veza", date="2025-04-28", company="Veza", country="美国", region="美国",
    round="C轮及以后", amount="US$108M（累计 US$235M）", amount_usd_m=108, valuation="US$808M",
    investors=["New Enterprise Associates（领投）", "Atlassian Ventures", "Workday Ventures", "Snowflake Ventures", "Accel", "GV", "True Ventures", "Norwest", "Ballistic Ventures", "J.P. Morgan", "Capital One Ventures", "Blackstone Innovations Investments"],
    one_liner="用「访问图谱」管人、机器与 AI 身份的权限",
    description="Veza 的核心是 Access Graph：把企业里每个身份（人、机器、后来的 AI agent）、每个系统与每条权限汇成一张可查询的图，用来回答「谁能删这张表」「哪些 agent 能导出敏感数据」这类问题。它把身份治理、特权访问监控、非人身份安全、数据系统访问等场景收进一个平台，强调不做静态审计，而是持续可视化并收敛权限。客户包括 Blackstone、Workday、Snowflake、Sallie Mae。七个月后 ServiceNow 宣布收购它。",
    team="联合创始人兼 CEO Tarun Thakur；2020 年成立",
    source_url="https://veza.com/company/press-room/series-d-announcement/",
    confidence="verified")

add(id="d-2025-0416-pillar", date="2025-04-16", company="Pillar Security", country="以色列", region="以色列",
    round="种子", amount="US$9M", amount_usd_m=9, valuation="",
    investors=["Shield Capital（领投）", "Golden Ventures", "Ground Up Ventures", "战略天使"],
    one_liner="覆盖 AI 全生命周期的端到端安全控制",
    description="Pillar 把 AI 系统当成一条新的软件生命周期来防护：自动梳理企业内所有 AI 资产（模型、数据集、提示词、notebook、框架），再对模型、基础设施、应用与 agent 层做对抗测试，最后按每个应用的风险画像下发自适应护栏。它强调与现有代码仓库、数据平台、AI/ML 平台集成，不改变团队工作流。公司引用 Deloitte 调查称，五分之二的组织已发生过 AI 相关安全或隐私事件，其中四分之一是恶意攻击。",
    team="CEO 兼联合创始人 Dor Sarig",
    source_url="https://www.globenewswire.com/news-release/2025/4/16/3062627/0/en/pillar-security-raises-9m-to-help-enterprises-build-and-run-secure-ai-software.html",
    confidence="verified")

add(id="d-2025-0415-virtue", date="2025-04-15", company="Virtue AI", country="美国", region="美国",
    round="A轮", amount="US$30M（种子 + A 轮合计）", amount_usd_m=30, valuation="",
    investors=["Lightspeed Venture Partners", "Walden Catalyst Ventures", "Prosperity7", "Factory", "Osage University Partners", "Lip-Bu Tan 等天使"],
    one_liner="红队、护栏与安全 agent 三件套，做企业 AI 安全平台",
    description="Virtue AI 由四位 AI 安全学者创办，产品分三块：VirtueRed 用算法而非人力做红队，覆盖 320 多个监管与场景风险类别（幻觉、隐私泄露、越狱、提示注入）；VirtueGuard 是护栏模型，覆盖文本、图像、音频、视频与代码、90 多种语言，公司称比同类快 30 倍、效果好 40–50%；VirtueAgent 把企业内部安全要求与监管条款自动翻译成可执行策略。客户包括 Uber 与 Glean。",
    team="联合创始人 Bo Li（CEO）、Dawn Song、Carlos Guestrin、Sanmi Koyejo，分别来自 UIUC、UC Berkeley、斯坦福等",
    source_url="https://www.businesswire.com/news/home/20250415693312/en/Virtue-AI-Raises-%2430-Million-in-Seed-and-Series-A-Funding-to-Bridge-the-Critical-AI-Security-Gap",
    confidence="verified")

add(id="d-2025-0402-adaptive", date="2025-04-02", company="Adaptive Security", country="美国", region="美国",
    round="A轮", amount="US$43M", amount_usd_m=43, valuation="",
    investors=["Andreessen Horowitz（领投）", "OpenAI Startup Fund（领投）", "Abstract Ventures", "Eniac Ventures", "CrossBeam Ventures", "K5"],
    one_liner="用 AI 深伪与钓鱼模拟训练员工，防社会工程攻击",
    description="Adaptive 认为生成式 AI 让社会工程攻击的门槛骤降：深伪人设可以打实时电话、发短信、写邮件，模仿真人语气。它的平台用 AI 生成「假 CEO」式的深伪攻击做演练，覆盖语音、短信与邮件，员工中招后自动进入针对性培训；同时提供风险评分、可疑邮件上报与实时处置。OpenAI 通过 Startup Fund 参与本轮，这是它首次投资网络安全公司。",
    team="CEO 兼联合创始人 Brian Long；2023 年成立，客户超过 100 家",
    source_url="https://www.prnewswire.com/news-releases/adaptive-security-raises-43m-from-a16z-and-openai-startup-fund-to-combat-ai-powered-cyber-attacks-including-deepfakes-vishing-and-smishing-302417695.html",
    confidence="verified")

add(id="d-2025-0402-cyberhaven", date="2025-04-02", company="Cyberhaven", country="美国", region="美国",
    round="C轮及以后", amount="US$100M（累计 US$250M）", amount_usd_m=100, valuation="US$1B",
    investors=["StepStone Group（领投）", "Schroders", "Industry Ventures"],
    one_liner="用数据血缘模型防员工把敏感数据喂给 AI 工具",
    description="Cyberhaven 做的是数据检测与响应（DDR）：用自研的「大型血缘模型」（在数据流而非语言数据上训练）追踪数据在企业内的起源、移动与变形，从而判断哪些数据流有风险并给出解释。落地场景很具体——员工把代码、财务数据、客户信息贴进未经批准的 AI 工具时，平台能实时识别并阻断。估值一年内涨了七倍，公司计划用这笔钱做并购与扩张。",
    team="未公开",
    source_url="https://www.prnewswire.com/news-releases/cyberhaven-raises-100-million-series-d-at-1-billion-valuation-302418497.html",
    confidence="verified")

# ---------------- 5月 ----------------
add(id="d-2025-0527-redcanary", date="2025-05-27", company="Red Canary（被 Zscaler 收购）", country="美国", region="美国",
    round="并购", amount="US$675M（现金）", amount_usd_m=675, valuation="",
    investors=["Zscaler（收购方，NASDAQ: ZS）"],
    one_liner="MDR 服务商被 Zscaler 收购，拼「代理式 SOC」",
    description="Red Canary 做了十多年托管检测与响应（MDR），强项是端到端威胁检测、研判与自动化处置的运营经验。Zscaler 把它与自己的零信任平台、海量安全遥测和 ThreatLabz 情报合并，目标是做「代理式 SOC」：AI 工作流处理大部分告警，人只在例外时介入。Zscaler 在财报中披露交易总对价 6.75 亿美元现金，另加员工股权。",
    team="Red Canary CEO 兼联合创始人 Brian Beyer（公司博客署名）",
    source_url="https://ir.zscaler.com/news-releases/news-release-details/zscaler-accelerate-innovation-ai-powered-security-operations",
    confidence="verified")

add(id="d-2025-0527-veriti", date="2025-05-27", company="Veriti（被 Check Point 收购）", country="以色列", region="以色列",
    round="并购", amount="未披露（Calcalist 估计逾 US$1 亿）", amount_usd_m=100, valuation="",
    investors=["Check Point（收购方，NASDAQ: CHKP）"],
    one_liner="多厂商暴露面自动修复，被 Check Point 收购",
    description="Veriti 做「先发式暴露管理」（PEM）：接入 70 多家安全厂商的工具，持续读取漏洞、日志与威胁指标，再用跨厂商的虚拟补丁把防护推到防火墙上，把「从发现到处置」从数周压到分钟级。Check Point 把它并入威胁暴露与风险管理产品线，与外部风险管理（原 Cyberint）组成完整的风险闭环，并用它消化 Wiz 等伙伴的云暴露数据。",
    team="2021 年由 Adi Ikan（CEO）与 Oren Koren（CPO）创立，两人均为前 Check Point 员工",
    source_url="https://www.checkpoint.com/press-releases/check-point-to-acquire-veriti-to-transform-threat-exposure-management-and-reduce-organizations-cyber-attack-surface/",
    confidence="verified")

add(id="d-2025-0512-theom", date="2025-05-12", company="Theom", country="美国", region="美国",
    round="A轮", amount="US$20M", amount_usd_m=20, valuation="",
    investors=["Wing VC（领投）", "Databricks Ventures", "Snowflake Ventures", "SentinelOne S Ventures"],
    one_liner="以数据为中心的 AI 安全平台，做「数据运营中心」",
    description="Theom 主张 AI 时代的安全边界不是基础设施而是数据。它的数据运营中心（DOC）从数据出发，叠加身份、意图、血缘与使用情况，实时回答「谁动了最敏感的数据、数据正流向哪里、这次动作会不会违规」。平台以无 agent 方式做实时阻断，覆盖 Snowflake、Databricks、云与 SaaS、向量库与 GenAI 管道。客户包括 Fiserv、JetBlue、Tradeweb、Grammarly。",
    team="联合创始人兼 CEO Navindra Yadav",
    source_url="https://theom.ai/ai-data-becomes-mission-critical-theom-raises-20-million-series-a-to-launch-the-first-data-operations-center/",
    confidence="verified")

add(id="d-2025-0507-jericho", date="2025-05-07", company="Jericho Security", country="美国", region="美国",
    round="A轮", amount="US$15M", amount_usd_m=15, valuation="",
    investors=["Era Fund（领投）", "Lux Capital", "Dash", "Gaingels Enterprise", "Gaingels AI", "Distique", "Plug & Play", "Henry", "Metalab", "Fog", "KBTG", "Textbook"],
    one_liner="用对话式 AI 钓鱼演练训练员工识别深伪诈骗",
    description="Jericho 把钓鱼演练做成「对话」：agentic AI 模拟攻击者，用邮件、实时短信、语音电话与员工多轮周旋，训练他们识别社会工程与深伪诈骗，而不是只点一次链接。它同时上线自助式体验与三档订阅，企业可以在几分钟内开通试用，不需要销售介入。公司认为 AI 让钓鱼更个性化、更可信、更规模化，防御必须同速。",
    team="CEO Sage Wohns",
    source_url="https://www.prnewswire.com/news-releases/jericho-unveils-a-self-service-ai-powered-phishing-defense-experience-at-scale-302447956.html",
    confidence="verified")

# ---------------- 6月 ----------------
add(id="d-2025-0611-cyera", date="2025-06-11", company="Cyera", country="以色列", region="以色列",
    round="C轮及以后", amount="US$540M（累计超 US$1.3B）", amount_usd_m=540, valuation="US$6B",
    investors=["Georgian（领投）", "Greenoaks（领投）", "Lightspeed Venture Partners（领投）", "Accel", "Coatue", "Cyberstarts", "Redpoint", "Sapphire Ventures", "Sequoia Capital", "Spark Capital"],
    one_liner="AI 原生数据安全平台，为企业用 AI 守住数据底座",
    description="Cyera 做数据安全态势管理（DSPM）起家：自动发现、分类、评估并保护散落在云、SaaS、数据仓库与本地环境里的敏感数据，再用策略引擎给出访问控制与修复建议。它把「企业要上 AI，就得先把喂给 AI 的数据管住」讲成主线，平台用 AI 持续学习企业专有数据及业务用途。半年内估值翻倍到 60 亿美元，累计融资超过 13 亿美元，并明确要拿钱做并购。",
    team="2021 年由 Yotam Segev（CEO）与 Tamar Bar-Ilan（CTO）创立，两人均为 8200 部队与 Talpiot 项目出身",
    source_url="https://www.cyera.com/press-releases/ai-native-security-leader-cyera-doubles-customer-base-in-six-months-reaching-6-billion-valuation",
    confidence="verified")

add(id="d-2025-0624-xbow", date="2025-06-24", company="XBOW", country="美国", region="美国",
    round="B轮", amount="US$75M（累计 US$117M）", amount_usd_m=75, valuation="",
    investors=["Altimeter（领投）", "Sequoia Capital", "Nat Friedman"],
    one_liner="自主渗透测试：AI 像顶级黑客一样持续打自己的系统",
    description="XBOW 的 AI 不模拟攻击，而是真的去打：在客户授权的生产环境里自主完成侦察、漏洞发现与利用验证，把「一次性渗透测试」变成随代码迭代持续运行的能力。它的 AI 在 2025 年 6 月登上 HackerOne 美国榜首，成为首个超过所有人类选手的自主系统；公司称已在银行与科技公司发现上千个漏洞，其中数百个被确认为真实问题并修复。",
    team="创始人兼 CEO Oege de Moor",
    source_url="https://www.gunder.com/en/news-insights/client-news/xbow-announces-dollar75m-series-b-financing",
    confidence="verified")

add(id="d-2025-0624-invariant", date="2025-06-24", company="Invariant Labs（被 Snyk 收购）", country="瑞士", region="欧洲",
    round="并购", amount="未披露", amount_usd_m=0, valuation="",
    investors=["Snyk（收购方）"],
    one_liner="MCP 与 agent 安全的早期研究团队，被 Snyk 收入",
    description="Invariant Labs 是 ETH 苏黎世孵化的 AI 安全研究团队，最早系统性地提出并命名了 MCP 的「工具投毒」（tool poisoning）与「MCP rug pull」，并做出 Guardrails、Explorer、Gateway、MCP-scan 等工具：在 LLM 与 agent 层做透明的安全层，能扫描 MCP 服务器、检查工具描述里的隐藏指令、在运行时拦截策略违规。Snyk 把它并入新成立的 Snyk Labs 与 AI Trust Platform，用来补上 agentic AI 的实时防护。",
    team="Marc Fischer（CEO）、Luca Beurer-Kellner（首席科学家）、Mislav Balunović 等，联合创始人包括 ETH 教授 Martin Vechev 与 Florian Tramèr；2024 年从 ETH 分拆",
    source_url="https://snyk.io/news/snyk-acquires-invariant-labs-to-accelerate-agentic-ai-security-innovation/",
    confidence="verified")

add(id="d-2025-0610-horizon3", date="2025-06-10", company="Horizon3.ai", country="美国", region="美国",
    round="C轮及以后", amount="US$100M（累计 US$178.5M）", amount_usd_m=100, valuation="",
    investors=["NEA（领投）", "SignalFire", "Craft Ventures", "9Yards Capital", "Qualcomm Ventures"],
    one_liner="NodeZero 自主渗透测试平台，主打「AI 打 AI」",
    description="Horizon3 的 NodeZero 在生产环境里自主执行真实攻击：自己找攻击路径、串联错误配置与弱凭证、证明可利用性，再指导防守方修哪里。它靠强化学习、图推理与 AI 驱动，每次测试都为模型积累训练数据，形成数据飞轮。公司称已有 3,000 多家组织使用、完成 15 万次以上自主渗透测试，ARR 同比增长超过 100%，并进入 NSA 的持续自主渗透测试（CAPT）项目。",
    team="CEO 兼联合创始人 Snehal Antani",
    source_url="https://www.businesswire.com/news/home/20250610254822/en/Horizon3.ai-Raises-%24100M-to-Cement-Leadership-in-Autonomous-Security",
    confidence="verified")

# ---------------- 7月 ----------------
add(id="d-2025-0731-noma", date="2025-07-31", company="Noma Security", country="以色列", region="以色列",
    round="B轮", amount="US$100M（累计 US$132M）", amount_usd_m=100, valuation="",
    investors=["Evolution Equity Partners（领投）", "Ballistic Ventures", "Glilot Capital"],
    one_liner="统一的 AI 与 agent 安全平台：发现、评估、红队与运行时防护",
    description="Noma 把自己定位成 CISO 管 AI 风险的一站式平台：持续发现企业里的 AI 资产与 agent（云、代码仓库、AI 开发平台），做 AI 安全态势管理与风险排序，再用红队与运行时护栏拦截恶意提示、越界输出与未授权行为，同时对齐治理与合规要求。公司称一年内 ARR 增长超过 1,300%，客户覆盖金融、生命科学、零售与大型科技公司，有客户每月处理数亿条提示。",
    team="CEO 兼联合创始人 Niv Braun；2023 年成立，2024 年 11 月结束隐身",
    source_url="https://noma.security/blog/noma-security-raises-100m-to-drive-adoption-of-ai-agent-security",
    confidence="verified")

add(id="d-2025-0729-prophet", date="2025-07-29", company="Prophet Security", country="美国", region="美国",
    round="A轮", amount="US$30M", amount_usd_m=30, valuation="",
    investors=["Accel（领投）", "Bain Capital Ventures", "战略投资人"],
    one_liner="Agentic AI SOC：自主调查告警、狩猎与调优检测",
    description="Prophet 把 SOC 的整条工作流交给 agent：告警进来后自主调查、收集证据、用平实的语言给出结论与时间线；另有威胁狩猎助手与检测顾问，根据真实遥测找检测盲区、减少告警噪音。它刻意区别于「copilot」——不需要分析师逐条提问，agent 在告警触发时就自己开工，并记录推理过程以便审计。公司称半年完成 100 万次以上自主调查，响应快 10 倍、误报少 96%。",
    team="联合创始人兼 CEO Kamal Shah",
    source_url="https://www.prophetsecurity.ai/blog/prophet-security-raises-30-million-series-a-led-by-accel",
    confidence="verified")

add(id="d-2025-0717-dropzone", date="2025-07-17", company="Dropzone AI", country="美国", region="美国",
    round="B轮", amount="US$37M", amount_usd_m=37, valuation="",
    investors=["Theory Ventures（领投）", "Madrona", "Decibel Ventures", "Pioneer Square Labs", "In-Q-Tel（IQT）"],
    one_liner="预训练的 AI SOC 分析师，自动清掉大部分一线告警",
    description="Dropzone 的预训练 agent 直接扮演 Tier-1 分析师：接到告警后自主调查、给出高保真结论、把需要人看的事件升级出来，不需要客户写提示词、代码或剧本。公司称客户能自主清掉 90% 的一线工单，单条告警调查时间从约 25 分钟降到 3–10 分钟，误报率低于 10%、漏报低于 1%。客户超过 100 家，包括 UiPath、Zapier 与多家 MSSP。",
    team="创始人兼 CEO Edward Wu（前 ExtraHop 八年）",
    source_url="https://www.dropzone.ai/newsroom/dropzone-ai-37m-series-b-funding-ai-soc-agents",
    confidence="verified")

add(id="d-2025-0729-promptfoo", date="2025-07-29", company="Promptfoo", country="美国", region="美国",
    round="A轮", amount="US$18.4M（累计 US$23.4M）", amount_usd_m=18.4, valuation="",
    investors=["Insight Partners（领投）", "Andreessen Horowitz"],
    one_liner="开源 AI 红队与评测框架，把安全测试塞进研发流水线",
    description="Promptfoo 从开源评测框架长成 AI 安全测试平台：针对提示注入、越狱、数据泄露、不安全工具调用等风险，自动生成针对每个组织的攻击、跑回归测试，并把结果接入现有漏洞管理流程，形成「发现—修复—回归」闭环。它的开源工具被 10 万名以上开发者使用，商业版进入 30 家以上财富 500 强，客户集中在零售、电信与金融。",
    team="CEO 兼联合创始人 Ian Webster；2024 年成立",
    source_url="https://www.prnewswire.com/news-releases/promptfoo-raises-18-4-million-series-a-to-build-definitive-ai-security-stack-302513605.html",
    confidence="verified")

add(id="d-2025-0730-legion", date="2025-07-30", company="Legion", country="美国", region="美国",
    round="A轮", amount="US$38M（种子 + A 轮合计）", amount_usd_m=38, valuation="",
    investors=["Coatue（领投）", "Accel", "Picture Capital"],
    one_liner="浏览器原生 AI SOC 助手，学着分析师的方式干活",
    description="Legion 做的是浏览器扩展形态的 AI SOC 伙伴：它观察分析师怎么调查（看哪些页面、查哪些系统、怎么下判断），把流程学下来并自动执行，从而把老分析师的打法复制给整个团队。它靠视觉模型理解浏览器里的操作，能配合现有 SIEM、邮件、威胁情报与自研系统工作，可在人工监督下运行，也可完全自主。公司由微软 Sentinel 与剑桥 AI 研究背景的成员创立。",
    team="2024 年成立，创始团队来自微软 Sentinel 与剑桥 AI 研究（页面未具名）",
    source_url="https://www.securityweek.com/legion-emerges-from-stealth-with-38-million-in-funding/",
    confidence="reported")

# ---------------- 8月 ----------------
add(id="d-2025-0805-prompt", date="2025-08-05", company="Prompt Security（被 SentinelOne 收购）", country="以色列", region="以色列",
    round="并购", amount="未披露（Calcalist 估计约 US$250M）", amount_usd_m=250, valuation="",
    investors=["SentinelOne（收购方，NYSE: S）"],
    one_liner="企业 GenAI 与 agent 运行时防护，被 SentinelOne 收购",
    description="Prompt Security 保护的是员工用 AI 的每一个接触点：浏览器、桌面应用与 API，实时看清谁在用哪些模型、共享了什么数据，并拦截提示注入、数据外泄与滥用；它还提供 MCP 网关，拦截 AI 应用与上万个 MCP 服务器之间的每次调用。2023 年成立、不到两年被收购，SentinelOne 把它作为 GenAI 与 agent 安全层并入 Singularity 平台，交易对价未披露，Calcalist 估计约 2.5 亿美元。",
    team="CEO 兼联合创始人 Itamar Golan；2023 年成立",
    source_url="https://www.sentinelone.com/press/sentinelone-to-acquire-prompt-security-to-advance-genai-security/",
    confidence="verified")

add(id="d-2025-0807-aimintel", date="2025-08-07", company="AIM Intelligence", country="韩国", region="其他",
    round="天使", amount="US$1.3M（Pre-Series A，累计约 US$1.42M）", amount_usd_m=1.3, valuation="",
    investors=["Mirae Asset Capital（领投）", "Bluepoint Partners（LG U+ 战略基金）", "Z Venture Capital", "Mashup Ventures"],
    one_liner="韩国的生成式 AI 安全基础设施：红队、护栏与 agent 监督",
    description="AIM Intelligence 面向企业生成式 AI 的三类风险：幻觉、数据泄露与对抗性滥用。产品包括自动做 AI 红队与漏洞发现的 AIM Red、实时过滤输入输出的 AIM Guard，以及监控 AI agent 推理路径、发现策略漂移的 AIM Supervisor。客户有 KB 国民卡、KB 证券、友利银行与 LG U+，并与 KT、LG AI Research、韩国信用信息服务等做生成式 AI 可靠性评测；团队曾获 Meta Llama 影响力奖，并在 Anthropic 的漏洞赏金项目中报过模型问题。",
    team="CEO 为 David Yu（公司英文稿署名）；创始团队有 AI 安全研究背景，论文见于 ICML、ACL",
    source_url="https://www.einpresswire.com/article/837669127/aim-intelligence-secures-1-3m-pre-a-to-set-global-standard-in-generative-ai-security",
    confidence="verified")

add(id="d-2025-0814-archestra", date="2025-08-14", company="Archestra", country="英国", region="欧洲",
    round="种子", amount="US$3.3M（pre-seed）", amount_usd_m=3.3, valuation="",
    investors=["Concept Ventures（领投）", "Zero Prime Ventures", "Celero Ventures", "RTP Global", "Aloniq"],
    one_liner="开源的 MCP 编排器，给企业 AI agent 加权限与护栏",
    description="Archestra 盯的是 MCP 落地的安全缺口：MCP 让 agent 能连 Slack、邮件、CRM、HR 系统，但一个权限过大的 agent 几秒钟就能扒走工资数据或删掉关键文件。它做的是开源、安全优先的 MCP 编排层——在权限、数据管理、审计与合规上加一层，让非技术人员也能安全地把 agent 接进工作流，同时保留人对关键动作的控制。公司成立三周就组好团队、两周内完成融资，走开源核心加企业版的路线。",
    team="CEO Matvey Kukuy 与 CTO Ildar Iskhakov，此前共同创办 Amixr（被 Grafana 收购），Kukuy 还做过 Keep（被 Elastic 收购）",
    source_url="https://concept.vc/news/backing-archestra-building-the-guardrails-for-ai-adoption-in-enterprise",
    confidence="verified")

# ---------------- 9月 ----------------
add(id="d-2025-0903-aimsec", date="2025-09-03", company="Aim Security（被 Cato Networks 收购）", country="以色列", region="以色列",
    round="并购", amount="未披露（Calcalist 估计 US$300–350M）", amount_usd_m=350, valuation="",
    investors=["Cato Networks（收购方）"],
    one_liner="企业 AI 使用、私有 AI 应用与 agent 的防护，被 Cato 收购",
    description="Aim 把企业 AI 安全拆成三块：管员工用公网 AI（发现影子 AI、监控并保护交互，覆盖 Copilot、Cursor 与本地 MCP agent）；用 AI 防火墙保护内部 AI 应用与 agent 的运行时攻击；用 AI-SPM 管 agent 开发全生命周期的模型与配置风险。它的研究团队发现了 Microsoft 365 Copilot 首个零点击漏洞 EchoLeak（CVE-2025-32711）。Cato 把这套能力并进 SASE 平台，成为其首次收购；Calcalist 估计作价 3–3.5 亿美元。",
    team="2022 年由 Matan Getz（CEO）与 Adir Gruss（CTO）创立，两人均为 8200 部队出身；成立约两年半、约 30–40 人",
    source_url="https://www.prnewswire.com/news-releases/cato-networks-acquires-aim-security-to-extend-sase-leadership-and-secure-enterprise-ai-transformation-302543642.html",
    confidence="verified")

add(id="d-2025-0908-observo", date="2025-09-08", company="Observo AI（被 SentinelOne 收购）", country="美国", region="美国",
    round="并购", amount="约 US$225M（现金 + 股票）", amount_usd_m=225, valuation="",
    investors=["SentinelOne（收购方，NYSE: S）"],
    one_liner="AI 原生遥测管道，被 SentinelOne 收购",
    description="Observo 做的是 SIEM 之前的实时数据管道：接入任何来源的日志，用 AI 在传输中就完成分类、脱敏、关联、摘要与路由，把数据量压掉最多 80%，需要时再还原全量日志。对 SentinelOne 来说，这是给 AI SIEM 与自主 SOC 打数据底座——agent 要快速推理，前提是喂进去的数据已经清洗、富化过。交易对价约 2.25 亿美元，以现金加股票支付。",
    team="未公开",
    source_url="https://www.sentinelone.com/press/sentinelone-to-acquire-observo-ai-to-revolutionize-siem-and-security-operations/",
    confidence="verified")

add(id="d-2025-0911-calypso", date="2025-09-11", company="CalypsoAI（被 F5 收购）", country="爱尔兰", region="欧洲",
    round="并购", amount="US$180M", amount_usd_m=180, valuation="",
    investors=["F5（收购方，NASDAQ: FFIV）"],
    one_liner="AI 推理层的护栏、红队与数据保护，被 F5 以 1.8 亿美元收购",
    description="CalypsoAI 做的是模型推理层的安全：用 agent 持续对模型做红队与压力测试（每月超过 1 万条新攻击提示），在推理时拦提示注入与越狱、防敏感数据外泄，并给出统一的审计与合规视图，适配 SaaS、本地与混合部署。客户集中在金融等受监管行业。F5 以 1.8 亿美元现金收购，把能力并进应用交付与安全平台（ADSP），补上「保护 AI 推理」这一段。",
    team="CEO Donnchadh Casey；公司在都柏林有主要运营",
    source_url="https://www.f5.com/company/news/press-releases/f5-to-acquire-calypsoai-to-bring-advanced-ai-guardrails-to-large-enterprises",
    confidence="verified")

add(id="d-2025-0916-lakera", date="2025-09-16", company="Lakera（被 Check Point 收购）", country="瑞士", region="欧洲",
    round="并购", amount="未披露", amount_usd_m=0, valuation="",
    investors=["Check Point（收购方，NASDAQ: CHKP）"],
    one_liner="实时 LLM 防护与 AI 红队，被 Check Point 收入",
    description="Lakera 是做 LLM 运行时防护的代表公司：Guard 在提示、RAG 与 MCP 层实时拦截提示注入、数据泄露与模型操纵，Red 做上线前的对抗评估；其 Gandalf 对抗平台积累 8,000 万条以上攻击样本，公司称检测率超过 98%、延迟低于 50 毫秒、误报低于 0.5%。Check Point 收购后以它为基础组建全球 AI 安全卓越中心，并把能力嵌进 CloudGuard WAF 与 GenAI Protect，交易金额未披露。",
    team="联合创始人兼 CEO David Haber；创始团队来自 Google 与 Meta，团队中有 11 位博士，研发中心在苏黎世与旧金山",
    source_url="https://www.checkpoint.com/press-releases/check-point-acquires-lakera-to-deliver-end-to-end-ai-security-for-enterprises/",
    confidence="verified")

add(id="d-2025-0916-pangea", date="2025-09-16", company="Pangea（被 CrowdStrike 收购）", country="美国", region="美国",
    round="并购", amount="未披露（WSJ 报道约 US$260M）", amount_usd_m=260, valuation="",
    investors=["CrowdStrike（收购方，NASDAQ: CRWD）"],
    one_liner="提示词层防护与 AI 检测响应（AIDR），被 CrowdStrike 收购",
    description="Pangea 做 GenAI 应用的护栏与安全 API：AI Guard 防敏感数据外泄，Prompt Guard 防提示工程与越狱，公司称对直接与间接提示注入的拦截率可达 99%、延迟低于 30 毫秒。CrowdStrike 把它接进 Falcon，提出「AI 检测与响应（AIDR）」——把 EDR 的思路搬到 AI 上，覆盖数据、模型、agent、身份、基础设施与交互全过程。官方未披露金额，WSJ 报道约 2.6 亿美元。",
    team="创始人兼 CEO Oliver Friedrichs，此前创办 SOAR 厂商 Phantom（2018 年被 Splunk 以 3.5 亿美元收购）；2021 年成立",
    source_url="https://www.crowdstrike.com/en-us/press-releases/crowdstrike-to-acquire-pangea-to-secure-every-layer-of-enterprise-ai/",
    confidence="verified")

add(id="d-2025-0917-irregular", date="2025-09-17", company="Irregular", country="以色列", region="以色列",
    round="A轮", amount="US$80M（种子 + A 轮合计）", amount_usd_m=80, valuation="US$450M（TechCrunch 引消息人士）",
    investors=["Sequoia Capital（领投）", "Redpoint Ventures（领投）", "Swish Ventures", "Assaf Rappaport 等天使"],
    one_liner="前沿模型安全实验室：在发布前用仿真环境测攻防",
    description="Irregular（原 Pattern Labs）把自己定位成「前沿 AI 安全实验室」：搭复杂的网络仿真环境，让 AI 同时扮演攻击者与防守者，在模型发布前测它在真实网络攻防里能做到什么、防线在哪里失效。它的评测被 OpenAI 写进 o3、o4-mini 与 GPT-5 的系统卡，也被 Google DeepMind 的 AI 网络攻击能力论文引用；SOLVE 框架被广泛用于评估模型的漏洞发现能力。客户与伙伴包括前沿实验室与英国政府。",
    team="联合创始人 Dan Lahav 与 Omer Nevo；前身为 Pattern Labs",
    source_url="https://www.irregular.com/news/introducing-frontier-ai-security",
    confidence="verified")

add(id="d-2025-0901-douxiang", date="2025-09-01", company="斗象科技", country="中国", region="中国",
    round="战略投资", amount="2 亿元人民币", amount_usd_m=28, valuation="",
    investors=["钟鼎资本（独家）"],
    one_liner="国内网安服务与安全数据平台，加码 AI 安全研发",
    description="斗象科技是国内老牌网络安全服务商，旗下有 FreeBuf（安全媒体）、漏洞盒子（漏洞平台）与网藤风险感知等产品，长期做企业安全服务与安全数据。本轮 2 亿元「桥梁战略轮」由钟鼎资本独家投资，公司明确说资金将加大 AI 安全技术与平台安全智能方向的研发投入，并为后续更大规模融资与 IPO 做准备。",
    team="2014 年成立于上海，CEO 谢忱；累计披露融资约 14 亿元",
    source_url="https://finance.sina.com.cn/roll/2025-09-01/doc-infnyumz9304108.shtml",
    confidence="reported")

# ---------------- 10月 ----------------
add(id="d-2025-1021-keycard", date="2025-10-21", company="Keycard", country="美国", region="美国",
    round="A轮", amount="US$38M（US$8M 种子 + US$30M A 轮）", amount_usd_m=38, valuation="",
    investors=["Andreessen Horowitz（种子共同领投）", "boldstart ventures（种子共同领投）", "Acrew Capital（A 轮领投）", "Mantis VC", "Tapestry Ventures", "Essence Ventures", "Exceptional Capital"],
    one_liner="给 AI agent 发「门卡」：任务级权限、可即时吊销",
    description="Keycard 认为传统 IAM 是为静态、由人点击的世界设计的，管不了会瞬间生灭、跨组织行动的 agent。它的做法是用密码学证明「这个 agent 是谁、替谁做事、是否被授权」，用绑定身份与任务范围的临时令牌取代静态密钥，在运行时按上下文执行策略，一条 API 就能吊销；所有授权与工具调用都进可审计日志。它把 OAuth 2.1、MCP、WIMSE 等标准作为落地基础，并提供开发者 SDK。",
    team="联合创始人 Ian Livingstone（CEO）、Matthew Creager、Jared Hanson；前两人曾任 Snyk 高管，Hanson 曾任 Auth0 首席架构师、创建 Passport.js",
    source_url="https://www.globenewswire.com/news-release/2025/10/21/3170297/0/en/keycard-launches-to-solve-the-ai-agent-identity-and-access-problem-with-38-million-in-funding-from-andreessen-horowitz-boldstart-ventures-and-acrew-capital.html",
    confidence="verified")

add(id="d-2025-1009-zania", date="2025-10-09", company="Zania", country="美国", region="美国",
    round="A轮", amount="US$18M", amount_usd_m=18, valuation="",
    investors=["New Enterprise Associates（领投）", "Anthology Fund（Menlo Ventures 与 Anthropic）", "Palm Drive Capital", "Amazon、Airbnb、PayPal、ByteDance、Reddit、Roblox、PwC 等高管（天使）"],
    one_liner="用 AI agent 做安全治理、风险与合规（GRC）",
    description="Zania 把 GRC 的重复工作交给领域专用 agent：风险评估、证据收集、控制测试与差距分析，原本要几个月的流程压缩到几分钟。它面向的是安全与合规团队的「举证负担」——审计季要交的材料、要跑的控制项，由 agent 按企业内部政策自动完成并留痕。公司称 ARR 增长 10 倍，客户包括 Plaid、Grant Thornton、斯坦福与一家四大会计师事务所。",
    team="未公开",
    source_url="https://theaiinsider.tech/2025/10/09/zania-secures-18m-series-a-led-by-nea-to-reinvent-enterprise-risk-compliance-with-ai-agents/",
    confidence="reported")

add(id="d-2025-1008-arcjet", date="2025-10-08", company="Arcjet", country="美国", region="美国",
    round="A轮", amount="US$8.3M（累计 US$12M）", amount_usd_m=8.3, valuation="",
    investors=["Plural（领投）", "Ott Kaukver（领投）", "Andreessen Horowitz", "Seedcamp", "Jeff Lawson、Feross Aboukhadijeh 等天使"],
    one_liner="代码内嵌的开发者安全层，本地 AI 模型实时判攻击",
    description="Arcjet 把安全做进代码里：SDK 直接嵌进请求处理链路，在应用上下文里判断请求是正常业务还是攻击，防机器人、爬虫、注册垃圾与假账号，延迟在微秒级。它同时发布本地 AI 安全模型，把攻击检测放在请求处理器内部，结合用户行为与业务上下文识别绕过传统 WAF 的手法，数据不出客户环境。公司称已有 500 多个生产应用、1,000 多名开发者使用。",
    team="联合创始人 David Mytton",
    source_url="https://arcjet.com/blog/introducing-arcjets-local-ai-security-model-announcing-series-a-funding",
    confidence="verified")

add(id="d-2025-1022-redcarbon", date="2025-10-22", company="RedCarbon", country="意大利", region="欧洲",
    round="A轮", amount="€3M（约 US$3.3M）", amount_usd_m=3.3, valuation="",
    investors=["Azimut（领投）", "Diapason Prime", "FND XI"],
    one_liner="为安全运营打造「虚拟同事」式 AI agent",
    description="RedCarbon 做的是安全运营里的 AI agent：按不同安全岗位定制「虚拟同事」，原生嵌入人类团队，接手告警分析与处置这类耗时工作，降低分析师负荷。公司把产品定位成与人协作的操作生态，而不是替代人；本轮 300 万欧元用于扩张商业覆盖、提升可扩展性，并计划到 2028 年补齐 16 个关键岗位、任命负责欧洲与中东商业化的新 CEO。",
    team="未公开",
    source_url="https://www.redcarbon.ai/news/2025-10-funding-3m",
    confidence="verified")

add(id="d-2025-1018-agentlisa", date="2025-10-18", company="AgentLISA", country="新加坡", region="其他",
    round="A轮", amount="US$12M（累计）", amount_usd_m=12, valuation="",
    investors=["Redpoint Ventures", "UOB Venture Management", "Signum Capital", "NGC Ventures", "Hash Global", "LongHash Ventures", "M23 Capital", "Kryptos", "Fellows Fund", "ByteTrade Lab", "Summer Ventures", "Woori Ventures"],
    one_liner="多 agent 架构的智能合约安全审计，主打复合型漏洞",
    description="AgentLISA 用多个专职 agent 做智能合约审计：分别负责协议逻辑、经济模型、访问控制与状态管理，各自推理后交叉比对结论，输出带调用链的复现说明，并集成到 IDE 与 CI/CD。它强调能发现传统扫描器与人工审计容易漏掉的「多步骤复合型漏洞」，支持 Solidity 与 Rust、覆盖 14 条以上公链。技术源自南洋理工大学网络安全实验室，由 Web3 安全机构 MetaTrust Labs 商业化。",
    team="技术源自南洋理工大学（NTU）网络安全实验室，由 Web3 安全机构 MetaTrust Labs 开发与商业化",
    source_url="https://www.chaincatcher.com/article/2213498",
    confidence="reported")

add(id="d-2025-1015-wanjing", date="2025-10-15", company="万径安全（四维创智）", country="中国", region="中国",
    round="战略投资", amount="数千万元人民币", amount_usd_m=5, valuation="",
    investors=["深创投（独家）"],
    one_liner="国产安全语言 YAK 与安全大模型 ChatCS，押注 AI+安全基础设施",
    description="万径安全（四维创智）走的是「安全基础设施」路线：自研图灵完备的网络安全领域语言 Yaklang 与 YakVM 虚拟机，把分散的安全能力在编译层统一，并原生支持国密算法；同时推出安全行业大模型 ChatCS（千机），用 RLHF 微调加漏洞知识图谱约束，做领域问答、测试脚本生成与告警日志分析，最新版本约 340 亿参数。本轮数千万元由深创投独家投资，公司称将继续押注「AI+YAK」生态。",
    team="2013 年成立，创始人、董事长司红星；总经理冯玉然",
    source_url="https://www.geiqia.com/baitai/2755.html",
    confidence="reported")

# ---------------- 11月 ----------------
add(id="d-2025-1125-vijil", date="2025-11-25", company="Vijil", country="美国", region="美国",
    round="A轮", amount="US$17M（累计 US$23M）", amount_usd_m=17, valuation="",
    investors=["BrightMind Partners（领投）", "Mayfield", "Gradient"],
    one_liner="AI agent 的信任基础设施：上线前测、运行时护、持续改进",
    description="Vijil 解决的是「agent 进不了生产」的信任问题：企业要证据证明 agent 可靠、安全、合规，才敢放行。平台提供 agent 模板、提示注入与越狱加固、上线前的对抗测试与可靠性评估，再把 agent 部署进机密云里的安全容器，做运行时检测响应与可观测性、合规报告；生产中的真实行为又回流用于持续改进。公司称模块化设计能缩短 time-to-trust。",
    team="2023 年由 AWS 资深人士创立（页面未具名）",
    source_url="https://www.securityweek.com/ai-agent-security-firm-vijil-raises-17-million/",
    confidence="reported")

add(id="d-2025-1103-teleskope", date="2025-11-03", company="Teleskope", country="美国", region="美国",
    round="A轮", amount="US$25M（累计 US$32.2M）", amount_usd_m=25, valuation="",
    investors=["M13（领投）", "Primary Venture Partners", "Lerer Hippeau"],
    one_liner="用小模型做数据分类与自动修复，盯住 AI 时代的数据暴露",
    description="Teleskope 不用一个大模型包打天下，而是用一组针对具体问题微调的小模型（比如在代码文件里识别敏感信息），换取更高的准确率与速度。它能找出敏感数据在 Slack、Google Drive 等系统里的位置，再让 agent 按企业策略直接处置——例如按 PII 规则删除不该留的数据，而不只是给一张清单。公司称 23 家客户、85% 的试点转为付费，同比增长 600%。",
    team="创始人 Elizabeth Nammour（前 Airbnb 安全工程师）",
    source_url="https://fortune.com/2025/11/03/former-airbnb-engineer-raises-25-million-for-ai-security-platform-teleskope/",
    confidence="reported")

add(id="d-2025-1118-nudge", date="2025-11-18", company="Nudge Security", country="美国", region="美国",
    round="A轮", amount="US$22.5M", amount_usd_m=22.5, valuation="",
    investors=["Cerberus Ventures（领投）", "Ballistic Ventures", "Forgepoint Capital", "Squadra Ventures"],
    one_liner="管住员工侧的 SaaS 与 AI 使用，含 MCP 与影子 AI",
    description="Nudge 把「员工边缘」当成安全战场：员工每天在大量 SaaS 与 AI 应用里做决定，硬拦会伤业务，放任又失控。平台第一天就能盘出整个 SaaS 与 AI 足迹，包括应用、集成、人与非人身份、使用行为，并识别 SaaS 内置 AI、agent 与 MCP 服务器带来的新风险；再用浏览器、Slack、Teams 里的「轻推」引导员工做安全选择，而不是一刀切封禁。公司称 ARR 连续两年增长 3 倍、客户近 200 家。",
    team="联合创始人兼 CEO Russell Spitler",
    source_url="https://www.nudgesecurity.com/press/nudge-security-raises-22-5m-series-a-to-secure-workforce-ai-and-saas",
    confidence="verified")

add(id="d-2025-1119-feroot", date="2025-11-19", company="Feroot Security", country="加拿大", region="其他",
    round="A轮", amount="US$14M", amount_usd_m=14, valuation="",
    investors=["True Ventures（领投）", "Industry Ventures", "Preface Ventures", "Y Combinator"],
    one_liner="网站与移动应用的客户端安全合规，扩展 AI agent 能力",
    description="Feroot 做网站、Web 应用与移动应用的客户端安全与合规：看清页面上加载了哪些第三方脚本、数据流向哪里，满足 PCI DSS 4.0 等对客户端脚本的合规要求，并防止表单劫持与数据被第三方脚本偷走。本轮 1,400 万美元用于扩展 AI agent 能力、扩充市场团队与加速产品开发——客户端的「看不见的代码」正是 AI agent 接入后风险放大的地方。",
    team="未公开",
    source_url="https://www.osler.com/en/about-us/representative-work/feroot-security-inc/",
    confidence="verified")

# ---------------- 12月 ----------------
add(id="d-2025-1202-veza", date="2025-12-02", company="Veza（被 ServiceNow 收购）", country="美国", region="美国",
    round="并购", amount="未披露（The Information 报道逾 US$10 亿）", amount_usd_m=1000, valuation="",
    investors=["ServiceNow（收购方，NYSE: NOW）"],
    one_liner="身份安全平台被 ServiceNow 收购，补齐 agent 身份治理",
    description="ServiceNow 宣布收购 Veza，把它的 Access Graph 接到自己的 AI Control Tower 与 agentic 工作流上：企业要管的不只是人和机器，还有正在替人做事的 AI agent，得知道每个 agent 能访问什么、动作是否越权。Veza 带来下一代 IGA（访问复核、权限申请、访问枢纽）与非人身份、数据系统访问等能力，官方未披露金额，The Information 报道超过 10 亿美元；交易在 2026 年 3 月完成。",
    team="联合创始人兼 CEO Tarun Thakur；2020 年成立，约 150 家企业客户、230 名员工",
    source_url="https://newsroom.servicenow.com/press-releases/details/2025/ServiceNow-to-Expand-Security-Portfolio-With-Acquisition-of-Vezas-Leading-AI-native-Identity-Security-Platform/",
    confidence="verified")

add(id="d-2025-1204-7ai", date="2025-12-04", company="7AI", country="美国", region="美国",
    round="A轮", amount="US$130M（累计 US$166M）", amount_usd_m=130, valuation="US$700M",
    investors=["Index Ventures（领投）", "Blackstone Innovations Investments", "Greylock", "CRV", "Spark"],
    one_liner="史上最大网络安全 A 轮，用 agent 群做安全运营",
    description="7AI 距结束隐身仅十个月就拿到 1.3 亿美元 A 轮，公司称这是网络安全史上最大的 A 轮，估值约 7 亿美元。它的 agent 群在十个月里处理了 250 万条以上告警、完成 65 万次以上调查，把调查时间从小时级压到分钟级，并在生产环境消掉 95–99% 的误报；客户包括财富 500 强与 DXC（八周内部署了其称为全球最大的代理式安全运营）。资金用于扩张 AI 安全工程与渠道团队。",
    team="2024 年由 Cybereason 创始人 Lior Div（CEO）与 Yonatan Striem-Amit 创立",
    source_url="https://blog.7ai.com/citing-the-agentic-security-inflection-point-7ai-raises-largest-cybersecurity-a-round-in-history-to-bring-ai-security-agents-to-enterprises",
    confidence="verified")

add(id="d-2025-1209-saviynt", date="2025-12-09", company="Saviynt", country="美国", region="美国",
    round="B轮", amount="US$700M", amount_usd_m=700, valuation="约 US$3B",
    investors=["KKR（领投）", "Sixth Street Growth", "TenEleven", "Carrick Capital Partners"],
    one_liner="身份安全平台 7 亿美元成长轮，主打 AI agent 身份治理",
    description="Saviynt 把身份治理（IGA）、特权访问管理、应用访问治理、身份安全态势与访问网关收进一个平台，覆盖人、非人与 AI agent 三类身份。这轮 7 亿美元成长股权由 KKR 领投，估值约 30 亿美元，公司把叙事放在「身份管理是企业在规模化部署 AI 时的地基」：当 copilot、agent 与 MCP 服务器大量出现，权限必须持续可查、可收敛。",
    team="未公开",
    source_url="https://saviynt.com/press-release/saviynt-raises-700m-in-kkr-led-round-to-establish-identity-security-as-the-foundation-for-the-ai-era",
    confidence="verified")

add(id="d-2025-1215-diling", date="2025-12-15", company="缔零科技", country="中国", region="中国",
    round="天使", amount="数千万元人民币", amount_usd_m=5, valuation="",
    investors=["中南创投", "凯风创投", "普朗克创投（联合投资）"],
    one_liner="AIGC 内容安全的「认知防御」，做多模态风险识别",
    description="缔零科技做 AI 内容安全，但把问题从「内容合规」往「认知影响」推：不只判断文本、图像、音视频是否违规，还要识别是否隐含诱导诈骗、偏见歧视与认知误导。核心产品「缔零法则」用自研 Cordon 架构做文本全域风险审查，公司称可把审核成本降 60%、效率提 50 倍、风险识别准确率 99.98%，支持 350 个以上风险标签分级处置，客户为头部内容平台。",
    team="CEO 谭奕朗；公司在武汉光谷，种子轮由光谷创业咖啡参与",
    source_url="https://www.stdaily.com/web/gdxw/2025-12/15/content_447271.html",
    confidence="verified")


add(id="d-2025-1001-modeio", date="2025-10-01", company="Mode IO", country="中国", region="中国",
    round="种子", amount="未披露（种子轮）", amount_usd_m=0, valuation="",
    investors=["未披露"],
    one_liner="港科大团队的 AI 安全与合规模型，做企业 AI 治理",
    description="Mode IO 由香港科技大学团队创办，做面向企业 AI 工作流的数据与模型安全合规：自研合规数据、安全与合规模型、公开基准评测与全栈部署，强调「语境感知」而非关键词拦截。其自研 GSPR 模型约 80 亿参数，公司称在 AgentDojo、HarmBench、InjectAgent 等公开评测中安全合规表现优于通用大模型，延迟更低、更适合私有化。团队 2025 年 9 月成立公司、10 月完成种子轮，入选 WAIC 2025 首批签约。",
    team="首席科学家 Yangqiu Song（港科大计算机系副教授，NLP 与可信 AI 方向）；团队有大模型安全与隐私顶会论文积累",
    source_url="https://www.modeio.ai/zh/about",
    confidence="verified")

D.sort(key=lambda x: (x["date"], x["id"]), reverse=True)
json.dump(D, open("research/ai-security-2025-deals.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(D))
