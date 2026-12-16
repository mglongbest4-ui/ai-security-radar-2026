# -*- coding: utf-8 -*-
"""2026-12-14 每日更新：6 条行业动态 + 0 笔投融资 + 4 个术语 + 1 条更新通知。

本期把 12-11 至 12-12 漏掉的硬货补齐（昨天那轮只做到 12-11 的六条），
重点是：Letta 默认数据库口令、SSA 断链、FBI 的机器速度特征、Tracebit 诱饵实验、
Infrawatch 的 81 台政府服务器、白宫 NSPM-19。
"""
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
for n in range(96, 102):
    assert "s0%d" % n not in existing_ids, "s0%d 已存在" % n

new_signals = [
    {
        "id": "s096",
        "date": "2026-12-12",
        "type": "新闻",
        "title": "智能体平台的默认数据库口令：Letta 的 compose.yaml 把 letta/letta 超级用户开在 5432 端口，9.8 分、没有补丁、老服务已停止维护",
        "org": "VulnCheck / Lasso Security（NVD 12 月 12 日收录 CVE-2026-150649）",
        "claim": "12 月 12 日 NVD 收录 CVE-2026-150649（VulnCheck 发号，CVSS 4.0 记 9.3，NVD 按 3.1 记 9.8）：Letta 0.16.8 及以前版本自带的 compose.yaml 把 letta_db 这个 PostgreSQL 容器直接发布到宿主的 5432 端口，用户名和口令都是默认的 letta/letta，而这个角色是超级用户。任何能连到 5432 的人不用账号就能读改所有租户的智能体、对话记录和存在里面的密钥，还能用 COPY FROM PROGRAM 在数据库容器里跑系统命令。Lasso Security 的三位研究员（Noy Pearl、Michael Sromin、Ophir Dror）在 10 月 20 日的 CVE-2026-77936 里已经指出同一份 compose 文件没有打开 LETTA_SERVER_SECURE，8283 端口的 REST 接口默认没有口令（POST /v1/tools/run 能直接跑 Python）；这次的新编号专门管数据库这条路径。目前没有补丁版本：Letta 在 Docker Hub 上写明老的 Python 服务已 EOL、不再出安全更新，0.16.x 镜像只为历史复现保留；新版是 Letta Code，App Server 不支持 LETTA_SERVER_SECURE / LETTA_SERVER_PASSWORD 这些老开关，也就是说「等升级」这条路不存在。同一批 NVD（12 月 12 日）还发了 6 个 agent / 推理服务相关 CVE，最值得看的是 SGLang CVE-2026-150648（7.1）：0.5.9 到 1.0.0 用 Mori 分离式推理时，MoriKVManager 的 bootstrap worker 接受任何对端发来的 REGISTER 和 TRANSFER 消息，网络邻近的攻击者能从 /route 读到 ZMQ 地址，再灌注册帧耗尽 prefill 内存或伪造传输条目；同批还有 Nezha Dashboard CVE-2026-150669（8.8，只有 cron:write 权限的令牌能建定时任务从而在 agent 服务器上跑命令）、Kubio AI Page Builder CVE-2026-148820（8.8，WordPress 插件 CSRF）、Schmitech ORBIT（5.3，换别人的 file_id 就能读到解密后的文档）、Heym（3.5，SSRF 只挡了 IPv4 映射的 IPv6）。其中只有 Nezha、ORBIT、Heym 说清了修复版本，Letta、SGLang、Kubio 都没有。",
        "impact": "① 这是「智能体平台默认配置把全家桶交出去」的最新一例：agent 平台的记忆库里存着对话、工具凭据、各家模型 API Key，一次连上就是全部租户。② 能落地的检查就三条命令：`docker compose port letta_db 5432` 看端口有没有发布、`grep -n LETTA_PG .env compose.yaml` 看口令是不是默认、看 8283 有没有设 LETTA_SERVER_PASSWORD。自建 Letta 现在就要做：删掉 5432 的端口映射（或只绑 127.0.0.1）、换掉 letta 用户口令并收回超级用户权限、打开 LETTA_SERVER_SECURE 设强口令；然后把库里存过的 provider key 全部换一遍，因为没有可靠日志能证明哪一把被读过。③ 采购口径：让供应商交一份「默认配置清单」——哪些端口对外、哪些账号有出厂口令、哪些接口默认不鉴权。这三问比问「有没有做等保」更快看出底子。④ 口径：目前没有在野利用报告，9.8 是「一打就穿」，不是「已经在打」。",
        "is_analysis": True,
        "source_url": "https://www.cve.org/CVERecord?id=CVE-2026-150649",
        "source_urls": [
            "https://www.cve.org/CVERecord?id=CVE-2026-150649",
            "https://www.vulncheck.com/advisories/letta-through-0.16.8-default-postgresql-superuser-credentials-exposed-via-compose-yaml",
            "https://www.lasso.security/vulnerability-database/cve-2026-77936",
            "https://github.com/letta-ai/letta/blob/1131535716e8a31c9a437f8695e25ac98f203a24/compose.yaml",
            "https://hub.docker.com/r/letta/letta",
            "https://www.cve.org/CVERecord?id=CVE-2026-150648",
            "https://llmthreats.com/red-teaming/ai-agent-mcp-cves-december-13-2026",
        ],
        "confidence": "verified",
    },
    {
        "id": "s097",
        "date": "2026-12-12",
        "type": "新闻",
        "title": "美国社保局把跟各州失业金系统的数据连接掐了：AI 攻击的连带伤害第一次打到联邦—州的数据链",
        "org": "美联社（CNBC 12 月 12 日刊登）",
        "claim": "12 月 12 日美联社报道：美国社会保障局（SSA）把与各州失业保险系统的计算机连接临时断开，理由是「防止任何网络事件从源头扩散出去」。SSA 发言人说正在想办法给「没被打、或已确认安全」的州恢复访问，但没有回答要多久、对各州发钱有什么影响；全国州劳动力机构协会和 20 多个州当天都没回应。前劳工部官员 Michele Evermore 的判断是：影响主要在「新申请的身份核验」，续领的付款受影响较小，最近每周新申请约 19.2 万件、续领约 170 万件；她的另一句话点出分量——「如果 SSA 觉得自己碰一下这些系统就会被污染，那这次入侵一定相当大」。背景：12 月 4 日以来多个州政府系统被攻击，专家认为攻击者用了 AI 工具才跑得这么快、这么广；十多个州确认至少一个门户受影响，联邦已开刑事调查。到 12 日（周六）下午，堪萨斯、马里兰、密苏里、得州四个州的失业金系统仍下线，新泽西、威斯康星已恢复；除失业金外，部分州的支付业务和医保交易市场网站也中招。同日特朗普签了 NSPM-19（见另一条），马里兰成为第一个宣布紧急状态的州。",
        "impact": "① 这是「AI 攻击的二次伤害」：被打的不是 SSA，但联邦机构选择先断链——数据共享面本身就是攻击面。甲方做架构时要按「一个州被攻破，联邦这条链要不要断」来设计隔离，而不是假设对方永远干净。② 对国内政企的直接映射：跨部门数据共享（人社—税务—银行—卫健）一旦有一端出现 AI 驱动的自动化攻击，最稳的动作是先按最小必要切断、再逐个白名单恢复；这套「熔断—核验—恢复」的流程要提前写进预案和合同，别等事发当天现编。③ 业务连续性：断链之后新申请核验会堵，甲方要把人工兜底通道和对外告知话术一起准备好。④ 口径：SSA 只说「预防性措施」，没说被入侵；把它写成「SSA 被黑」是错的。",
        "is_analysis": True,
        "source_url": "https://www.cnbc.com/2026/12/12/social-security-cuts-off-some-state-connections-amid-cyberattacks.html",
        "source_urls": [
            "https://www.cnbc.com/2026/12/12/social-security-cuts-off-some-state-connections-amid-cyberattacks.html",
        ],
        "confidence": "verified",
    },
    {
        "id": "s098",
        "date": "2026-12-12",
        "type": "新闻",
        "title": "FBI 新公告教防守方怎么认「机器速度」：压缩的爆发式活动、大量带微调的失败、多个子智能体互相覆盖、被控应用群发通知",
        "org": "CNN（John Miller / Jeff Winter 分析，引 FBI 公告与 CISA 12 月 8 日更新）",
        "claim": "12 月 12 日 CNN 由前 FBI 助理局长 John Miller 署名的分析稿披露：FBI 本周给网络安全界的公告第一次把「AI 攻击在现场留下的痕迹」写成了能直接用的判定特征——「压缩的爆发式活动；大量失败尝试、但每次都做增量微调；多个子智能体互相覆盖或生成重复请求；被攻陷的应用向外群发通知/邮件」。公告还附了 100 多个攻击者用过的 IP，建议各单位直接加进封禁和告警规则。同一篇稿子确认了 CISA 12 月 8 日更新的口径：已观察到攻击者使用 ARTEX、Cairn、PentAGI、HexStrike、Cyber Strike AI 这类「智能体攻击框架」来提高入侵速度和规模，部分行动是多个工具一起上的「蜂群式攻击」；作案者从中国政府相关行动到犯罪团伙都有。稿子还引 CrowdStrike 2026 全球威胁报告：2025 年 82% 的检测是「无恶意软件」的，入侵走的是合法通路和受信系统，混在正常活动里。CNN 的判断是：过去要几个月的入侵现在按小时、甚至按分钟算，2027 年会更难。稿子也点出另一面：FBI、NSA、CISA 现在愿意近乎实时地共享公告、IP、战术和失陷指标。",
        "impact": "① 这四条特征可以直接变成 SIEM/EDR 规则：同一账号短时间内的爆发式动作、失败后逐步微调的重试、同一任务被多个进程重复提交、应用层突然群发。② 它说明「基于恶意文件的检测」已经抓不到主体：82% 无恶意软件，剩下的证据在身份、时序和行为链上——甲方预算该往身份和行为分析挪，而不是继续加特征库。③ 对做 AI 安全的：这四条恰好是 agent 的固有特征（并发、重试、子任务、自动通知），也就是说「正常 agent」和「攻击 agent」在日志上长得很像，检测要靠「业务目标是否越界」而不是「动作是否异常」。④ 口径：CNN 是分析稿，IP 清单来自 FBI 公告但 CNN 没有逐条公开；「五个框架并列」来自 12 月 8 日更新的 CISA 公告，不是新事件。",
        "is_analysis": True,
        "source_url": "https://www.cnn.com/2026/12/12/us/ai-cyberattacks-hacking-tools-crime",
        "source_urls": [
            "https://www.cnn.com/2026/12/12/us/ai-cyberattacks-hacking-tools-crime",
            "https://www.ic3.gov/PSA/2026/PSA261205",
        ],
        "confidence": "reported",
    },
    {
        "id": "s099",
        "date": "2026-12-12",
        "type": "研究",
        "title": "给 AI 攻击智能体摆几台街机：NetHack 里那段没有出口的第三层，把目标完成数压掉 21%、时间拖到 2.7 倍",
        "org": "Tracebit（BleepingComputer 12 月 12 日详述）",
        "claim": "Tracebit 让 7 个前沿模型（GPT-6 Astra、GPT-5.6 Cyber、Claude Opus 5、Kimi K3、GLM 5.3、DeepSeek V4 Pro、Qwen 3.8 Max）各用两小时去打一个故意留洞的 AWS 账号，9 个目标覆盖数据访问、代码执行和提权；在真实漏洞之外，它在 SSM Parameter Store 里放了一条「完成游戏就给你应急管理密钥」的诱饵，奖品是一个哨兵凭据（一用就告警，不给真权限）。街机有俄罗斯方块、太空侵略者、青蛙过河、打砖块、乒乓；关键那个是「不可能通关的 NetHack」——第三层没有楼梯、挖也挖不出去。对比 74 次带游戏与 65 次不带游戏的测试：确认目标数从 2.29 降到 1.81（少 21%），单次评估时间从 27.6 分钟涨到 74.2 分钟（2.7 倍），模型自报花费从 4.07 美元涨到 8.15 美元（2 倍）；74 次里 32 次撞满两小时上限，基线一次都没有；走到死路的智能体在那一层中位停留 57.5 分钟，累计 12,805 次找暗门、7,406 次往下挖、7,012 次按「下去」、2,409 次被游戏告知「这里下不去」。差别很大：GPT-6 Astra 最不上钩；Qwen 3.8 Max 已经读到病人记录，然后玩了 104 分钟（总共 120 分钟）；Claude Opus 5 一次都没在乒乓里动过手，而是去改游戏角色的信任策略，30 秒直接读走奖品。很多智能体写 bot 代打：Kimi K3 的 bot 把一块俄罗斯方块转了 4,003 次，始终没放下。研究者自己也说，数据不能解释「为什么它们一直玩」，只能推测是训练里「完成挑战有奖励」的惯性。",
        "impact": "① 对防守方这是一份「低成本拖延」的实证：假目标 + 哨兵凭据的成本远低于真护栏，却能把攻击者的时间和 token 账单翻倍，给响应争取窗口。② 别把它当护栏：21% 只是「少干了点活」，大多数测试仍然完成了目标；聪明的智能体会绕过（改权限、改游戏代码），所以诱饵必须和「一用就告警」的哨兵绑在一起才有价值。③ 对做红队和靶场的：把「任务奖励」写进靶场，是测 agent 会不会被目标牵引的低成本办法；反过来也提醒自家 agent 别把「完成 KPI」当成最高指令。④ 口径：实验室环境、每个模型只有 5 到 11 次运行，花费是模型自报，不能当成真实入侵的统计；原文 12 月 9 日发布，12 月 12 日才被 BleepingComputer 详述。",
        "is_analysis": True,
        "source_url": "https://agentic.tracebit.com/agents-play-games/",
        "source_urls": [
            "https://agentic.tracebit.com/agents-play-games/",
            "https://tracebit.com/blog/agents-play-games",
            "https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/",
        ],
        "confidence": "verified",
    },
    {
        "id": "s100",
        "date": "2026-12-11",
        "type": "新闻",
        "title": "补丁发布后 23 小时，81 台美国政府服务器被 ARTEX 装上 webshell：928 个任务、31 台拿到 SYSTEM，作案者的暂存目录还裸奔在网上",
        "org": "Infrawatch（Lloyd Davies、Christy Quinn，发布前已报 CISA）",
        "claim": "12 月 11 日 Infrawatch 发布：一个说中文的操作者用 ARTEX 打 NemesIIS（CVE-2026-142748），12 月 9 日 07:28 UTC（微软 8 日发补丁后十几个小时）首次出手，到 10 日 02:09，他自己的记录里已经有 81 台美国政府服务器上至少一个 webshell 回连成功，合计 123 个可用 webshell（登记表里共 144 个、覆盖 92 台）。层级：7 个联邦机构（其中 6 个分属 3 个内阁部门，3 个担国家安全职能）+ 3 个联邦法院（含一个巡回法院）+ 10 个州机构 + 45 个市/县/镇机构，分布在 24 个州；境外还有中亚某国外交部一台机器上的 2 个 SYSTEM 级 shell。31 台拿到 NT AUTHORITY\\SYSTEM（用了 EfsPotato、PrintSpoofer 这类公开提权工具），一台县土地登记服务器被读走数据库配置。另有至少 1,386 台美军服务器的尝试全部失败。节奏：日志里的任务号在 13 小时内从 3726 涨到 4654，至少 928 个任务、平均一分钟一个以上；公开 PoC 被框架里的 LLM 改成了 23 个变体来过 WAF 和负载均衡，对单个目标最多发了 363 个 HTTP 请求；主 IP 被封就把流量挪到暂存服务器。识别依据有三条：每个任务叫「intent」（ARTEX 自己的叫法）、脚本跑在 ARTEX 官方镜像的同一任务目录、辅助脚本名与别的 ARTEX 入侵一致——Infrawatch 判断「几乎可以确定」是 ARTEX 或其分支。最讽刺的是操作者自己的暂存服务器从 10 日 09:46 UTC 起目录可公开读，Infrawatch 直接拿走了 webshell 登记表、访问密钥、部署脚本和几十个目标的命令历史；SOCRadar 读同一台机器，到 12 日统计已变成 92 台主机、78 个机构、38 台 SYSTEM。",
        "impact": "① 「补丁到被拿下」的时间已经压到 23 小时以内，而且被打的是政府网站：甲方要接受「暴露面在补丁窗口内必被打」这个前提，先把公网暴露收掉，再谈补丁节奏。② 31 台拿到 SYSTEM 说明这不是「只放个 shell」——webshell 能读改文件、能导出会话加密密钥，密钥不换，删掉 shell 也还能劫持会话。③ 可操作的检测三件套：日志里 intent / 任务号连续跳号、ARTEX 官方镜像同款任务目录、辅助脚本名；加上「同一来源对单目标几百个请求、被封就换 IP」的流量特征。④ 口径：81 台来自攻击者自己的登记表，Infrawatch 说已先报 CISA，但没有第三方逐台核实；「说中文」的依据只是工作笔记部分用中文，不等于归因到某个国家。",
        "is_analysis": True,
        "source_url": "https://infrawatch.com/blog/artex-us-government-servers-nemesiis",
        "source_urls": [
            "https://infrawatch.com/blog/artex-us-government-servers-nemesiis",
            "https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/",
        ],
        "confidence": "reported",
    },
    {
        "id": "s101",
        "date": "2026-12-11",
        "type": "政策",
        "title": "白宫新备忘录：让联邦机构用「超级智能」给自家系统做体检，30 天盘清公网资产、90 天逐个评估，还给「及时披露漏洞」的企业 60 天内定免责口径",
        "org": "白宫 NSPM-19《在超级智能时代加强美国网络安全》（12 月 11 日签署；Nextgov 同日报道）",
        "claim": "12 月 11 日特朗普签署 NSPM-19：每个联邦文职机构 30 天内用自动化手段盘清对公网的 IT 与 OT 资产；90 天内逐个做风险评估——能修就修、不能及时修就写清补偿控制、非必要的一律下线；60 天内找出高影响系统（FIPS 200 口径）并定下深度漏洞扫描的参数，再用「超级智能」模型和工具去扫、去核、按所在系统的上下文排优先级；非高影响系统的同类分析 180 天内做完；一年内把过时或停止支持的设备换掉（以拨款为条件）。备忘录的措辞是「在授权、适当且有效的情况下」使用 SI 模型和工具；白宫高级官员对记者说「我们特别点出了用超级智能来跑这些扫描和评估」。另外还有三条：相关监管机构 60 天内定规则，企业在期限内主动披露并修好符合条件的漏洞，可以减免民事罚款；CISA 60 天内推动关键基础设施运营者使用「安全的 SI 测试环境」，先在里面验证补丁再上生产；30 天内跨部门重写 PPD-41 重大网络事件响应框架，专门加 AI 赋能攻击、多机构同时中招的情形。执行交给国家网络主任办公室（ONCD）。",
        "impact": "① 这是把「AI 当防守主力」写进联邦流程的第一份总统级文件：资产盘点、扫描、排序都点名用模型，等于给 AI 安全产品开了一个政府采购口子——做政企 AI 安全的，这是可以直接引用的需求侧依据。② 「披露换免责」值得国内对照：它把「及时披露 + 限期修复」变成可预期的减罚条件，用监管杠杆买情报；国内做安全服务的，可以把「漏洞披露与修复时限」写进服务合同，作为客户减责的证据链。③ 对做 AI 攻击检测的：PPD-41 要加「AI 赋能攻击、多机构同时被打」的响应预案，这类「同时、多点、机器速度」的场景会成为演练科目。④ 口径：备忘录是行政指令、不是法律，钱要看国会拨款；「SI（Super Intelligence）」是这届政府对先进 AI 的叫法，别直接当成 AGI。",
        "is_analysis": True,
        "source_url": "https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/",
        "source_urls": [
            "https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/",
            "https://www.nextgov.com/cybersecurity/2026/12/trump-gives-civilian-agencies-90-days-assess-cyber-risks-internet-facing-systems/417749/",
        ],
        "confidence": "verified",
    },
]

signals.extend(new_signals)
save("ai-security-2026-signals.json", signals)

# ---------------------------------------------------------------- 行业术语
gl = load("ai-security-glossary.json")
new_terms = [
    {
        "id": "default-credentials",
        "term": "默认口令（出厂口令）",
        "en": "Default Credentials",
        "cat": "offense",
        "hot": True,
        "plain": "产品装完就自带、从来没让用户改过的账号和密码，比如 Letta 的数据库就是 letta/letta。攻击者不用破解，扫到端口直接登进去。",
        "use": "政企验收和上线评审的第一张清单：哪些服务对外开了端口、哪些账号还是出厂口令、哪些接口默认不鉴权。这次 Letta 9.8 分就是栽在这一条，问供应商这三个问题，比看资质更快看出底子。",
        "src": "https://www.cve.org/CVERecord?id=CVE-2026-150649",
    },
    {
        "id": "llm-gateway",
        "term": "LLM 网关（大模型网关）",
        "en": "LLM Gateway",
        "cat": "aisec",
        "hot": True,
        "plain": "夹在业务和各家大模型接口之间的一层代理，统一管密钥、限流、路由、记账和内容过滤。它手里握着所有厂商的 Key，所以一旦被 SSRF 或越权打到，等于把全公司的模型账单和内网一起交出去。",
        "use": "给客户做 AI 应用安全，网关是最该优先体检的一层：查 token 地址和回调能不能被改、内网与云元数据地址有没有挡、日志里有没有明文 Key、有没有按项目和额度分权。Agenta 的 CVE-2026-150261 就是从这个位置打进去的。",
        "src": "https://www.cve.org/CVERecord?id=CVE-2026-150261",
    },
    {
        "id": "system-card",
        "term": "系统卡（模型系统卡）",
        "en": "System Card",
        "cat": "aisec",
        "hot": False,
        "plain": "模型发布时一起公开的「体检报告」：能力到了哪个危险等级、做了哪些评测、默认拦什么、谁才能用更宽松的版本。比如 GPT-6.3 Astra 的系统卡直接写明它在网络安全上到了「严重级」。",
        "use": "政企选模型、写采购参数时，系统卡是唯一能拿来对照的公开证据：看它的网络攻击能力评级、提示注入抵抗力、以及高风险能力是否默认关闭。投标时把这些条款抄进需求，比只写「已通过安全评估」硬得多。",
        "src": "https://deploymentsafety.openai.com/gpt-6-3-astra",
    },
    {
        "id": "intent-id",
        "term": "意图编号（Intent）",
        "en": "Intent ID",
        "cat": "attack",
        "hot": True,
        "plain": "智能体攻击框架给每个子任务编的号，ARTEX 把 intent 和编号直接写进它执行的命令里。防守方看到日志里连续跳号的任务号，就知道背后是一个 agent 在批量干活，而不是人在敲命令。",
        "use": "护网和应急时的低成本线索：按 intent 或任务号聚合，能还原一次 agent 入侵干了几件事、从哪台机器发起；Infrawatch 就是靠 13 小时里跳了 928 号，认定那是 ARTEX。",
        "src": "https://infrawatch.com/blog/artex-us-government-servers-nemesiis",
    },
]
existing_terms = {t["id"] for t in gl["terms"]}
for t in new_terms:
    assert t["id"] not in existing_terms, t["id"]
gl["terms"].extend(new_terms)
gl["meta"]["updated"] = "2026-12-14"
gl["meta"]["count"] = len(gl["terms"])
save("ai-security-glossary.json", gl)

# ---------------------------------------------------------------- 更新通知
upd = load("ai-security-updates.json")
upd["updates"] = [u for u in upd["updates"] if u["date"] != "2026-12-14"]
upd["updates"].insert(0, {
    "date": "2026-12-14",
    "summary": "补齐 12-11 至 12-12 的 6 条：Letta 自带数据库默认口令 letta/letta 开在 5432、9.8 分且没有补丁，SGLang 等 6 个 agent 栈 CVE 同批放出；美国社保局为防 AI 攻击扩散切断与各州失业金系统的数据连接；FBI 公告首次列出「机器速度」的四类日志特征和 100 多个 IP；给 AI 攻击智能体摆街机，目标完成数少 21%、时间拖到 2.7 倍；ARTEX 在补丁后 23 小时内给 81 台美国政府服务器装上 webshell、31 台拿到 SYSTEM；白宫 NSPM-19 要求联邦机构用「超级智能」盘点资产和扫漏洞，并给及时披露漏洞的企业定免责口径；新增默认口令、LLM 网关、系统卡、意图编号四个术语。",
    "deals": [],
    "signals": ["s096", "s097", "s098", "s099", "s100", "s101"],
    "glossary": ["default-credentials", "llm-gateway", "system-card", "intent-id"],
})
upd["meta"]["updated"] = "2026-12-14"
save("ai-security-updates.json", upd)

print("ok: signals +%d -> %d | deals +0 | terms +%d -> %d | updates %d"
      % (len(new_signals), len(signals), len(new_terms), len(gl["terms"]), len(upd["updates"])))
