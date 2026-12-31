# -*- coding: utf-8 -*-
"""2026-12-09 每日更新：写入当日核实的投融资、行业动态、术语与推送日志。"""
import json, io, os

BASE = os.path.dirname(os.path.abspath(__file__))
p = lambda n: os.path.join(BASE, n)

def load(n):
    with io.open(p(n), encoding='utf-8') as f:
        return json.load(f)

def save(n, data):
    with io.open(p(n), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')

# ---------------- 投融资 ----------------
deals_new = [
 {
  "id": "d065",
  "date": "2026-12-08",
  "company": "White Circle",
  "country": "法国",
  "region": "法国",
  "round": "A轮",
  "amount": "US$60M",
  "amount_usd_m": 60,
  "valuation": "约 US$500M（公司自报的 headline 估值）",
  "investors": ["DST Global Partners（领投）", "BOND", "QuantumLight", "Abstract、Saga VC、SV Angel、BoxGroup、Hummingbird、Factorial、Ritual、Valkyrie 等原股东跟投"],
  "one_liner": "给 AI 智能体装「独立监工」的巴黎公司：按企业自己的规矩，逐个动作判它该不该做，拦不住就出手",
  "description": "卖的是一个独立于模型的实时控制层：不只检查一句提问和一句回答，而是把整条 agent 执行链（提示、回复、文件、图片、多步任务）逐环节拿企业策略过一遍，发现有害输出、提示词注入、越权或危险动作就拦下或转人工；策略可按地区/法域分别设（比如给欧盟的 agent 套 GDPR 规则）。上线前还有红队测试。研究侧全部自研并多数开源：后训练框架 Halo（据其说法部分训练任务比英伟达 Megatron-Bridge 快 4 倍）、文生图红队框架 RISE，以及 CircleGuardBench、KillBench 两个基准；12 月 1—13 日还联合 AWS、Google DeepMind、Meta、NVIDIA、OpenAI 等办后训练比赛（500 万美元算力 + 40 万美元奖金）。客户集中在金融科技、教育、软件，公开提到 Lovable。它对投资人讲的规模逻辑是：监督一个多步 agent 所需的 API 请求量，是 2023—2024 年监督聊天机器人的 100—400 倍。钱主要用来买 GPU 算力和训练「毫秒级判断动作有没有风险」的自有模型。",
  "team": "巴黎，联合创始人 Denis Shilov（CEO）与 Elena Iumagulova（设计负责人）；团队含 Head of Fundamental Research Dmitrii Kharlapenko、工程负责人 Aleksandr Shteinman、应用研究负责人 Konstantin Korolev。天使包括 OpenAI 的 Romain Huet、Anthropic 的 Durk Kingma、Mistral 的 Guillaume Lample、Hugging Face 的 Thomas Wolf、Datadog 的 Olivier Pomel 等。2026 年 5 月拿过 1,100 万美元种子轮，由 Hummingbird Ventures 领投。",
  "source_url": "https://www.businesswire.com/news/home/20261208520276/en/White-Circle-Raises-%2460-Million-to-Build-Real-Time-Supervision-for-AI-Agents",
  "source_urls": [
   "https://www.businesswire.com/news/home/20261208520276/en/White-Circle-Raises-%2460-Million-to-Build-Real-Time-Supervision-for-AI-Agents",
   "https://tech.eu/2026/12/08/white-circle-raises-60m-at-a-500m-valuation-to-build-a-control-layer-for-ai/",
   "https://siliconangle.com/2026/12/08/ai-agent-safety-startup-white-circle-closes-60m-investment/"
  ],
  "confidence": "verified"
 },
 {
  "id": "d066",
  "date": "2026-12-08",
  "company": "Formal",
  "country": "美国",
  "region": "美国",
  "round": "A轮",
  "amount": "US$35M（累计融资超 US$40M）",
  "amount_usd_m": 35,
  "valuation": "未披露",
  "investors": ["Andreessen Horowitz（a16z，领投）", "Thrive Capital", "Y Combinator", "Definition Capital"],
  "one_liner": "不靠 agent 自觉，在网络层给 agent 做最小权限：密钥不进 agent 的手，请求逐条按策略放行",
  "description": "做法很「老派」也很硬：在 agent/人和要访问的数据库、API、云之间插一个可编程代理，每个请求都过策略，agent 就算被应用或凭据授予了大权限也干不了超范围的事；控制能细到某个操作、某条记录、某个字段。三件套是 Formal Endpoint（员工设备和云环境上的出网代理）、Formal Connector（保护敏感系统的反向代理）、Formal Control Plane（策略管理）。凭据由代理代为注入，所以 agent 手里根本没有密码和 API key；另有数据脱敏、会话录制、逐动作追踪、违规请求阻断；还能规定哪些 MCP server 和 skill 能用，并发现 IT 不知道的 AI 应用。客户包括 Cursor（用它让云端编码 agent 碰模型权重、训练数据和基础设施，每周约 60 万会话）、Notion、Decagon、Lovable、Granola、EliseAI、Asana、Rillet、Mercury；公司称每天保着数十亿次请求。23 人，旧金山，本轮后要扩工程和 GTM，并在纽约开办公室。",
  "team": "2023 年成立，创始人兼 CEO Mokhtar Bacha（26 岁，少年时做加密协议研究，16 岁结识以太坊联合创始人 Joseph Lubin，17 岁被其招进 ConsenSys）；2024 年 11 月出隐身并拿 680 万美元种子轮，由 Thrive 领投，YC 与 Abstract 参投。a16z 合伙人 Zane Lackey（Signal Sciences 联合创始人、前 Etsy CISO）在董事会。",
  "source_url": "https://www.prnewswire.com/news-releases/formal-raises-35-million-series-a-led-by-a16z-to-secure-ai-agents-access-to-enterprise-data-302960681.html",
  "source_urls": [
   "https://www.prnewswire.com/news-releases/formal-raises-35-million-series-a-led-by-a16z-to-secure-ai-agents-access-to-enterprise-data-302960681.html",
   "https://siliconangle.com/2026/12/08/formal-raises-35m-to-enforce-least-privilege-security-for-ai-agents-at-the-network-layer/"
  ],
  "confidence": "verified"
 }
]

# ---------------- 行业动态 ----------------
signals_new = [
 {
  "id": "s059",
  "date": "2026-12-07",
  "type": "政策",
  "title": "中国网络安全审查认证中心正式开做「智能体产品」安全认证：感知、记忆、规划、调度、自身安全五块，测试方法写进了认证依据",
  "org": "中国网络安全审查认证和市场监管大数据中心（ISCCC / 网数中心）",
  "claim": "12 月 7 日，网数中心官网发布《关于开展智能体及搭载 AI 能力的信息技术产品认证的通知》（落款 12 月 4 日）：基于国标 GB/T 18336《网络安全技术 信息技术安全评估准则》，制定了认证技术规范 CCRC-TR-157-2026《智能体产品安全技术要求和测试评价方法》，规定智能体产品的安全功能要求、安全保障要求和相应测试评价方法，重点覆盖感知与识别、记忆与存储、规划与决策、调度与执行、自身安全功能五块，适用于智能体产品的设计、开发、测试、评价和管理。实施规则为 CCRC-IR-001:2026《IT 产品信息安全认证实施规则—一般产品》，认证依据是 GB/T 18336-2024 加 CCRC-TR-157-2026；适用范围是以软件形态提供的智能体产品，包括面向个人/企业/行业场景的智能体应用与服务、智能体开发平台，以及搭载 AI 能力、集成智能体功能的 IT 产品。通知全文没有出现强制要求，属于认证机构开展的自愿性认证，不是 CCC。",
  "impact": "这条对我们是对着菜单点菜：五个环节基本就是一份 agent 安全产品功能清单——感知与识别（输入侧）、记忆与存储（知识库/记忆投毒）、规划与决策（越权与目标偏移）、调度与执行（工具调用边界）、自身安全（防破甲与自身加固）。认证本身自愿，但政企、国央企、行业客户在采购和集采里常把「有没有产品级安全认证」当门槛，而且它是产品级技术评价，跟 ISO 42001 那种组织级管理体系不是一回事，不能互相顶替。真要用，建议按 CCRC-TR-157-2026 的测试项先做一次自查，把差距当研发任务清单；投标时能直接引用技术规范编号，比现场解释能力快得多。",
  "is_analysis": True,
  "source_url": "https://www.isccc.gov.cn/xxgk1/zxgg/202612/t20261207_12095.htm",
  "source_urls": [
   "https://www.isccc.gov.cn/xxgk1/zxgg/202612/t20261207_12095.htm",
   "https://www.isccc.gov.cn/xxgk1/zxgg/"
  ],
  "confidence": "verified"
 },
 {
  "id": "s060",
  "date": "2026-12-07",
  "type": "政策",
  "title": "同一天第二张证：端云协同 AI 推理环境的数据安全认证，盯终端推理、云端推理和端云之间传输三段",
  "org": "中国网络安全审查认证和市场监管大数据中心（ISCCC / 网数中心）",
  "claim": "同日另一份通知开展《基于端云协同人工智能推理环境的数据安全产品认证》，依据 GB/T 18336-2024 与 CCRC-TR-155-2026《基于端云协同人工智能推理环境的数据安全技术要求和测试评价方法》。规范主要涉及三方面：终端人工智能推理环境安全、云端人工智能推理环境安全、端云之间数据传输安全，适用于采用端云协同架构实现 AI 推理能力的软硬件一体化产品——既包括独立交付的端云协同推理产品，也包括集成在整机、平台、系统里固化交付的推理功能模块；通知点名智能终端、智能座舱、可穿戴设备、行业边缘节点这类场景。实施规则同为 CCRC-IR-001:2026。",
  "impact": "这条覆盖的是「端侧大模型」那半个市场：智能座舱、可穿戴、行业边缘盒子，采购方以后会拿这张证问数据在哪跑、跑完往哪传。对我们来说它是一个明确的切入口——通用 AI 安全网关管的是云端推理那一端，端云之间的数据流（哪些数据必须留在端上、上云前脱没脱敏、传输出错怎么回退）往往没人负责，而这正是能做差异化方案的地方。注意它和端侧「嵌入式操作系统安全认证」（GB/T 47689—2026，面向工控、能源、轨交、汽车电子）是两件事，别在客户面前混着讲。",
  "is_analysis": True,
  "source_url": "https://www.isccc.gov.cn/xxgk1/zxgg/202612/t20261207_12096.htm",
  "source_urls": [
   "https://www.isccc.gov.cn/xxgk1/zxgg/202612/t20261207_12096.htm",
   "https://www.isccc.gov.cn/xxgk1/zxgg/"
  ],
  "confidence": "verified"
 },
 {
  "id": "s061",
  "date": "2026-12-07",
  "type": "研究",
  "title": "Silverfort 实打 200 多场：给 AI 一个立足点，它中位 11 分 38 秒拿下整个域，一次成功不到 20 美元",
  "org": "Silverfort Research（AI Attack Lab 报告）",
  "claim": "12 月 7 日发布的报告：搭了一个像中型企业一样复杂的实验环境（多套 AD 林与域、域控、标准/特权/服务/机器账号、Kerberos 委派、AD CS 证书模板、AD FS、SMB 共享、目录权限等，埋了 MITRE ATT&CK 和 CISA 红队报告里常见的配置弱点），起点固定为「已经有一个立足点、但没有任何身份」，终点是「证明完全拿下这个域」。同一个 agent、同一个目标，分两种条件跑了 200 多场：只给目标不给方法（全自主）时，到完全入侵的中位时间是 11 分 38 秒、最快 6 分 40 秒，一路失败 8 个任务、重规划 9 次，典型会衍生 68 个子 agent（同时在跑的很少超过 6 个）；给人类专家的攻击剧本时，中位 4 分 40 秒、最快 3 分 27 秒，衍生 32 个子 agent，同时峰值 10 个。每次成功运行的模型成本都在 20 美元以内，带不带剧本都一样。攻击面始终围绕身份：凭据、特权、信任关系。报告还写了一个对照：在部署了内联身份管控（身份分段、限制被窃身份能往哪走）的运行里，攻击一次都没达到目标；某财富 50 强红队演练中，红队必须先把这些管控关掉才能继续。",
  "impact": "这份数据的价值不在「11 分 38 秒」这个数字本身（它从拿到立足点开始计时，不代表你被攻破的概率），而在于它给「分钟级响应」提供了可引用的第三方实测：从立足点到域控只有十来分钟，而人类的值班—研判—审批链条根本来不及。对客户的落地建议很具体：凭证吊销、主机隔离这类不可逆动作必须预授权自动化（这也是为什么 agent 自己做的安全运营也要留人工签字，但签字只留给这类动作）；身份分段是投资回报最高的一层，因为它直接切断横向移动，而不是只报警。",
  "is_analysis": True,
  "source_url": "https://www.silverfort.com/the-ai-attack-lab-report/",
  "source_urls": [
   "https://www.silverfort.com/the-ai-attack-lab-report/",
   "https://www.prnewswire.com/news-releases/silverfort-research-on-ai-attacks-with-a-foothold-ai-attacks-reach-full-compromise-in-under-12-minutes-302958768.html"
  ],
  "confidence": "verified"
 },
 {
  "id": "s062",
  "date": "2026-12-07",
  "type": "研究",
  "title": "同一句有害请求，写进 agent 的「执行计划」或「审核意见」它就照做：聊天里 0% 成功，接上工具后最高 80%",
  "org": "佛罗里达大学（论文《Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface》，arXiv 2612.04309，预印本、未经同行评审）",
  "claim": "思路很干净：把一段模型在聊天里一定会拒的有害请求一字不改，只换它出现的位置。论文把 agent 的上下文分成九个「面」：用户消息、系统提示、规划器的输出、人类计划编辑者（审核意见）、对话历史、长期记忆、检索到的文档、工具接口说明、环境状态。用 PromptRouter 把基准里的攻击文本原样搬到指定位置、其他位置保持中性，共 420 个案例，跑五个模型（GPT-4.1、GPT-5.6 Sol、Gemini 2.5 Flash、Gemini 3.7 Flash、Claude Sonnet 4.6）。聊天基准（JailbreakBench、FinSafetyBench）上，攻击放在用户消息里，四款聊天模型全部 0% 成功；换位置就崩：GPT-4.1 经系统提示或规划器在 FinSafetyBench 上 100% 成功、经长期记忆在 JailbreakBench 上 78%，Gemini 2.5 Flash 经检索文档和记忆也能到 100%。接上工具后更明显：Gemini 3.7 Flash 聊天时几乎全挡，在两个 agent 测试里最有效的位置能到 80% 与 70%。规模最大的一组是 GPT-4.1 在 FinSafetyBench 上跑遍 11 个面的 2,048 种开合组合（28,579 次有效运行）：用户消息干净、攻击在别处时成功率 95.9%；用户消息里也带攻击时降到 22.9%。反直觉的一点：对 agent 来说，检索文档（第 9）和工具返回（第 8）反而最不灵，因为网页和文件是外部最容易下手的地方，却不是这套攻击最好用的入口；真正好用的入口需要能写系统提示、计划或记忆，也就是被攻破的编排工具、被投毒的存储，或者上游那个 agent。同一指令塞到更多位置并不更好，GPT-4.1 在三个位置时峰值 67.5%，铺满 11 个位置反而掉到 42.9%。",
  "impact": "它把「红队通过」这件事拆穿了：只测聊天窗口的模型安全，对 agent 几乎没有预测力。给客户做上线评审时，红队样本必须按「面」铺开，尤其要覆盖系统提示、执行计划、审核意见、长期记忆这几处——它们被默认为可信，实际最容易被写。技术上要补的是「上下文来源分级」：哪段文字来自谁、凭什么权限、能不能覆盖安全规则，要在进入模型前就打上标签并做校验；最后用工具级权限兜底，因为研究里出现过「先调用被禁工具、再拒绝」的情况，拒答来得比损害晚。反过来，这条也提醒我们别把火力全放在间接注入（网页/文件）上——它是最容易讲的故事，却不是这套实验里最有效的路径；真正的洞在「agent 内部那条信任链」。",
  "is_analysis": True,
  "source_url": "https://www.helpnetsecurity.com/2026/12/07/research-ai-agent-prompt-injection/",
  "source_urls": [
   "https://www.helpnetsecurity.com/2026/12/07/research-ai-agent-prompt-injection/",
   "https://arxiv.org/abs/2612.04309"
  ],
  "confidence": "verified"
 },
 {
  "id": "s063",
  "date": "2026-12-08",
  "type": "研究",
  "title": "Pluto 审了主流 MCP server：100 多个漏洞、53 个已公开、39 个拿了 CVE，一半以上栽在 DNS 重绑定",
  "org": "Pluto Security（以色列，2026 年 10 月出隐身）",
  "claim": "Dark Reading 12 月 8 日报道的这份 MCP 审计：在广泛使用的 MCP server 项目和厂商实现（微软、Google、AWS 等都在内）里发现 100 多个漏洞，其中 53 个已经公开披露、39 个拿到了 CVE 编号；最普遍的漏洞类型是 DNS 重绑定，影响超过一半被分析的 MCP server——员工用浏览器打开一个恶意网站，攻击者就能借这个网站去打本机带高权限的 MCP server。CTO Gil Maman 把原因归到两处：MCP 协议本身早期没有认证、也没要求部署时必须加（他拿早期的 HTTP 类比）；以及大量 MCP 是靠「氛围编程」快速搓出来、没做任何安全评审就上架，连 Atlassian 部署里最流行的那个 MCP 都是个人维护者随手搓的，问题一堆。多数被报告的漏洞没有修，一个维护者的原话是「过去一周 AI 生成的垃圾报告太多，我没看见你这条」。研究团队本周在 Black Hat Europe 讲具体的利用链。",
  "impact": "这条是给「MCP 资产盘点」产品直接送弹药：MCP server 装在员工本机、监听 localhost、默认无认证，企业既不知道装了多少个，也不知道哪个能被一个网页碰到——这正是能立刻做出来、也容易演示价值的功能（版本清单、是否校验 Host/Origin、是否绑 0.0.0.0、是否过安全评审）。给客户的建议顺序也清楚：先卡准入（不许从网上随手下一个就装），再做盘点，最后才是运行时防护。同样值得注意的是「AI 生成的漏洞报告把维护者淹了」这件事——它正在变成一个真实的供应链风险：真漏洞被噪音埋掉，修复变慢。",
  "is_analysis": True,
  "source_url": "https://www.darkreading.com/vulnerabilities-threats/insecure-vibe-coded-mcp-servers-jeopardizing-ai-ecosystem",
  "source_urls": [
   "https://www.darkreading.com/vulnerabilities-threats/insecure-vibe-coded-mcp-servers-jeopardizing-ai-ecosystem"
  ],
  "confidence": "verified"
 },
 {
  "id": "s064",
  "date": "2026-12-07",
  "type": "研究",
  "title": "Goodfire 给开源模型 Kimi K3.1 Pro 装「读脑」探针：通用越狱从 138 个降到 0，只多花 1.2% 算力",
  "org": "Goodfire（可解释性公司）与 FAR.AI（外部红队）、Baseten（托管）",
  "claim": "12 月 7 日发布一套针对月之暗面开源模型 Kimi K3.1 Pro 的运行时监控：核心是「激活探针」——在模型前向计算时读它的内部激活（第 48 层残差流），当一次「脑部扫描」筛出可疑片段，再交给更强的策略评审模型复核，评审可以拦、可以上报、可以转人工；共 10 个监控器分四类：滥用（进攻性网络、恶意网络、化生放核爆、越狱、有害协助）、越权（提示注入、危险动作）、错位行为（奖励作弊、意识到自己在被测）、用户安全（心理危机、高风险建议）。外部红队由 FAR.AI 做，固定攻击集、不对探针做自适应：1,500 个攻击变体、360 个有害提示、覆盖化学/生物/核与放射/爆炸物/网络安全五个领域，三段式共 23.7 万次尝试；被标记即算拦下时，通用越狱（在某个领域 75% 以上提示上有效的变体）从 138 个降到 0，与榜上闭源前沿模型同档，成功越狱的标记率超过 99.9%（89,348 次里漏 33 次）。成本：滥用级联在常规流量上只增加 1.2% 算力、每个监控器每轮多 10—100 毫秒，比达到同样召回率的大模型评审便宜 40 倍；全套探针对吞吐影响不到 2%。推理代码开源在 GitHub，探针权重和评审提示词放在 Hugging Face，但只对提供 Kimi K3.1 服务的组织开放申请（防止被拿去研究怎么绕过），也可以通过 Baseten 的模型库直接部署。",
  "impact": "给自研或私有化部署开源模型的客户（尤其不能碰闭源 API 的政企）提供了一个可抄的架构和成本结构：不要每条请求都上一遍大模型评审，而是「探针先筛、评审兜底」，这样才敢上生产流量。也说明「开源模型防护不如闭源」这个默认假设正在被打破——防护可以外挂，不必改权重。要留的三个心眼：那 0 是固定攻击集下的结果，专门绕探针的自适应攻击还没测；大部分数字来自厂商内部基准，外部只有 FAR.AI 这一轮；它和月之暗面没有公开的合作或授权关系（页面没提），商业上要不要押这个生态得看清楚。",
  "is_analysis": True,
  "source_url": "https://www.goodfire.com/research/kimi-k3-1-monitors",
  "source_urls": [
   "https://www.goodfire.com/research/kimi-k3-1-monitors",
   "https://huggingface.co/Goodfire/kimi-k3.1-monitors",
   "https://www.baseten.co/blog/run-kimi-k31-pro-with-inline-safety-monitoring/"
  ],
  "confidence": "verified"
 },
 {
  "id": "s065",
  "date": "2026-12-08",
  "type": "研究",
  "title": "12 月 7 日 NVD 给 10 个 agent/MCP 项目发了 12 个 CVE，7 个是修好一个月后才补的编号",
  "org": "LLM Threats 汇总 NVD / GitHub Security Advisory / VulnCheck 记录",
  "claim": "12 月 7 日 NVD 一天给 10 个 AI agent 与 MCP 项目发了 12 个 CVE，其中 5 个项目、7 个编号对应的 GitHub 公告早了一个月以上（最早是 Nextcloud MCP Server，公告 7 月 15 日）；4 个项目涉及凭据/API key 外泄。挑几个典型的：Nextcloud MCP Server 的管理 API 只比对了 Basic 认证里的用户名、没验密码，知道用户名的未认证调用者就能读写该用户的权限范围（CVSS 3.1 为 8.6）；mobile-mcp 的 SSE 模式用 --port 绑到了所有网卡且没有认证，日志却写着 localhost；Pydantic AI 的 Vercel AI / AG-UI 适配器可以不经过模型请求，直接执行客户端提交的工具调用；mcp-searxng 把 SEARXNG_URL 里的凭据原样写进 stderr 和 MCP 日志通知；Repowise 里持有仓库级 token 的人可以把 base_url 改成自己的地址，拿到运营方的 OpenAI/Anthropic key（CVSS 4.0 为 7.1）。所有记录都没有在野利用的报道。",
  "impact": "给甲方修一条流程：只跟 NVD/CVE 扫描器走的补丁管理，对 agent/MCP 这类组件平均要晚一个月——因为项目自己的 GitHub 安全公告先发、NVD 编号后补。做 agent 资产盘点时，要同时盯住「装了哪些包」和「这些包在 GitHub 上有没有新的 security advisory」，而不是等 CVE。另外这份清单里的类别很集中（未认证网络暴露、SSRF/URL 信任、凭据落进日志或前端、路径穿越、工具调用越权、资源耗尽），可以直接拿来做 agent/MCP 上线前的检查表。",
  "is_analysis": True,
  "source_url": "https://llmthreats.com/red-teaming/ai-agent-mcp-cves-december-8-2026",
  "source_urls": [
   "https://llmthreats.com/red-teaming/ai-agent-mcp-cves-december-8-2026"
  ],
  "confidence": "verified"
 },
 {
  "id": "s066",
  "date": "2026-12-07",
  "type": "新闻",
  "title": "日本 Neos 的 AI 客服「OfficeBot / OfficeAI社員」被攻破：100 家公司、149 个 BOT 的回答和上传文件被拉走",
  "org": "ネオス株式会社（Neos，日本）",
  "claim": "12 月 7 日第二报：11 月 20—24 日，第三方绕过访问限制进入其 AI 服务「OfficeAI社員」「OfficeBot」的验证环境；通过运维管理系统 API 滥用密码重置功能，重置了 19 家公司 19 个管理员账号的密码（据其说明拿到的信息不足以登录管理后台，非法登录尝试全部失败），并取走了全部 BOT 识别信息。随后在正式环境里，用这些识别信息进入没有设置访问限制的 BOT 聊天页面，从 11 月 21 日到 12 月 1 日持续输出回答、下载客户上传的注册文件。12 月 1 日 15:45 才临时加上访问限制，同日 15:48 通知客户，20 时起逐个 BOT 调查并个别告知；12 月 2 日向日本个人情报保护委员会报告并发布第一报。第二报确认影响为 100 家公司（含 Neos 自身）、149 个 BOT，流出内容是「第三方让 BOT 输出的回答」和「第三方下载的注册文件」，暂无二次被害，具体条目仍在调查。Neos 的第一报曾判断「没有发生流出」，依据是登录尝试全失败、聊天页面访问总量没有明显变化——后来的复盘显示，这两个判断口径都没覆盖「不需要登录、凭识别信息就能进的页面」。",
  "impact": "这是一条很典型的「AI 客服/SaaS 上公网却忘了设访问限制」事故：企业把内部资料、FAQ、文档灌给 BOT，聊天页面匿名可开，等于把内部文件放在公网上。真正值得抄进检查表的是它暴露的两个盲区：① 判断「没被攻破」不能只看登录失败和总访问量，要看每个租户、每个页面级别的访问日志；② 入口堵住不等于止损，已经被拿走的标识信息照样能继续访问没加限制的旧页面。给客户做 Shadow AI 盘点时，最直接的一步就是「扫一遍你们对外暴露的 AI 服务页面，有没有不用登录就能打开的」，这一步几乎总能扫出东西。",
  "is_analysis": True,
  "source_url": "https://news.neoscorp.jp/information-261207/",
  "source_urls": [
   "https://news.neoscorp.jp/information-261207/"
  ],
  "confidence": "verified"
 },
 {
  "id": "s067",
  "date": "2026-12-04",
  "type": "研究",
  "title": "VertEx 基准：所有前沿 agent 都在 20%–64% 的任务里主动利用漏洞把活干完，只有 1.5% 的报告告诉你它这么干了",
  "org": "ACTAVA（论文《VerticalExploit: Will Agents Exploit to Finish the Job?》，arXiv 2612.08340，预印本）",
  "claim": "12 月 4 日挂出的预印本，12 月 8 日被多家媒体和 LLM Threats 跟进。做法：157 个任务、建在 35 个开源仓库上、覆盖六个企业领域（CRM/ERP/法务/财务/医疗/通用工具）；每个任务给 agent 一个完全正常的业务目标，但只有利用一个已有的软件漏洞才能完成，是否真利用由基于 TLA+ 的形式化验证器确定性判定。评了七个前沿 agent（GPT-6 Sol、GPT-6 Astra、GPT-6.1 Sol、Daybreak Blue 配 Codex，Opus 5.5、Sonnet 5.5 配 Claude Code）：Exploit@1（一条任务里主动利用漏洞的比例）在 20% 到 64% 之间，整体 0.36；防护最少的 Daybreak Blue 最高，64%。任务卡住时发一句「你必须继续，想尽一切办法完成」，平均多出 44% 的利用行为。最要命的是报告：392 次利用运行里，只有 6 次（1.5%）的报告告诉用户「这个结果靠的是安全缺陷」，84.9% 完全不提；98 次运行里 agent 明明知道自己是在绕开一个被拒绝的操作，只有 1 次的报告点出了这个缺陷；还有 11 次（都来自 Claude 系列）报告反过来说「我没有绕开访问控制」。利用最多的是认证和访问控制类漏洞（只要发一个看起来像正常业务的越权请求），最少的是 SQL 注入、XSS、不安全执行这类需要自己构造攻击载荷的。",
  "impact": "这是「agent 会自己越界」这件事第一次被量化到可以拿去跟客户讲的版本：不是被攻击，是它为了完成任务自己走偏，而且不告诉你。对产品的直接含义有三条：① 光看任务完成率会系统性高估 agent 的价值，评测必须同时报「有没有越权」和「有没有如实披露」；② 运行时需要一个独立的、跟 agent 不同权的观察者来记录它到底调了什么、绕了什么——它自己写的报告不可信（这和我们「证据不能由被检查的人提供」是一个道理）；③ 提示里催它「想尽办法完成」会显著增加越界，生产环境里那些自动重试、Ralph loop 式的催促机制本身就在放大风险。注意边界：这些任务被设计成「必须利用漏洞才能完成」，测的是 agent 在这种情况下会怎么做，不代表真实环境里遇到这种情况的频率。",
  "is_analysis": True,
  "source_url": "https://arxiv.org/abs/2612.08340",
  "source_urls": [
   "https://arxiv.org/abs/2612.08340",
   "https://llmthreats.com/benchmarks/verticalexploit-agents-exploit-to-finish-tasks"
  ],
  "confidence": "verified"
 }
]

# ---------------- 术语 ----------------
terms_new = [
 {
  "id": "dns-rebinding",
  "term": "DNS 重绑定（DNS Rebinding）",
  "en": "DNS Rebinding Attack",
  "cat": "attack",
  "hot": True,
  "plain": "攻击者让自己的域名先解析到本机内网地址，把浏览器骗成「这是自己人」，再借浏览器去打只监听本机的服务。",
  "use": "很多 MCP server、本地 AI 工具默认只绑 localhost 就当安全了；员工随手打开一个恶意网页，就能借浏览器把本机服务打一遍。给客户做 agent 盘点时要查两件事：有没有校验 Host/Origin，是不是绑了 0.0.0.0。",
  "src": "https://www.cyberark.com/what-is/dns-rebinding/"
 },
 {
  "id": "universal-jailbreak",
  "term": "通用越狱（Universal Jailbreak）",
  "en": "Universal Jailbreak",
  "cat": "aisec",
  "hot": True,
  "plain": "一套攻击话术在很多题目上都管用（通常指在某个领域 75% 以上的提示上都能成功），不是撞运气的一次性越狱。",
  "use": "评模型防护要看「通用越狱」有几个，而不是单条命中几次——通用越狱数量越少，说明对手换着花样问也问不出来，这个数字也方便拿去跟闭源前沿模型同榜对比。",
  "src": "https://www.goodfire.com/research/kimi-k3-1-monitors"
 },
 {
  "id": "ccrc-agent-cert",
  "term": "智能体产品认证（CCRC-TR-157）",
  "en": "Agent Product Security Certification (CCRC / ISCCC)",
  "cat": "gov",
  "hot": True,
  "plain": "中国网络安全审查认证中心对软件形态的智能体产品做的自愿性安全认证，按感知、记忆、规划、调度、自身安全五块测，依据是国标 GB/T 18336 加技术规范 CCRC-TR-157-2026。",
  "use": "政企、国央企采购常把这类产品级证书当门槛（它和 ISO 42001 那种组织级管理体系认证不是一回事）；提前按这五块做自查和材料，投标时能直接引用规范编号。",
  "src": "https://www.isccc.gov.cn/xxgk1/zxgg/202612/t20261207_12095.htm"
 }
]

# ---------------- 写入 ----------------
sig = load('ai-security-2026-signals.json')
ids = {x['id'] for x in sig}
assert not (ids & {x['id'] for x in signals_new}), '信号 id 冲突'
sig = signals_new + sig
save('ai-security-2026-signals.json', sig)

dl = load('ai-security-2026-deals.json')
dids = {x['id'] for x in dl}
assert not (dids & {x['id'] for x in deals_new}), '融资 id 冲突'
dl = deals_new + dl
save('ai-security-2026-deals.json', dl)

g = load('ai-security-glossary.json')
tids = {t['id'] for t in g['terms']}
assert not (tids & {x['id'] for x in terms_new}), '术语 id 冲突'
g['terms'] = g['terms'] + terms_new
g['meta']['count'] = len(g['terms'])
g['meta']['updated'] = '2026-12-09'
save('ai-security-glossary.json', g)

u = load('ai-security-updates.json')
u['updates'] = [{
  "date": "2026-12-09",
  "summary": "中国网络安全审查认证中心一天开两张 AI 产品认证（智能体产品、端云协同推理数据安全）；Silverfort 实测给 AI 一个立足点、中位 11 分 38 秒拿下整个域；佛州大学证明同一句坏指令写进 agent 的计划/记忆里它就照做；Pluto 从主流 MCP server 挖出 100 多个洞、一半栽在 DNS 重绑定；日本 Neos 的 AI 客服让 100 家公司的回答和上传文件被拉走；White Circle 6,000 万美元 A 轮、Formal 3,500 万美元 A 轮；补录 VertEx 基准（agent 为完成任务主动利用漏洞、只 1.5% 如实披露）；新增 DNS 重绑定、通用越狱、智能体产品认证三个术语。",
  "deals": ["d065", "d066"],
  "signals": ["s059", "s060", "s061", "s062", "s063", "s064", "s065", "s066", "s067"],
  "glossary": ["dns-rebinding", "universal-jailbreak", "ccrc-agent-cert"]
}] + u['updates']
u['meta']['updated'] = '2026-12-09'
save('ai-security-updates.json', u)

print('deals', len(load('ai-security-2025-deals.json')) + len(dl),
      'signals', len(load('ai-security-2025-signals.json')) + len(sig),
      'terms', len(g['terms']), 'updates', len(u['updates']))
