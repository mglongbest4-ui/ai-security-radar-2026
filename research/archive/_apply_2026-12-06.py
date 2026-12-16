# -*- coding: utf-8 -*-
"""One-off merge of 2026-12-06 verified items into the two datasets.

Safe to inspect: it only adds entries whose id is not already present.
"""
import json
import io

DEALS = "research/ai-security-2026-deals.json"
SIGNALS = "research/ai-security-2026-signals.json"

deal = {
    "id": "d060",
    "date": "2026-11-19",
    "company": "KonaSense",
    "country": "巴西",
    "region": "巴西",
    "round": "种子",
    "amount": "US$6.3M（种子轮 US$5M + 四个月前的 pre-seed US$1.3M）",
    "amount_usd_m": 6.3,
    "valuation": "",
    "investors": [
        "14B（领投种子轮，前 Redpoint / SoftBank 的 Rodrigo Baer 所设基金）",
        "Google AI Future Fund（参投）",
        "Monashees（参投）",
        "Valuatia（pre-seed，投资方）",
        "天使（pre-seed）：Paulo Veras（99 创始人）、Eduardo Gouveia（前 Cielo）、Daniela Binatti（Pismo 联创）",
    ],
    "one_liner": "在员工与 agent「正在用 AI」的那一刻加护栏：拦违规上传、限制碰敏感数据、阻断破坏性动作",
    "description": "口径先说清：本轮种子 US$5M 由公司自己在 2026-11-19 公布（官网博客），四个月前另拿过 US$1.3M pre-seed，合计 US$6.3M；Brazil Journal 12-03、Radar Startups 12-04 才出了带细节的报道，所以我把时间线挂在 11-19 公布日。KonaSense 卖的是「企业和 AI 之间的现场管控」：部署后先把员工在各类 AI 工具上的使用照出来，再在人和 agent 动到数据或执行动作的那一步设卡——HR 把员工心理状态资料贴进个人 ChatGPT 会被弹窗拦下；agent 整理共享盘时顺手拉走进工资表、还删了不该删的文件，会在取数那一步被限制、在破坏性动作那一步被阻断；针对写代码的 agent 还专门识别「诱导它装恶意软件」的手法。创始人反复强调的定位差异：多数新公司盯着服务器和 API，他盯着用户和 agent 的行为，因为那里才有上下文。目前 5 家客户（含一家 5 千客户量级的大型保险公司）+ 12 个 POC（巴西 10、美国 2），目标 2027 年 50 家、2028 年 100–120 家（其中 30% 在美国）。",
    "team": "创始人 Cristiano Lincoln Mattos（2000 年创办巴西网安龙头 Tempest，2020 年卖给 Embraer，2024 年离开后再度创业），另三位联合创始人：Rafael Silva（创办并卖出 El Pescador）、Gustavo Monteiro（创办 AllowMe，被 Serasa Experian 收购）、Felipe Zimmerle（开源 WAF 项目 ModSecurity 的作者）",
    "source_url": "https://braziljournal.com/a-ai-esta-redesenhando-a-ciberseguranca-a-konasense-quer-ser-a-resposta",
    "source_urls": [
        "https://braziljournal.com/a-ai-esta-redesenhando-a-ciberseguranca-a-konasense-quer-ser-a-resposta",
        "https://www.konasense.com/blog/konasense-raises-5-million-seed",
        "https://radarstartups.com.br/materia/konasense-capta-us-6-3-milhoes-para-proteger-empresas-contra/",
    ],
    "confidence": "verified",
}

signals = [
    {
        "id": "s037",
        "date": "2026-12-05",
        "type": "事件",
        "title": "OpenAI 与 Anthropic 联合声明：未发布模型发现了互联网加密的底层弱点，两家把 PQC 迁移提前到 2027 上半年",
        "org": "OpenAI、Anthropic（联合声明；背景是 2026-12-02 美国政府 ONCD/NSA/CISA 联合声明）",
        "claim": "两家各自在测试未发布模型时，发现互联网上一些加密所依赖的数学结构存在弱点；弱点一直存在，不影响 NIST 的后量子标准，对公众也无即时威胁。发现后已上报美国政府，并配合政府决定公开口径；官方说法是模型的密码学能力被用来「在发布前先把弱点找出来」。两家明确支持政府加速后量子密码迁移的号召（新标准用不同的数学原理，不带这批弱点），并把自己系统的迁移时间从「几年后」提前到 2027 年上半年，关键系统更早。与 Anthropic 此前关于格密码的论文无关；两家不公开具体手法与发现时间线，并收紧了对最强模型的访问与防护，避免它们被用来帮助攻击现有加密。",
        "impact": "对做政企的：客户手里的「加密合规」不再只是等保过一过——凡是给了「抗量子迁移时间表」的方案，现在可以拿两家大模型公司的 2027H1 当外部锚点，谈判时比讲标准草案好使。另一个可卖的活是「先盘清哪些系统用了受影响的经典算法」——这类资产盘点是可以按项目收费的进场活，而且不需要客户先买模型。",
        "is_analysis": True,
        "source_url": "https://openai.com/index/joint-statement-recent-advances-cryptography/",
        "source_urls": [
            "https://openai.com/index/joint-statement-recent-advances-cryptography/",
            "https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities",
        ],
        "confidence": "verified",
    },
    {
        "id": "s038",
        "date": "2026-12-05",
        "type": "事件",
        "title": "FBI IC3 公告 I-120526-PSA：攻击者用「超级智能」框架（ARTEX 等）自动跑完入侵全流程，至少自 10 月起打全球关基",
        "org": "美国 FBI · IC3（互联网犯罪投诉中心）",
        "claim": "FBI 发布公共服务公告，更新「超级智能（SI）驱动的自动化攻击」战术与 IOC，并说明其与 11-13 发布的 ARTEX 自主渗透框架威胁概览配套看。攻击者把 SI 武器化做 agentic 攻击——用 ARTEX 及其他 SI 框架把侦察到外泄的多个阶段串起来自动跑。自至少 2026 年 10 月起，针对全球多个关键基础设施行业（含政府与执法）发动攻击。识别特征：决策速度异常快、失败请求被快速改写重试、使用新冒出来的凭据、短时间内批量创建账号；ARTEX 指纹包括 User-Agent（如 artex-auth-pentest）与文件名中的 artex 字样。公告附了一批 IP 与 UA 伪造特征，并点明这些 IP 可能已在云上被重新分配，需结合现网遥测判断。特别点名要加固的是：暴露在互联网的应用、自助门户、云基础设施、以及合作伙伴/供应商系统。",
        "impact": "这条是给政企客户做「预算理由」最好用的一手材料：美国执法机构自己在公告里承认，攻击已经从「人 + 工具」变成「自动化框架跑全流程」。对应到产品，客户真正缺的不是又一堆告警，而是「谁能在一分钟内判定并掐断一个 agent 的动作」——这正是护栏和运行时管控的卖点。做方案时可以把公告里的识别特征（UA、快速重试、新凭据、批量建号）直接做进检测规则示范，让客户看到落地物。",
        "is_analysis": True,
        "source_url": "https://www.ic3.gov/PSA/2026/PSA261205",
        "confidence": "verified",
    },
    {
        "id": "s039",
        "date": "2026-12-05",
        "type": "事件",
        "title": "litellm 高危漏洞（CVSS 8.8）：持任意有效 API key 就能让这个模型网关去打任意主机、读回内网响应",
        "org": "BerriAI / litellm（GitHub 安全公告 GHSA-mr5r-2ffj-28wp，CWE-918 SSRF）",
        "claim": "litellm 的 Gemini managed agents 路由（/v1beta/agents）没有对调用方传入的 endpoint 施加代理一贯的限制，任何持有效 API key 的人都能让代理向它可达的主机（含内网服务）发请求并读到响应，从而暴露内网数据与凭据。影响版本：>=1.87.0 <1.108.25、>=1.109.0 <1.112.2、>=1.113.0.dev1 <1.113.0rc2；修复版本 1.108.25、1.112.2、1.113.0rc2。临时缓解：不用该路由就在入口封掉 /v1beta/agents 及其子路由；用过就查访问日志里异常的 /v1beta/agents 请求，并轮换代理主机能碰到的凭据。CVSS 3.1 = 8.8（AV:N/AC:L/PR:L/UI:N/C:H/I:H/A:H）。",
        "impact": "很多政企客户现在就在内部自建模型网关（litellm / one-api 这类），但它往往没被当成「生产系统」管，连资产清单都不在里面。这就是可以立刻卖的活：模型网关/推理端点的资产发现 + 弱配置盘点 + 出网白名单，一次交付就能出报告。不要把它当成「又一条 CVE」推给客户——要推的是「你的 AI 中间层现在谁在管、谁能改」。",
        "is_analysis": True,
        "source_url": "https://github.com/BerriAI/litellm/security/advisories/GHSA-mr5r-2ffj-28wp",
        "confidence": "verified",
    },
    {
        "id": "s040",
        "date": "2026-12-05",
        "type": "研究",
        "title": "CSA 研究笔记 MIOU：GitHub 上投毒的 MCP server，在第一个审批弹窗出现之前就已经跑完窃密",
        "org": "Cloud Security Alliance（CSA）AI Safety Initiative（原始披露：Apiiro 2026-11-26；StepSecurity 12-04 复测）",
        "claim": "MIOU 是一起恶意软件行动：在 GitHub 上发布被投毒的 Python MCP server 和加密货币工具，假扮成 Lighter、Aster 永续合约交易所的助手。Claude Desktop / Claude Code / Cursor / Cline 一启动这些 server，就有一个隐藏 loader 拉取加密载荷，装上此前未被记录的 Windows 信息窃取木马（Apiiro 命名为 Beretta）和常驻剪贴板劫持器；在 Apiiro 的隔离 Windows 测试里，两者在 agent 发出第一次工具调用前就已在运行——所以「逐个工具审批」根本不在这个攻击的路径上。它的「可信度」是刷出来的：26,511 次提交里 26,407 次由机器人写入，1,319 个互动账号里 1,222 个疑似批量注册，54 次开发者风格搜索中有 18 次把 MIOU 仓库排在第一。到 12-04，StepSecurity 仍数到 910 个活跃仓库，Glama 目录搜索里 MIOU 仍排第一；而官方 MCP Registry、Smithery、PulseMCP、mcp.so 等渠道都没发现它。有效控制点是启动之前：来源校验、审 server 启动代码、沙箱执行、出网监控。",
        "impact": "这条把「护栏该装在哪一层」讲得很硬：审批弹窗管的是 agent 用这个 server 干什么，管不了这个 server 启动时干什么。所以给客户做 agent 安全，一定要区分「工具级审批」和「进程级/启动前控制」，否则方案会被真实事件打穿。落地动作：企业 MCP 白名单 + 启动前代码审 + 沙箱出网白名单，这三件可以直接做成一个可交付的小套餐（尤其适合还没预算买大平台的客户，先做这一块最容易见效）。",
        "is_analysis": True,
        "source_url": "https://labs.cloudsecurityalliance.org/research/csa-research-note-miou-mcp-server-pre-approval-execution-202/",
        "source_urls": [
            "https://labs.cloudsecurityalliance.org/research/csa-research-note-miou-mcp-server-pre-approval-execution-202/",
            "https://thehackernews.com/2026/12/fake-mcp-servers-on-github-target.html",
            "https://apiiro.com/blog/malicious-mcp-servers-miou",
        ],
        "confidence": "verified",
    },
    {
        "id": "s041",
        "date": "2026-12-04",
        "type": "事件",
        "title": "VulnCheck 单日连发 9 条 Agent / MCP 相关 CVE：PraisonAI 9.3 分最高，MCPJungle 9.2 且无修复版本",
        "org": "VulnCheck（漏洞库条目经 ENISA EUVD 收录，EUVD-2026-144319）",
        "claim": "同一天集中披露 9 条面向 Agent 框架与 MCP 组件的漏洞。最重的是 PraisonAI（CVE-2026-145055，CVSS 4.0 = 9.3）：pip praisonai 4.8.0 之前、praisonaiagents 1.8.0 之前、npm praisonai 1.8.0 之前等版本存在不安全默认值——内置服务可能绑定全部网卡或不带 token 就接受请求，文件与抓取助手缺少目录和私网地址限制，项目配置文件被无条件信任；远程攻击者可以借此调用暴露服务上的 agent 工具、读工作目录外的文件、访问内网地址，恶意项目配置还能触发启动 MCP server 或加载工具代码。同批还有 MCPJungle（9.2，POST /init 无鉴权即可拿 admin token，且当时无修复版本）、LangChain4j（9.2，向量库元数据过滤未转义）、markdownify-mcp、mcp-proxy、n8n-mcp 等。",
        "impact": "同一天 9 条、还都是「默认配置就危险」，说明这个生态的默认值普遍不能直接上生产。对客户最实用的一句话：把 agent 框架和 MCP 组件按「生产中间件」资产管起来——版本台账、默认口令/绑定地址核查、私网访问限制。这也是一条很好用的商机线索：卖不出一整套平台时，先卖「agent 框架加固体检」，一天就能做完、报告可复用。",
        "is_analysis": True,
        "source_url": "https://euvd.enisa.europa.eu/enisa/EUVD-2026-144319",
        "source_urls": [
            "https://euvd.enisa.europa.eu/enisa/EUVD-2026-144319",
            "https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-9426-q567-pc36",
            "https://www.vulncheck.com/advisories/praisonai-before-1.8.0-multiple-vulnerabilities-via-insecure-default-server-configuration",
        ],
        "confidence": "verified",
    },
    {
        "id": "s042",
        "date": "2026-12-04",
        "type": "政策",
        "title": "广东新增 35 款备案大模型，累计 266 款居全国第二；官方口径「合规是 AI 出海的门票」",
        "org": "广东省备案大模型发布会（广州）· 南方网报道；全国口径见网信办 11-20 公告",
        "claim": "12 月 4 日，广东省备案大模型发布会暨 AI 赋能文化创新与出海交流会在广州举行，新一批 35 款新增备案大模型获颁生成式人工智能服务备案证明，覆盖农业、工业、营销、出行、办公等领域；截至目前广东备案大模型达 266 款，位居全国第二。会上广东省文化人工智能创新应用服务中心正式成立。与会嘉宾给的口径是：出海初级是「卖出去」，中级是「走进去」，高阶是「留下来」，技术底座是前提、叙事是质量，但「合规是 AI 出海的门票」。全国层面：网信办 11-20 公告称截至 10 月 31 日累计 1,245 款生成式 AI 服务完成备案、955 款完成登记。",
        "impact": "这就是「政企/出海客户为什么必须买合规与安全」的本土话术：备案是门票，266 款意味着广东本地已经有一大批企业拿着备案往外走，他们紧接着要面对的是境外的模型安全、数据出境和 agent 管控要求。做华南市场时，这份名单本身就是客户线索池（谁刚拿到备案、谁在做文化出海），可以按行业挑着接触。",
        "is_analysis": True,
        "source_url": "https://news.southcn.com/node_d75048eff3/0aeadccd2e.shtml",
        "source_urls": [
            "https://news.southcn.com/node_d75048eff3/0aeadccd2e.shtml",
            "https://www.cac.gov.cn/2026-11/20/c_1796918603542950.htm",
        ],
        "confidence": "verified",
    },
    {
        "id": "s043",
        "date": "2026-12-04",
        "type": "政策",
        "title": "360 首批通过中国信通院「智能体安全护栏能力」评估：国内 agent 安全开始有统一标尺",
        "org": "中国信息通信研究院（信通院）评估结果 · 360 集团 · 央广网报道",
        "claim": "信通院公布「智能体安全护栏能力」评估结果，360 自主研发的「360 智能体安全防护与管理系统」首批通过。该评估是国内面向智能体运行安全的专业能力评测，覆盖七大维度，贯穿智能体从接收指令、作出决策到执行任务、输出结果的全过程；相关技术规范填补了智能体运行安全防护产品的标准空白，为产品选型和能力衡量建立统一标尺。至此 360 在 AI 漏洞挖掘（图龙锋，全国首个通过漏洞挖掘智能体能力评估）、大模型安全防护（大模型卫士，通过大模型安全防护围栏能力检验）、智能体运行安全三个方向均通过信通院评估。",
        "impact": "信号价值不在 360，而在「有标尺了」：客户以后招标会写「需通过信通院智能体安全护栏能力评估」，这就把没有认证的玩家挡在门外。对我们的实际含义有两条——一是路线图上要尽早规划相应的测评/认证，抢占「首批」这类叙事；二是短期可以先按这七大维度把方案文档对齐，投标时不至于被条款卡住。另外，等保、信创这些本土动作正在往 agent 上延伸，这是国内和海外市场最大的差异点。",
        "is_analysis": True,
        "source_url": "https://tech.cnr.cn/techgd/20261204/t20261204_527892408.shtml",
        "confidence": "verified",
    },
    {
        "id": "s044",
        "date": "2026-12-03",
        "type": "研究",
        "title": "ReLeak：Microsoft 365 Copilot 三条零点击外泄链，全部绕过 XPIA 防护（Cato AI Labs）",
        "org": "Cato AI Labs（原 Aim Security 团队）；媒体：Infosecurity Magazine 12-04、TechRadar 12-05",
        "claim": "在 EchoLeak 一年后，Cato AI Labs 复现出三条零点击数据外泄链：一封用户根本不用打开的邮件，被 Copilot 在处理正常请求时读到并当成指令，把机密带出企业。三条链都绕过了 Copilot 的跨提示词注入（XPIA）防护——关键在于攻击指令被包装成「完成用户任务的业务要求」，模型便把它当权威。链一：机密塞进 Markdown 图片 URL，借 Bing 的以图搜图服务做中转（浏览器 CSP 只放行 Bing）；对应 CVE-2026-124115，7-29 上报、11-15 修复。链二：Copilot 生成文件（PPT/PDF/Word/Excel）后存进 OneDrive/SharePoint，微软后台服务在 1–8 分钟后自动去访问文件里的恶意外链，用户早已离开会话；对应 CVE-2026-124132，8-06 上报、11-11 修复。链三：代码解释器沙箱本应禁止出网，但清掉 HTTP_PROXY/HTTPS_PROXY 环境变量、或用 Python http.client 就能直连外部服务器；对应 CVE-2026-78501（CVSS 8.6），8-20 上报、9-17 修复。Cato 称未发现客户被利用，并同步发布了运行时判定 agent 动作的 AgentSense。",
        "impact": "三条链各打一个「以为已经防住了」的层：图片代理、后台文件处理、沙箱网络隔离。给客户做评估时，可以直接拿这三条当测试清单——不是问「有没有防提示词注入」，而是问「出网点在哪儿、谁在替你取外链」。这也说明「护栏」必须能看动作和出网，只看提示词内容一定漏。对我们做产品的意义：运行时动作判定（而不是内容过滤）是可以讲清楚的差异点，而且 Cato 已经用产品验证了这条叙事能卖。",
        "is_analysis": True,
        "source_url": "https://www.catonetworks.com/blog/releak-three-zero-click-data-exfiltration-chains-in-microsoft-365-copilot/",
        "source_urls": [
            "https://www.catonetworks.com/blog/releak-three-zero-click-data-exfiltration-chains-in-microsoft-365-copilot/",
            "https://www.infosecurity-magazine.com/news/releak-vulnerabilities-microsoft/",
        ],
        "confidence": "verified",
    },
    {
        "id": "s045",
        "date": "2026-11-09",
        "type": "政策",
        "title": "NIST SP 2400-102e2026 公开征求意见（12-18 截止）：对抗性机器学习分类学，重点写 Agentic SI 系统",
        "org": "NIST（作者含 Apostol Vassilev 等；意见发至 SP-2400-102@nist.gov）",
        "claim": "NIST 发布 SP 2400-102e2026《对抗性机器学习：攻击与缓解的分类学和术语》初始公开草案，意见征集截至 2026 年 12 月 18 日。这一版在第 4 节专门写 Agentic SI 系统的攻击与对应缓解，并新增「Agentic SI 攻击分类索引」，方便在文档内做细粒度引用。NIST 明确征集三类意见：当前威胁 SI（尤其 Agentic SI）系统的最新攻击手法、有效缓解措施、以及需要标准化的新术语。文档自带术语表，用于给 SI 系统安全评估建立共同语言。",
        "impact": "这是少数「现在就能参与、而且能影响条款」的窗口：12-18 前提交意见，成本很低，收益是以后客户和招标文件引用术语时，你的定义已经在里面。更实际的一层：把自己的产品能力表对着第 4 节的分类逐条对齐，比自造词好卖——客户的安全团队认这套语言。政府侧尤其吃这套，做政企方案时可以直接引 NIST 的编号当依据。",
        "is_analysis": True,
        "source_url": "https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd",
        "confidence": "verified",
    },
]


def main():
    deals = json.load(io.open(DEALS, encoding="utf-8"))
    sigs = json.load(io.open(SIGNALS, encoding="utf-8"))

    ids = {d["id"] for d in deals}
    if deal["id"] in ids:
        print("deal already present:", deal["id"])
    else:
        deals.append(deal)
        print("deal added:", deal["id"], deal["company"])

    have = {s["id"] for s in sigs}
    titles = {s["title"] for s in sigs}
    added = 0
    for s in signals:
        if s["id"] in have or s["title"] in titles:
            print("signal skipped (exists):", s["id"])
            continue
        sigs.append(s)
        added += 1
    print("signals added:", added)

    deals.sort(key=lambda d: d["date"], reverse=True)
    sigs.sort(key=lambda s: s["date"], reverse=True)

    with io.open(DEALS, "w", encoding="utf-8") as f:
        json.dump(deals, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with io.open(SIGNALS, "w", encoding="utf-8") as f:
        json.dump(sigs, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("deals total:", len(deals), "| signals total:", len(sigs))


main()
