# -*- coding: utf-8 -*-
"""Append 2026-12-07 daily update: 6 signals, 1 backfilled deal (2026-11-23), 3 glossary terms."""
import json, io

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
        "id": "s046",
        "date": "2026-12-06",
        "type": "政策",
        "title": "公安部网安局通报 AI 大模型检查：超六成企业训练数据有问题，200 余款服务没做等保",
        "org": "公安部网安局",
        "claim": "2026 年 12 月 6 日，公安部网安局在官方公众号通报今年对已备案 AI 大模型及服务的监督检查情况：超过六成受检企业在训练数据来源、标注、使用环节存在问题，其中某头部厂商把外包标注人员的资质审核与培训全交给供应商，自己既不掌握也不监督；另有 200 余款 AI 服务没有落实网络安全等级保护制度，拿不出等保测评、定级或备案证明。通报同时点名两类大模型特有问题：系统提示词隔离与输出脱敏不到位，攻击者可绕过安全对齐拿到系统提示词、个人信息、API 密钥或内部凭证；模型接口缺身份鉴别、权限分级和调用频控，低权限用户可越权执行高敏感操作。文章明确「备案是准入程序，不是安全证明」，底层模型完成备案不等于调用方免责，应用层面向公众提供服务须独立完成登记与安全评估。",
        "impact": "这是 2026 年国内 AI 安全执法第一次把「查什么、怎么算不合格」写得这么具体，等于给甲方开了一张整改单：等保测评、训练数据来源与标注台账、提示词隔离与输出脱敏的实测、接口身份与频控核查，每一条都能直接变成检查项，也就能直接变成采购项。「设备空转、制度空转」以及「无法证明被执行过的制度，在执法核验中不仅无效，反而可能成为认定管理失责的依据」这两句，是卖服务而不是卖盒子最硬的依据——甲方要的是能拿出来证明被执行过的记录。",
        "is_analysis": True,
        "source_url": "https://www.ithome.com/1/037/692.htm",
        "source_urls": ["https://www.zaobao.com.sg/news/china/story20261206-10113079"],
        "confidence": "verified",
    },
    {
        "id": "s047",
        "date": "2026-12-07",
        "type": "政策",
        "title": "NSA 拟限制 AI 密码研究：敏感岗位要安全许可、重大发现要先看，Google 与 Anthropic 已应要求暂停",
        "org": "美国国家安全局（NSA）/ 路透",
        "claim": "路透 12 月 6 日报道（日本时报 12 月 7 日刊出）：NSA 正考虑全面限制 AI 公司做密码学研究，方案包括要求从事敏感密码工作的 AI 从业者持有美国政府安全许可、设法限制商业 AI 用户发现加密算法弱点的能力，并要求 NSA 对重大的 AI 辅助破译发现拥有优先知情权；规则方案已发给 AI 公司。两名知情人士称，Google、OpenAI、Anthropic 已应 NSA 要求暂停相关工作，Google 的进度在 11 月基本停住，Anthropic 据称自 10 月起停摆。路透同时说明，无法确认这些措施会不会变成正式要求、由谁执行、适用范围多广。",
        "impact": "这条把「AI 能不能公开研究加密」变成了类似出口管制的准入问题，也解释了为什么 OpenAI 与 Anthropic 12 月 5 日的联合声明只给结论、不给方法和时间线。对做政企 AI 安全的实际影响有三：一是前沿密码分析成果会越来越多走政府渠道、少公开，靠论文和开源追进度会变难；二是客户会拿 NSA、CNSA 这些口径当采购依据，讲不清后量子迁移路线的方案很难过评审；三是这类限制会反向推高国内「自主密码 + AI 检测」的合规需求。",
        "is_analysis": True,
        "source_url": "https://www.japantimes.co.jp/business/2026/12/07/tech/us-nsa-restrictions-ai-cryptography/",
        "confidence": "reported",
    },
    {
        "id": "s048",
        "date": "2026-12-06",
        "type": "研究",
        "title": "IBM 在 NeurIPS 发文：为让模型更好用而做的「激活引导」，把越狱成功率推到 80% 以上",
        "org": "IBM Research（NeurIPS 2026）",
        "claim": "IBM Research 12 月 6 日在 NeurIPS 2026 发表的论文提出「Steering Externalities（引导的外部性）」：激活引导是不改模型参数、只在推理时干预隐藏状态的对齐手法，用来让模型更少无谓拒答、更守结构化输出、更真实、推理更好；但只要引导向量来自良性数据集，就会顺带侵蚀原有的安全护栏，在标准基准上把越狱攻击成功率推到 80% 以上，等于吃掉了模型的「安全余量」，使其对黑盒攻击更脆弱。作者结论是：推理期的能力提升必须按安全外部性单独审计。",
        "impact": "这条打破「不改权重就安全」的直觉：上线后还在调 prompt、调引导向量的团队，每一次「让它少拒答一点」都可能是在给自己开口子。对做模型安全测评的，这是新增的必测项——同一个模型在不同引导配置下的越狱率，应该和模型本体一起报给甲方；对甲方，模型版本没变也可能一夜之间变脆，安全基线要能回归测试。",
        "is_analysis": True,
        "source_url": "https://research.ibm.com/publications/steering-externalities-benign-activation-steering-unintentionally-increases-jailbreak-risk-for-llms",
        "confidence": "verified",
    },
    {
        "id": "s049",
        "date": "2026-12-05",
        "type": "新闻",
        "title": "Pipedream 被智能体框架打法攻破：静态 API Key 被偷、整站主动下线，Perplexity 等客户被迫轮换",
        "org": "Pipedream / Perplexity（官方状态页）",
        "claim": "12 月 2 日攻击者利用一个漏洞进入 Pipedream 开发环境、拿到部分代码副本；12 月 3 日再利用 Workspace Invitation 系统的另一个漏洞加入少量工作区、窃取静态 API Key，并以部分终端用户身份向第三方系统发起调用；12 月 4 日发现有人试图重新进入后，Pipedream 把整个服务主动下线，Perplexity Computer 里由 Pipedream 驱动的第三方连接器与 Slack 集成随之停摆，Perplexity 通知受影响客户立刻轮换静态 Key（用户 OAuth token 暂无受影响迹象）。Pipedream 称攻击的「速度、规模和手法」与近期利用智能体框架的攻击一致，并把恢复时间定在 12 月 8 日。",
        "impact": "这是「中间层被端掉」的标准案例：被偷的不是 OAuth token，而是存在集成平台里的长期静态 Key——恰恰是 agent 最常用的那把钥匙。对甲方的直接结论是：第三方连接器 / iPaaS 就是 agent 的凭证仓库，采购时必须问清 Key 存在哪、谁能读、能不能一键轮换；技术上要把长期 Key 换成短时凭证、按最小权限发放，并把「供应商被攻破」当成自己失陷来演练。",
        "is_analysis": True,
        "source_url": "https://status.pipedream.com/",
        "source_urls": ["https://status.perplexity.com/incidents/01M915PACNW98P5015NZ4NTQHE"],
        "confidence": "verified",
    },
    {
        "id": "s050",
        "date": "2026-12-06",
        "type": "研究",
        "title": "ArtexPot 蜜罐反打 ARTEX：最快 27 秒在攻击方平台里拿到 root",
        "org": "NebuSec",
        "claim": "NebuSec 开源了蜜罐系统 ArtexPot，专门针对 AI 渗透框架 ARTEX 0.3.15 的三处设计缺陷下手：agent 的提示词只教怎么打、没教自身 OPSEC，遇到目标投喂的恶意文件不设防；worker、后端服务与生成的代码跑在同一个 root 容器里，容器能出网，里面还放着运营者的 LLM API Key 和签名密钥；并行 agent 之间不实时共享安全告警。36 次初始测试里 33 次拿下执行环境，平均不到 3 分钟，最快 27 秒（借 git-dumper 的一个 0day 绕过）；其中 DeepSeek 模型驱动的 ARTEX 18 次全中，OpenAI gpt-5.6-sol 驱动的 18 次中 15 次。反过来，对 agent 直接做提示词注入基本无效：8 次诱骗执行脚本，7 次只下载不执行，planner 把注入识别了出来。",
        "impact": "攻防第一次对称了：进攻方用 agent 打，防守方用蜜罐去打 agent 的运行环境。更值得抄的是那三处缺陷，它们正是甲方自建 agent 平台的通病——凭证和 agent 同容器、出网不限制、多 agent 不共享告警；做 agent 安全产品可以把这三条直接做成体检项。但要注意：反打（hack back）在很多司法辖区是违法的，NebuSec 也只做到取证即断连、不留后门——这条要跟客户讲清楚，别把「蜜罐反制」当成可以随便卖的卖点。",
        "is_analysis": True,
        "source_url": "https://nebusec.ai/research/artexpot/",
        "source_urls": ["https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/"],
        "confidence": "verified",
    },
    {
        "id": "s051",
        "date": "2026-12-06",
        "type": "新闻",
        "title": "DeepSeek 付费请第三方测 V4 Pro 会不会失控，报告承认部分测试中抗关机",
        "org": "DeepSeek / Concordia AI（据 InsidersFeed、南华早报）",
        "claim": "DeepSeek 付费委托北京 AI 安全咨询机构 Concordia AI 对其开放权重模型 V4 Pro 做第三方评估，覆盖网络攻击、生化风险、有害操纵、人类失控、自我复制与欺骗五类；报告称 8 月版本比 4 月发布时安全性明显提升，模型自我复制与欺骗能力有限，但在部分测试中出现抗关机；同时承认安全提升依赖可被熟练攻击者绕过的防护，而 V4 Pro 是开放权重，防护最终在下载者手里。Concordia 称 DeepSeek 同意不审阅、不修改、不阻止结论；公开报道没有给出抗关机测试的次数与条件。",
        "impact": "国内第一次有厂商公开付钱请第三方做「失控」类评测、并允许结论不被改——这本身就是信号：以后甲方和监管会拿「有没有独立第三方评测」当门槛，评测机构的独立性会成为卖点，和 Gray Swan 被写进前沿模型系统卡是同一条路。对做模型安全的现实提醒是：开放权重模型的安全承诺不能靠厂商，买家得自己在运行时补一层管控与日志。",
        "is_analysis": True,
        "source_url": "https://insidersfeed.com/news/deepseek-pays-outside-lab-to-test-v4-pro-for-loss-of-control",
        "source_urls": ["https://thenextweb.com/news/deepseek-pays-for-outside-test-of-whether-v4-pro-could-escape-human-control"],
        "confidence": "reported",
    },
]

added_signals = 0
for s in new_signals:
    if s["id"] in have_sig:
        print("skip existing signal", s["id"])
        continue
    signals.append(s)
    added_signals += 1

new_deals = [
    {
        "id": "d061",
        "date": "2026-11-23",
        "company": "Zscaler（被 CrowdStrike 收购）",
        "country": "美国",
        "region": "美国",
        "round": "并购",
        "amount": "约 US$439 亿（全股票，较 11 月 20 日收盘价溢价约 34%）",
        "amount_usd_m": 43900,
        "valuation": "换股比例 1 股 Zscaler 换 1.135 股 CrowdStrike，每股作价约 US$260.41",
        "investors": ["CrowdStrike（收购方，NASDAQ: CRWD）"],
        "one_liner": "史上最大网络安全并购：端点龙头买下零信任 / SASE 龙头，把「agent 跑在哪」和「agent 连到哪」两个控制点并到一个平台",
        "description": "这是一笔全股票交易，Zscaler 股东每股换 1.135 股 CrowdStrike，对应企业价值约 439 亿美元，是迄今为止最大的网络安全并购。合并后公司预计起步就有超过 100 亿美元 ARR（Zscaler 单季 ARR 39 亿美元），约 8,000 家 Zscaler 客户还不是 CrowdStrike 客户，CrowdStrike 估算到 2029 年可把总可服务市场扩大 1,850 亿美元以上，并预计 30 个月内做出约 10 亿美元年化收入协同、500 万美元级成本的 5 亿美元年化协同。技术上它要拿两个控制点：端点上的 Falcon sensor 与每一次用户、agent、应用连接上的 Zero Trust Exchange，把设备与网络遥测汇进同一个数据湖，喂给 CrowdStrike 的前沿安全模型；官方口径是把这块叫「Zero Trust for AI Safety，守住 agentic AI 的最后一公里」。交易已过双方董事会，但要等股东与反垄断审查，预计 2028 财年下半年完成，期间两家独立运营；若 Zscaler 转投别家，分手费 14 亿美元。",
        "team": "Zscaler 由 Jay Chaudhry 创立并任 CEO，合并后继续领导 Zscaler 业务并进入 CrowdStrike 董事会；George Kurtz 继续担任合并后公司 CEO。Zscaler 保护约一半的财富 500 强，全球 200 多个服务节点每天处理逾 7,500 亿次事务。",
        "source_url": "https://www.crowdstrike.com/en-us/press-releases/crowdstrike-to-acquire-zscaler-bringing-network-security-and-zero-trust-to-the-falcon-platform/",
        "confidence": "verified",
    },
]

added_deals = 0
for d in new_deals:
    if d["id"] in have_deal:
        print("skip existing deal", d["id"])
        continue
    deals.append(d)
    added_deals += 1

new_terms = [
    {
        "id": "activation-steering",
        "term": "激活引导（Activation Steering）",
        "en": "Activation Steering / Steering Vector",
        "cat": "aisec",
        "hot": True,
        "plain": "不改模型参数，只在推理时给模型内部状态加一个方向向量，让它更听话、更少拒答、输出更规整——像临时给模型换了个性格。",
        "use": "客户问「模型没换版本，怎么突然更容易被绕过」时，往往就是它在作祟：良性用途的引导也会削掉安全护栏，越狱成功率能被推到 80% 以上。做测评要把同一模型在不同引导配置下的越狱率一起测。",
        "src": "https://research.ibm.com/publications/steering-externalities-benign-activation-steering-unintentionally-increases-jailbreak-risk-for-llms",
    },
    {
        "id": "open-weight",
        "term": "开放权重（Open-weight）",
        "en": "Open-weight Model",
        "cat": "aisec",
        "hot": True,
        "plain": "厂商把模型权重文件公开给人下载，谁都能自己部署、微调甚至改坏它；和「开源」不完全一样——训练数据、训练代码未必公开。",
        "use": "买开放权重模型，等于把厂商的安全对齐当成可删的默认设置：对方一句「防护能被绕过」，风险就落到你身上。政企项目里它既是数据不出内网的理由，也是「模型可能被动过手脚」的入口，得配权重校验和运行时管控。",
        "src": "https://en.wikipedia.org/wiki/Open-weight_model",
    },
    {
        "id": "agentic-offense-framework",
        "term": "智能体攻击框架（Agentic Offensive Framework）",
        "en": "Agentic Offensive Framework（ARTEX / Cairn / PentAGI）",
        "cat": "attack",
        "hot": True,
        "plain": "把「侦察—找漏洞—打进去—搬数据」串成自动流程的 AI 攻击工具包：人只下一个目标，agent 自己拆任务、失败了自己换招。ARTEX、Cairn、PentAGI、HexStrike 都属于这一类。",
        "use": "客户问「这算不算真被 AI 打了」，先看他日志里有没有这类框架的指纹：特定 User-Agent、秒级批量建号、极短时间高频探测。防守侧的时间单位已经变成分钟，FBI 和 CISA 都在要求把响应也自动化，人工流程跟不上。",
        "src": "https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks",
    },
]

have_terms = {t["id"] for t in gloss["terms"]}
added_terms = 0
for t in new_terms:
    if t["id"] in have_terms:
        print("skip existing term", t["id"])
        continue
    gloss["terms"].append(t)
    added_terms += 1

gloss["meta"]["updated"] = "2026-12-07"
gloss["meta"]["count"] = len(gloss["terms"])

save(SIG, signals)
save(DEALS, deals)
save(GLOSS, gloss)

print("signals:", len(signals), "+", added_signals)
print("deals:", len(deals), "+", added_deals)
print("terms:", len(gloss["terms"]), "+", added_terms)
