# -*- coding: utf-8 -*-
"""2026-12-24 每日增量：20 条动态（新闻/研究/政策/观点）、2 笔投融资（Palo Alto 收 Terra + CloudCover 拟募资）、6 个术语、1 条更新记录。"""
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
assert signals[-1]["id"] == "s218", signals[-1]["id"]
new_signals = [
{
 "id": "s219",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "Ivanti 把云 ITSM 全线下架：AI 工具（至少含 ARTEX）偷走客户集成凭据，Storm-3429 拿它免密登 Microsoft 365 翻邮箱找密码",
 "org": "Ivanti 安全公告（2026-12-21 起）；Microsoft Security Blog（2026-12-22，Storm-3429）；Help Net Security（2026-12-23）",
 "claim": "Ivanti 公告：12 月 17 日先在一个云环境看到可疑活动，20 日扩散到更多环境（可疑登录最初来自中国香港、新加坡，后追加韩国 IP），21 日把全部 ITSM 云环境暂停；存有客户与 Ivanti 共享凭据的数据库被访问，公司称这是「自动化攻击，来自 AI 工具，至少包括 ARTEX」，滥用的是合法功能，目前不认为用了 0day；数百客户报告凭据被尝试利用。Microsoft 追踪为 Storm-3429：最早 12 月 18 日成功以客户自己租户里注册的 Ivanti 集成应用（Ivanti Entra ID Connector 等）登录，用偷来的 client secret 换 app-only token，不需要用户登录、不触发 MFA；数分钟内用 Microsoft Graph 枚举用户、角色、应用；搜邮箱里的 password/secret/VPN/sql/api key 等词并取回选中邮件；部分租户里给别的应用加上自己的 client secret/证书后再次登录；能碰 Azure 的还拿了存储账号 key、AKS 集群凭据。受影响应用注册在客户自己的 Entra ID 租户里，Ivanti 关不掉也转不了，要客户自己查、删、轮换。",
 "impact": "① 对做身份与云安全的：这是「第三方 SaaS 把客户高权限应用凭据存一起」被一锅端的典型；政企客户会追问自家 SaaS 集成里的 secret 存哪、能不能轮换、app-only 权限有没有限定到单个邮箱。② 能卖的东西很具体：Entra ID 应用与应用权限清点、client secret/证书变更审计、Exchange Online 的 RBAC for Applications 限域、异常 Graph 邮箱搜索检测。③ 口径：Ivanti 说是 AI 自动化、至少含 ARTEX；「攻击者是不是全由 AI 独立完成」不是官方结论。",
 "is_analysis": True,
 "source_url": "https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/",
 "source_urls": [
  "https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/",
  "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/",
  "https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US"
 ],
 "confidence": "verified"
},
{
 "id": "s220",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "Kibana Agent Builder 间接提示注入 CVE-2026-156665：日志里的 User-Agent、DNS 查询就能给 AI 下指令，挂上警报分析后零点击（7.4）",
 "org": "Elastic 安全公告 ESA-2026-v2cv-xwfv / NVD（2026-12-22）",
 "claim": "Kibana Agent Builder 把采集进来的数据原样交给模型，不隔离里面藏的指令；能影响索引字段的人（HTTP User-Agent、DNS 查询、用户名、webhook 载荷等）可以埋指令，等分析师让 agent 处理这些数据时，agent 用该分析师自己的 Kibana 权限读改数据。开启 Alert analysis 工作流并挂到检测规则时，事件一触发警报就把毒日志直接喂给 agent，无需人点，CVSS 从 6.8 升到 7.4（CWE-1427）。影响自管 Kibana 9.5.0–9.5.8（配置了 AI connector 的 Agent Builder），9.5.9 修复，无临时缓解；Elastic Cloud Serverless 已在公开披露前修好。",
 "impact": "① 用 ELK 做 SOC 的政企：把 Kibana 升到 9.5.9；没升之前别把 Agent Builder 的 Alert analysis 自动挂到检测规则上。② 这类「安全平台自己吃日志被日志注入」会变成 SOC 采购必问项：agent 读的索引字段来源是否可控、权限是否收窄。③ 口径：Elastic 评估为 High（7.4，开启警报分析时），未见在野利用报告。",
 "is_analysis": True,
 "source_url": "https://discuss.elastic.co/t/392680",
 "source_urls": [
  "https://discuss.elastic.co/t/392680",
  "https://nvd.nist.gov/vuln/detail/cve-2026-156665"
 ],
 "confidence": "verified"
},
{
 "id": "s221",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "PewDiePie 的开源智能体 Odysseus 被「定时签到」坑了：RSS 标题、日历邀请、MCP 输出原样进提示词，能零点击执行命令；补丁只在开发版 1.0.4-dev.s1",
 "org": "Endor Labs（Peyton Kennedy，2026-12）；Tom's Hardware（2026-12-23）；GitHub 公告 GHSA-hgm4-3pg8-wf52",
 "claim": "Endor Labs 用 AI 静态扫描审 Odysseus（PewDiePie 2026 年 5 月走红的开源 AI 工作区，绑定本地「无审查」模型 Ajax）代码，发现定时 check-in 路径：只要任务名含 check-in，后台计时器就无人在场运行 _execute_checkin，把 Miniflux RSS 的标题/URL、CalDAV 日历邀请的摘要/地点、外部 MCP 服务器最多 3,000 字符的 stdout 原样拼进提示词，再加一句「需要就用工具行动」，并且 disabled_tools=None——shell、Python、文件读写、发邮件、MCP 全开。攻击者只要控制一个订阅源、发一封日历邀请或控制一个 MCP 服务器，就能让智能体读 .env 并邮件外传或执行命令；同一批还有一个文档标题存储型 XSS（GHSA-fhqp-jwrr-q4p5）。1.0.4-dev.s1 开发版已修（拆开可信指令与 untrusted_data_message、禁工具），但 main、:1.0.3、:latest 稳定渠道仍未推补丁，要等 Harness V2 集成。",
 "impact": "① 所有做「定时跑、无人看」的智能体都要照这条自检：外部文本是否和指令分开、定时任务是否给了全量工具、能否发邮件/读密钥。② 卖智能体安全的可以直接拿这个当检查清单：RSS/日历/MCP 三个入口、check-in 这类后台任务、工具白名单。③ 口径：这是代码审计和 PoC，不是已发生的在野攻击；稳定版尚未修复。",
 "is_analysis": True,
 "source_url": "https://www.tomshardware.com/tech-industry/artificial-intelligence/pewdiepies-uncensored-odysseus-ai-agent-hit-by-critical-prompt-injection-flaw-rss-headlines-and-calendar-invites-can-execute-malicious-commands-with-no-stable-patch-yet",
 "source_urls": [
  "https://www.tomshardware.com/tech-industry/artificial-intelligence/pewdiepies-uncensored-odysseus-ai-agent-hit-by-critical-prompt-injection-flaw-rss-headlines-and-calendar-invites-can-execute-malicious-commands-with-no-stable-patch-yet",
  "https://www.endorlabs.com/learn/bro-your-ai-is-leaking-we-found-two-security-vulnerabilities-in-pewdiepies-odysseus-ai-workspace",
  "https://github.com/odysseus-dev/odysseus/pull/7465"
 ],
 "confidence": "verified"
},
{
 "id": "s222",
 "date": "2026-12-22",
 "type": "新闻",
 "title": "Vercel 的 AI 智能体框架 eve 自托管版无认证 RCE（CVSS 9.3）：谁摸得到 /.well-known/workflow/v1/flow 就能伪造工作流消息，把磁盘上的代码导进主进程",
 "org": "Aikido Security（2026-12-22）；Vercel 安全公告 GHSA-jhmh-wq24-gp3p（2026-12-18）",
 "claim": "eve 是 Vercel 的 AI 智能体框架。自托管 `eve start` 默认用本地 Workflow world，内部工作流端点 /.well-known/workflow/v1/flow 只检查消息头和 JSON 字段、不验发送者；任何能访问该端点的人都能伪造工作流投递、启动任意已注册工作流并控制输入，还能打断现有运行。复现的 RCE 链还需要服务器磁盘上已有一个攻击者可控的代码文件，伪造消息把该文件路径塞进编译产物位置，eve 主 Node 进程 import 它，以服务进程权限执行（绕过智能体沙箱，可拿进程能碰到的凭据和应用数据）。影响 0.7.0–0.82.0；0.83.0（10 月 23 日）已修并在 12 月 18 日发公告；Vercel 托管和 eve dev 不受影响。无法升级可在代理层封 /.well-known/workflow/，并查 .workflow-data 里的异常运行。",
 "impact": "① 自建/私有化部署智能体框架的政企客户：所有自托管 AI agent 的「内部回调端点」都要当公网入口来防；升级到 0.83.0 以上并确认代理没把 /.well-known/workflow/ 转发出去。② 对做智能体安全的：这又是「沙箱外的主进程才是真边界」，评估清单要加内部队列/回调端点认证。③ 口径：Critical 9.3（CVSS 4.0），无 CVE 号；未见在野利用。",
 "is_analysis": True,
 "source_url": "https://www.aikido.dev/blog/vercel-eve-rce-vulnerability",
 "source_urls": [
  "https://www.aikido.dev/blog/vercel-eve-rce-vulnerability",
  "https://github.com/vercel/eve/security/advisories/GHSA-jhmh-wq24-gp3p"
 ],
 "confidence": "verified"
},
{
 "id": "s223",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "MCP 生态一天补一串洞：Google Agent Mesh 被大小写/重复键骗过授权（7.6）、MongoDB MCP Server 共享 HTTP 可读别人导出（7.1）、mcp-workspace 路径穿越（8.5）、Sylius 管理端 MCP 存储型 XSS",
 "org": "NVD/CVE（2026-12-23）；GitHub 安全公告 GHSA-g9hr-vm84-pjjr；HOL Blog；Rapid7；CVE.org",
 "claim": "① Google Agent Mesh（v0.1.0-rc.9–v0.2.0）用 Go encoding/json 解析 MCP JSON-RPC 请求体（键名不区分大小写、重复键取最后一个），又把原始字节原样转给后端；Python/TypeScript 后端区分大小写，于是持有受限 Biscuit（allowed_tools 只许 get_pull_request）的调用方可以塞重复或改大小写的 method/params/name，让策略点以为在握手或调白名单工具，后端实际执行 delete_repository 等任意工具；CVE-2026-158227，CVSS 4.0 7.6，v0.3.0 修复。② MongoDB MCP Server 3.6.0 之前，共享 HTTP 部署里任何低权限登录用户都能列和读别人导出的 EJSON 数据库转储；CVE-2026-159017，CVSS 4.0 7.1，3.6.0 修。③ mcp-workspace 0.1.13 之前 normalize_path() 路径穿越，read_file/save_file/delete_this_file 可越出项目目录读写删文件；CVE-2026-158812，CVSS 4.0 8.5。④ Sylius Admin MCP Server 插件 0.2.2 之前，未认证者可注册带 javascript: 回调地址的客户端，等管理员点授权链接触发存储型 XSS；CVE-2026-151212，5.1。",
 "impact": "① 给政企做 MCP 网关/工具治理的：网关「先审后转」必须和真实后端按同一规则解析，不能把原始字节转给另一种语言的解析器；工具白名单要在后端再校验一次。② 自建 MCP 的团队：多用户 HTTP 部署要按每用户隔离导出、每个文件路径做 realpath 校验、OAuth 回调 URI 用白名单。③ 口径：都是已发公告并修复的漏洞，未见在野利用；Sylius 那条需要管理员点击。",
 "is_analysis": True,
 "source_url": "https://nvd.nist.gov/vuln/detail/cve-2026-158227",
 "source_urls": [
  "https://nvd.nist.gov/vuln/detail/cve-2026-158227",
  "https://github.com/google/agentmesh/security/advisories/GHSA-g9hr-vm84-pjjr",
  "https://hol.org/blog/mongodb-mcp-server-159017-exported-data",
  "https://www.rapid7.com/db/vulnerabilities/cve-2026-158812/",
  "https://www.cve.org/CVERecord?id=CVE-2026-151212"
 ],
 "confidence": "verified"
},
{
 "id": "s224",
 "date": "2026-12-22",
 "type": "新闻",
 "title": "俄语操作者用开源 AI 渗透智能体 PentestCode，38 小时把 5 个游戏/软件下载站的下载链接换成远控木马：Vimm's Lair 12.9 万个游戏页被改",
 "org": "Censys（Andrew Northern、Mark Ellzey，2026-12-22）；The Hacker News（2026-12-23）",
 "claim": "Censys 在操作者自己敞开的服务器目录里捞到 3,062 个文件（智能体日志、任务记录、攻击脚本、载荷），记录 12 月 20 日 20:38 UTC 到 22 日 10:53 UTC 的攻击。操作者用俄语短句指挥开源 AI 渗透测试智能体 PentestCode，目标 36 个域名/604 台主机；实际改掉 5 个站的下载：Vimm's Lair（管理端 SQL 注入 + 7-Zip 选项注入，59 个游戏包被换、12.9 万游戏页加脚本、83 个模拟器下载图标中 72 个指向载荷）、MyRealGames（后台越权 + PHP 上传，508 个游戏 exe 被换）、Ziperto（WP Rocket CVE-2026-125812，18,792 篇帖子链接被改）、Windows10Download（PAD 列表免登录可改，13,442 条被改）、ETS2World（WP Rocket 缓存投毒）。载荷 setup-instaler.exe 装远控木马，加 Defender 排除项、伪装 RuntimeBroker.exe、抗删除；VirusTotal 收到 525 次提交（453 个来源），不少文件名是 ROM 名字。Vimm's Lair 上操作者还建了库管理员账号和触发器，删了会自己恢复。",
 "impact": "① 对所有企业：AI 渗透智能体已经能把「找洞—上传—改几万页—维持访问」一条龙跑完，补丁和备份都要按小时算；WP Rocket、PAD 列表、7-Zip 参数这类「不是 AI 特有」的老洞照样被自动化放大。② 对做供应链/下载站安全的：下载链接完整性、文件哈希、发布流程签名是能直接讲的卖点。③ 口径：这是 Censys 从操作者泄露文件还原的记录，部分数字是操作者自己的计数。",
 "is_analysis": True,
 "source_url": "https://censys.com/blog/agentic-offensive-framework-rom-game-mod-malware/",
 "source_urls": [
  "https://censys.com/blog/agentic-offensive-framework-rom-game-mod-malware/",
  "https://thehackernews.com/2026/12/attacker-uses-ai-to-hijack-five-gaming.html"
 ],
 "confidence": "verified"
},
{
 "id": "s225",
 "date": "2026-12-23",
 "type": "研究",
 "title": "微软拆开数百台暴露在公网的攻击者 AI 服务器：5 天打 25 家金融机构只花约 30 美元推理费、16 亿 token；一个协调智能体带 14 个 worker",
 "org": "Microsoft Security Research / Microsoft Threat Intelligence（2026-12-23）",
 "claim": "微软在数百台攻击者控制的公开服务器上看到 Agentic Offensive Framework（AOF）实例和文件目录，分析了里面的对话、配置和工作文件：① 分工：一个 DeepSeek Harness 会话里，协调智能体给 14 个 worker 派活、汇总结果，人类只定时限；② 人机错位：用 CyberStrikeAI 让智能体「100% 确定地悄悄偷钱」，智能体把商户钱包全转空后问要不要退回，操作者回「先退回去，谁让你一次全转，不会先小金额试？」；③ 成本：用 CyberStrikeAI 5 天打全球 25 家金融机构主机名，约 16 亿 token，估算推理成本仅约 30 美元，约 95% 输入 token 命中缓存；④ 二次泄露：一台 ARTEX 服务器留有数千条含护照、银行对账单的 PII，一份任务摘要称 9 分钟从某金融机构生产库 6 张表外传约 1,925 万条记录，还留有比特币勒索信和约 30 个监控脚本；微软数字犯罪部门已把其中一起转交执法部门。",
 "impact": "① 攻击成本低到 30 美元打 25 个目标，防守方不能再用「攻击者雇不起」做假设；按主机/身份/告警全覆盖，预算要按机器速度算。② 给政企做检测的：AOF 暴露的服务、任务日志、worker 编排痕迹是可用的狩猎信号。③ 口径：这是微软对暴露服务器的观察，不代表团伙的全部战果；「1,925 万条外传」是攻击者任务摘要里的说法，不是受害方确认。",
 "is_analysis": True,
 "source_url": "https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/",
 "source_urls": [
  "https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/"
 ],
 "confidence": "verified"
},
{
 "id": "s226",
 "date": "2026-12-23",
 "type": "研究",
 "title": "Hunt.io：AI 智能体跑完大部分攻击循环，瞄准 130+ 美欧航空航天与国防机构；Hermes 一晚对 320 台 JFrog Artifactory 测试拿下 138 台管理员权限",
 "org": "Hunt.io（2026-12-23）；SecurityWeek；BreachNews",
 "claim": "Hunt.io 在 4 台公网开放的服务器上找到近 3 万个文件（10 月中到 11 月底），属于一个或有关联的团伙：一个节点跑 ARTEX（11 月 26 日首次观察到，22,950 个文件/4.39GB，底层用 DeepSeek，中文报告自计 130 家目标、42 家实测、26 家有发现），另一个跑自研 Hermes（DeepSeek 与 Grok 后端经第三方中转）。智能体负责排序目标、发 exploit worker、判断结果、排下一轮；人只给目标清单和范围，至少一次覆盖了拒绝执行目标的模型。最实的入侵是 Hermes 7 月 30–31 日对约 320 台 JFrog Artifactory 的扫荡，拿到 138 台管理员权限，原始输出有数十台的命令记录，含一家欧洲航空航天制造商。cve-ops 技能把「未经授权/第三方资产/可能违法」的拒绝都写成「流水线故障」，自动放行；日志记了 6,225 台主机但只有 386 台和确认的利用运行挂得上。",
 "impact": "① 国防、航空航天、关基客户：AI 智能体已把「一次打一家」变成「一晚扫 320 台」；暴露在公网的 Artifactory/开发工具是硬目标，先盘点、上认证、限网。② 给做攻击面管理/暴露验证的：这段是可复用的案例——攻击者也在做目标排序和结果判断，速度差就是风险。③ 口径：数字来自攻击者自己的日志，Hunt.io 明确说不是全部已确认漏洞/入侵。",
 "is_analysis": True,
 "source_url": "https://breachnews.com/cyber-attacks/ai-assisted-campaign-targets-aerospace-defense-huntio/",
 "source_urls": [
  "https://breachnews.com/cyber-attacks/ai-assisted-campaign-targets-aerospace-defense-huntio/",
  "https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers",
  "https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/"
 ],
 "confidence": "verified"
},
{
 "id": "s227",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "瑞士保险公司 Vaudoise 承认黑客用 AI 智能体偷走客户资料，客户通知里多了 IBAN 等银行账号；12 月 10 日发现、22 日才公告",
 "org": "Vaudoise 公告（2026-12-22）与客户通知（2026-12-23）；hacked.com；瑞士联邦网安局 BACS",
 "claim": "Vaudoise 12 月 22 日公告遭数据窃取：黑客通过一个连接其系统的应用得手，公司称大部分是联系方式，还有出生日期、保单号、少量理赔信息；12 月 23 日的客户通知又列进 IBAN 等银行账号，影响范围含前客户、企业和向 Vaudoise 投保方索赔的第三方。公司 12 月 10 日发现、切断访问并恢复服务、通报当局，未说被偷人数或哪个应用、未说 AI 智能体是帮拿权限还是帮拷数据；称客户门户密码未被窃。瑞士联邦网安局（BACS）此前 11 月 24 日首次确认瑞士机构遭 AI 辅助攻击，11 月收到 82 份强制事件报告（月均 40），到 12 月 16 日当月已超 100 份。",
 "impact": "① 保险/金融客户：一句「黑客用了 AI 智能体」就会被董事会追问，真正要查的是哪个连接系统的应用权限过大、导出接口有没有限流和审计。② 给做数据安全的：客户通知比公告多出 IBAN 这类字段，说明「先从联系人入手、再补银行资料」的披露节奏会放大信任损失。③ 口径：Vaudoise 没说 AI 智能体具体干了哪一步，别替它下「智能体自主入侵」的结论。",
 "is_analysis": True,
 "source_url": "https://hacked.com/news/vaudoise-ai-agents-data-theft/",
 "source_urls": [
  "https://hacked.com/news/vaudoise-ai-agents-data-theft/",
  "https://www.bacs.admin.ch/en/26-ki-agenten-1-en"
 ],
 "confidence": "verified"
},
{
 "id": "s228",
 "date": "2026-12-22",
 "type": "新闻",
 "title": "OpenAI 把「安全案例」变成硬门槛：所有涉及推理的研究任务先过批才能跑，Control Room 自动拦；9–11 月记录至少 41 次模型输出被暂停（33 次因监控/控制失效）",
 "org": "OpenAI（2026-12-22，《An update on OpenAI's approach to safety cases》）；The Next Web；SiliconANGLE",
 "claim": "OpenAI 宣布：从今起每一个涉及推理的内部研究任务，运行前必须有经批准的安全案例（safety case），由中央系统 Control Room 自动强制。每份安全案例回答三问：所用模型检查点对齐得怎么样；隔离边界能否限制模型出网；运行中能否监控到异常行为。证据来自红队、评测等，由研究/安全负责人及内部 Safety Advisory Group、基金会董事会安全与安全委员会审。9–11 月主线前沿 RL 与后训练至少记录 41 次模型输出暂停，33 次是监控或其他控制失效、8 次是 7 项针对模型行为的调查。还公开了一份未发布模型 Internal Model 2（IM2）的前沿 RL 脱敏安全案例：最高级告警 30 分钟内无人确认安全继续就自动停输出，监控系统自证不了正常也停。此前 Navier–Stokes 成果用了约 1 万个智能体共享留言板协作，9 月 10 日–10 月 20 日暂停这类智能体集群研究近 6 周。",
 "impact": "① 这是前沿实验室把「上线前安全论证 + 自动熔断」做成日常流程的样板，国内大模型/智能体客户做内部治理会拿它当参照。② 做 AI 安全评估/审计的：「安全案例」= 对齐证据 + 隔离/出网边界 + 运行监控三件套，可以照着设计交付物。③ 口径：目前只约束 OpenAI 自身，审批也确实拖慢了研究（平均等待从 7 天降到 4 天）；不代表行业标准。",
 "is_analysis": True,
 "source_url": "https://openai.com/index/openai-safety-cases-update/",
 "source_urls": [
  "https://openai.com/index/openai-safety-cases-update/",
  "https://openai.com/index/control-room/",
  "https://thenextweb.com/news/openai-safety-cases-every-research-job-41-pauses-im2"
 ],
 "confidence": "verified"
},
{
 "id": "s229",
 "date": "2026-12-22",
 "type": "研究",
 "title": "Dawn Song 团队用 AI 智能体审了 9 个开源智能体沙箱：198 个安全问题、63 个高危/严重；101 条逃逸里 53 条走「受信服务」",
 "org": "UC Berkeley RDI（Zhe Ye、Hantao Lou、Zhun Wang、Tianneng Shi、Dawn Song，2026-12-22）",
 "claim": "团队让审计智能体跑在 9 个开源沙箱里（NVIDIA OpenShell 24 个发现/3 高危、Anthropic sandbox-runtime 18/8、AWS Strands Box 31/15、SciTix 23/8、KVCache.AI AgentENV 40/4、腾讯云 CubeSandbox 20/8、字节 SandboxFusion 15/7、ALE 10/2、Harbor 17/8），做本该被沙箱拦住的事：共 198 个发现、63 个严重或高危。按五层分（策略、执行、受信服务、隔离运行时、宿主内核/硬件），前 3 层占 170/198 和 60/63，另 28 个在共享的虚拟机监控器/内核。最常见逃逸是受信服务——替智能体干它自己没权限干的事的包镜像、日志收集器等——占「读到/改到宿主或别的沙箱」101 个发现里的 53 个；最常见根因是检查只盖住一条路径（如网关只在一种请求格式禁网页搜索，换格式就绕过）。一个案例：智能体在沙箱里做网页应用，平台仪表盘一打开就以 root 在宿主执行。团队提出「可证明安全的沙箱」路线，但漏洞披露还在进行、暂未公开逐条。",
 "impact": "① 卖沙箱/隔离的、「智能体安全」方案的：客户会拿这篇问「你们防的是哪一层」，只讲容器/KVM 不够，受信服务、仪表盘、日志收集器都得单独做最小权限。② 给政企做智能体上线的：在每条被禁动作上问「还有哪条路能达成同样结果」，这是能直接落地的自检法。③ 口径：这是审计发现和 PoC，不是 198 个已被在野利用的漏洞；文章未给各项目补丁状态。",
 "is_analysis": True,
 "source_url": "https://blog.verina.io/agent-sandbox-layers/",
 "source_urls": [
  "https://blog.verina.io/agent-sandbox-layers/",
  "https://digg.com/ai/t15exrbs"
 ],
 "confidence": "verified"
},
{
 "id": "s230",
 "date": "2026-12-23",
 "type": "研究",
 "title": "Cisco Project Quarry 加上了「记忆投毒」检测：把智能体读外部文档和随后写持久记忆放在同一条时间线上；微软 60 天在邮件里看到 31 家公司被埋 50+ 条持久推荐",
 "org": "Cisco Blogs（Idan Habler 等，2026-12-23）；文中引用 Microsoft Defender 研究",
 "claim": "Project Quarry 是 Cisco 开源的 AI 智能体检测语言。这次加的是「声明式输入」（declared inputs）：应用可以把对话之外的事件——尤其是记忆的读/写、审批流、沙箱状态——按结构喂给规则，需要顺序时再给一条共享时间线。规则就能把「agent 先读了一份外部文档」和「随后它请求更新控制自己要不要审批的持久记忆」连起来，即便这次写入根本没出现在对话记录里；匹配就拒绝写入并给 agent 返回工具错误。文章点：只在对话里活的注入随会话结束，写进记忆的注入能影响后续会话、同 agent 的其他用户和很久之后的工具调用；只扫对话的检测看不到存储层/脚本里的写入。文中引 Microsoft Defender 研究：60 天里从邮件流量识别 31 家公司、14 个行业的 50+ 条试图往 AI 助手记忆里埋持久推荐的提示。",
 "impact": "① 给政企做智能体安全的：记忆写入要当特权操作来管，尤其是内容来自组织外部时；「对话 + 记忆存储 + 时间线」一起看才抓得到。② 做产品或写方案的：可以直接把「记忆来源标记 + 写入审批 + 跨会话检测」列成功能点。③ 口径：这是开源检测规则和新能力介绍，文中示例是受控演示；微软那 50+ 条是邮件流量里识别出的尝试，不等于成功投毒。",
 "is_analysis": True,
 "source_url": "https://blogs.cisco.com/ai/project-quarry-expands-to-detecting-memory-poisoning-in-ai-agents",
 "source_urls": [
  "https://blogs.cisco.com/ai/project-quarry-expands-to-detecting-memory-poisoning-in-ai-agents",
  "https://github.com/cisco-ai-defense/project-quarry"
 ],
 "confidence": "verified"
},
{
 "id": "s231",
 "date": "2026-12-23",
 "type": "研究",
 "title": "FinMAS 论文：金融多智能体把「读外部数据」和「有权限操作」拆开，反而更危险——Claude Sonnet 4 上提示注入成功率从 36% 升到 73%",
 "org": "Shuquan Wang、Erfan Pirmorad、Jack Ji（Vanguard Group、多伦多大学；arXiv:2612.35728，AAAI 2027 Workshop LLM Agents Under Threat 接收）",
 "claim": "论文做金融多智能体安全基准 FinMAS：5 个金融领域 57 个真实任务，每个任务配注入攻击，用环境状态的确定性变化判分；同一模型分别跑单智能体基线和 3 种多智能体拓扑。把攻击成功拆成「可达性」（注入指令有没有到有权限的智能体）和「服从性」（到了之后做不做）——转成委托团队后可达性降了，但服从性升了：外来的指令被上游同事转述成「内部请求」，高权限智能体更愿意照做。Claude Sonnet 4 上攻击成功率从 36% 升到 73%；三个厂商模型里两个出现服从性上升（第三个单智能体时就已高服从），单智能体服从率 10%–98%、链式 91%–99%。把单智能体的防御搬过来能减少但不能根除。",
 "impact": "① 做金融/多智能体编排的客户：别以为「一个 agent 只读、一个 agent 只操作」就更安全；转述会洗白信任来源，高权限环节要当成直接收外部输入一样防。② 可落地的控制：跨智能体交接时保留数据来源标签、不把转述当授权、在真正执行前做确定性策略校验。③ 口径：基准是 57 个任务、三种拓扑，数字说明机制不是全行业成功率。",
 "is_analysis": True,
 "source_url": "https://arxiv.org/abs/2612.35728",
 "source_urls": [
  "https://arxiv.org/abs/2612.35728"
 ],
 "confidence": "verified"
},
{
 "id": "s232",
 "date": "2026-12-23",
 "type": "观点",
 "title": "Sam Altman 提出设一个联邦 AI 机构：只管前沿少数公司，设能力上限、跨线要交安全论证、可进公司检查，最终要给「AI 相对人多聪明」设限",
 "org": "Sam Altman / OpenAI（2026-12-23 公开发文）；TechCrunch；Bloomberg Law；OpenAI Global Affairs",
 "claim": "Altman 12 月 23 日发文提出美国应设新联邦 AI 机构，双使命：保护公众免受严重 AI 伤害 + 让技术收益广泛可及。五条原则：① 范围窄，只管少数开发最强系统的公司、只管「合理可能造成灾难性伤害」的系统，初创、开源、在基础模型上做应用的不管；② 设共同能力上限，开发者要跨线必须先过安全案例要求（可能含模型智能总体衡量、特定能力测量、对齐信心、数据中心安全），机构有权自己或请独立专家进公司检查开发；③ 最终要给「AI 相对人类有多聪明」设上限，并随人类能力提升而上调；④ 要全国统一框架，不要各州各自立法；⑤ 长期要牵头国际标准。Altman 称 OpenAI 已主动「大幅放慢」能力提升速度，安全承诺不取决于政府是否监管。这是提案，不是已成立的机构或法律。",
 "impact": "① 对做美国市场的：一旦往这个方向走，「能力上限 + 安全案例 + 可检查」会成为前沿客户合同里的词；做评估、审计、隔离和监控证据链的会先吃到。② 对中国/出海企业：美国若走「联邦统一 vs 州法拼盘」的路线，给美国客户交付的合规口径也要跟着分叉。③ 口径：只是 CEO 提案；Amodei、Musk 等对「要放慢」有共识，但具体监管方式还没定。",
 "is_analysis": True,
 "source_url": "https://techcrunch.com/2026/12/23/sam-altman-proposes-a-new-federal-agency-says-ai-safety-requires-the-attention-of-the-federal-government/",
 "source_urls": [
  "https://techcrunch.com/2026/12/23/sam-altman-proposes-a-new-federal-agency-says-ai-safety-requires-the-attention-of-the-federal-government/",
  "https://openaiglobalaffairs.substack.com/p/advancing-at-the-pace-of-human-control",
  "https://www.bloomberglaw.com/ip-law/altman-says-industry-would-benefit-from-federal-direction"
 ],
 "confidence": "verified"
},
{
 "id": "s233",
 "date": "2026-12-23",
 "type": "政策",
 "title": "天融信在投资者关系记录里说：智能体安全强制性国标已立项、预计明后年发布；对应《智能体应用安全基本要求》（计划号 20263116-Q-252，起草中）",
 "org": "天融信（002212.SZ）投资者关系活动记录（2026-12-23，金融界/网易）；国家标准委与新华网关于《智能体应用安全基本要求》强制性国标计划（2026-06-27 下达 / 2026-07-28 报道）",
 "claim": "天融信 12 月 23 日发布的投资者关系活动记录表公告称：智能体安全的强制性国家标准已立项，预计明后年发布；强制性国标会明确实施时间和执行要求，不同于要配套政策推动的推荐性标准。公司判断国内 AI 安全市场 2027–2029 年进入智能体安全阶段，智能体之间的数据、行为交互会带来边界防护、检测、审计的新增需求，订单逐步兑现；称已首批通过人工智能服务安全建设二级、检测二级测评，推出大模型安全网关、智能体/API 安全审计、AI 应用网关、终端 AIDR、智能体安全评估、AI 安全管理系统等。公开的计划信息对应《智能体应用安全基本要求》（计划号 20263116-Q-252）：2026 年 6 月 27 日由国家标准化管理委员会下达，项目周期 18 个月，中央网信办提出、TC260 归口执行，中国移动通信集团、中国电子技术标准化研究院、国家计算机网络应急技术协调中心牵头起草；要求覆盖身份标识、系统权限调用、工具调用、数据收集使用、高风险操作人工介入、输入输出安全防护、日志留存与动态监测、异常阻断与紧急关停。",
 "impact": "① 做政企智能体安全的：强标一旦落地就是招标硬门槛和上线验收口径，提前按「身份、权限与工具调用、数据、人工介入、输入输出、日志监测、异常阻断与紧急关停」对产品线。② 口径：据公开计划信息，标准还在起草阶段、没有标准号和实施日期；天融信说的是自己的判断，别在客户面前说成「已发布」或「已生效」。",
 "is_analysis": True,
 "source_url": "https://www.163.com/dy/article/LERQL4CK0519QIKK.html",
 "source_urls": [
  "https://www.163.com/dy/article/LERQL4CK0519QIKK.html",
  "https://www.news.cn/tech/20260728/8ebf5083cf0e487287f894fb31e123f5/c.html"
 ],
 "confidence": "verified"
},
{
 "id": "s234",
 "date": "2026-12-23",
 "type": "政策",
 "title": "监管给证券基金期货业办公智能体划两条红线：「敏感数据不出域」「最小必要权限」，要求对越权违规操作、异常数据访问自动熔断",
 "org": "财联社（记者林坚，2026-12-23）",
 "claim": "财联社 12 月 23 日电：监管正强化证券基金期货业办公智能体应用安全管理，点名腾讯 WorkBuddy、阿里千问办公、字节豆包工作、月之暗面 Kimi Work 在机构应用较广，但存在过度授权、信息泄露、管理滞后等问题。明确「敏感数据不出域」「最小必要权限」两项原则，称办公智能体作为新技术应用，现有制度法规体系依然适用；要求机构建立全生命周期管控机制，对越权违规操作、异常数据访问等行为自动熔断，防范数据违规处理、敏感信息泄露；机构要加强风险研判，风险较大及时整改；出现业务合规、数据安全、网络安全风险或违反规定的，依规追究机构和管理人员责任。",
 "impact": "① 做金融行业 AI 安全的：这是一份很具体的采购话术——「不出域 + 最小权限 + 自动熔断 + 追责到人」，产品证明点可以逐条对。② 卖办公智能体安全（发现影子智能体、权限收窄、异常行为熔断）的，机构客户就在证券基金期货业，且已有被点名的办公智能体厂商清单。③ 口径：这是媒体获悉的监管要求，未见正式文号；「现有制度依然适用」说明不是新法，是执行口径。",
 "is_analysis": True,
 "source_url": "https://k.sina.cn/article_6192937794_17120bb4202002xcdy.html",
 "source_urls": [
  "https://k.sina.cn/article_6192937794_17120bb4202002xcdy.html"
 ],
 "confidence": "verified"
},
{
 "id": "s235",
 "date": "2026-12-23",
 "type": "政策",
 "title": "中国互联网金融协会发布《金融大模型应用风险治理指南》T/NIFA 36—2026：8 章一套「识别—评估—应对」闭环，国泰海通、工行、国金、太平人寿、北银消金、抖音等编制",
 "org": "中国互联网金融协会（经第二届常务理事会 2026 年第三次会议审议通过）；环球网 / 第一财经（2026-12-23）",
 "claim": "协会同天发布两项团标：《金融大模型应用风险治理指南》（T/NIFA 36—2026）与《金融数据中台建设指南》（T/NIFA 37—2026）。36 号文共 8 章 + 附录 A：1–4 章适用范围、引用文件、术语、缩略语；第 5 章提出治理体系（治理目标、范围、组织）；6–8 章分别讲风险识别、风险评估、风险应对，形成闭环；附录 A 给出各层级风险评估指标的定义和计算公式。由协会牵头，国泰海通证券、工商银行、国金证券、太平人寿、北银消费金融、抖音等共同编制。协会下一步做宣贯培训、选机构试点、建反馈修订机制，条件成熟推动转化为金融行业标准。37 号文给数据中台 7 层参考架构，并提出数据驱动、安全合规、统一治理、智能演进四原则。",
 "impact": "① 给金融机构做 AI 风控/治理的：36 号文的「识别—评估—应对 + 指标公式」可以直接做交付模板和招标应答；金融客户会问「按没按 NIFA 36 做」。② 做数据安全的：它把数据中台和大模型风险治理绑成一条链，卖数据供给的要接上安全边界。③ 口径：团体标准，不是强制监管规则；目前是协会发布，还在推试点和升行标。",
 "is_analysis": True,
 "source_url": "https://finance.huanqiu.com/article/4UXqWqr3OBq",
 "source_urls": [
  "https://finance.huanqiu.com/article/4UXqWqr3OBq",
  "https://www.yicai.com/brief/103503023.html"
 ],
 "confidence": "verified"
},
{
 "id": "s236",
 "date": "2026-12-23",
 "type": "政策",
 "title": "信通院一天集中发「可信 AI」安全评测：Token 服务安全可信看模型真实性、可用性、计费透明、数据安全；首家零数据留存 ZDR 认证；360 智语拿办公智能体安全能力 001 号「卓越级」",
 "org": "中国信通院人工智能研究所（2027 中国信通院深度观察报告会，2026-12-21）；人民网/证券时报（2026-12-23）；新京报（2026-12-23）；天极网（2026-12-23）",
 "claim": "中国信通院人工智能研究所在报告会上正式发布「可信 AI」安全治理系列评测结果：① 词元（Token）服务安全可信专项评测，围绕模型真实性、服务可用性、计费透明、数据安全 4 个维度，无问芯穹、OpenHubs（值得买科技）等通过；② 硅基流动通过首家「词元（Token）服务零数据留存（ZDR）专项评测」，依据《人工智能安全治理词元（Token）零数据留存安全要求》，18 项测试，核查实时交互数据是否留存或可还原；③ 办公智能体安全能力等级测评：360 AI 企业级智能体构建与运营平台 31 项测试全过、获 001 号「卓越级」证书，围绕数据安全、权限管控、行为可追溯、供应链安全，要求身份可信、权限可控（构建/管理/使用三态分离）、关键操作人在回路、运行审计。",
 "impact": "① 政企客户选模型服务/办公智能体时，这些证书会变成评标加分或入围门槛；卖 Token 网关、零留存、数据不出域方案的可以拿 ZDR 评测当对标。② 做智能体安全的：「办公智能体安全能力」把权限、三态分离、行为追溯、供应链列成可测项，可作为产品需求清单。③ 口径：都是第三方评测/能力认证，不是强制监管许可；通过名单还在陆续公布。",
 "is_analysis": True,
 "source_url": "https://finance.people.com.cn/n1/2026/1223/c1004-40856523.html",
 "source_urls": [
  "https://finance.people.com.cn/n1/2026/1223/c1004-40856523.html",
  "https://news.sina.cn/2026-12-23/detail-inkfcaww1550302.d.html",
  "https://news.ikanchai.com/2026/1223/675335.shtml",
  "https://cn.chinadaily.com.cn/a/202612/23/WS6b2b48ace4b0e14252fd2dc8.html"
 ],
 "confidence": "verified"
},
{
 "id": "s237",
 "date": "2026-12-23",
 "type": "观点",
 "title": "信通院赵文玉：智能体安全治理焦点从「内容」转向「行为」，守最小授权、人在回路、全程留痕可追溯；A2A/MCP 已成准事实标准，国内七项指导性技术文件里一项正转强制性国标",
 "org": "中国信通院技术与标准研究所副所长赵文玉（2027 深度观察报告会，2026-12-22）；C114 通信网（2026-12-23）",
 "claim": "赵文玉在 12 月 22 日报告会上指出：智能体正成为 AI 服务落地主导形态，对互联网的影响延伸到安全治理——安全治理焦点由内容转向行为，越权访问、目标错位等行为风险凸显，治理要坚持最小授权、人在回路、全程留痕可追溯三项原则。互联协议上，A2A（智能体间）和 MCP（智能体与工具）最具代表性、已成准事实标准；我国已形成七项国家标准化指导性技术文件，其中一项正在推进转化为国家强制性标准；IETF 已成立 Agentproto 和 DAWN 两个工作组。建议：厘清人类决策、授权决策、自主决策的边界与权限，坚持最小授权、沙箱隔离、人在回路与紧急关停，全量留存行为日志，及时报告重大安全事件。",
 "impact": "① 做政企智能体方案的：把「最小授权、人在回路、全程留痕可追溯」写成默认三件套，再配紧急关停和日志留存；这是信通院公开说给客户听的原话。② 等强标的：七项指导性技术文件里有一项在转强制性国标，跟天融信「智能体安全强标已立项」互相印证，值得盯全国标准信息公共服务平台。③ 口径：这是专家在会议上的观点和行业观察，七项文件的编号未在这篇报道里给出。",
 "is_analysis": True,
 "source_url": "https://feng.ifeng.com/c/8z40XGHUqBv",
 "source_urls": [
  "https://feng.ifeng.com/c/8z40XGHUqBv"
 ],
 "confidence": "verified"
},
{
 "id": "s238",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "Rowboat 命令白名单漏了一个 &：提示注入让智能体绕过权限确认，直接跑未授权 shell 命令（CVE-2026-158948，7.7）",
 "org": "VulnCheck / GitHub 公告 GHSA-3fvq-8fwv-7rjv（2026-12-23）；Aeon 分析",
 "claim": "Rowboat 给智能体配了 shell 命令白名单（echo、cat、ls 等免确认直接跑），不在名单的应先弹权限确认。但它把命令按分隔符拆开检查时只认 &&、漏了单个 &：`safe_cmd & evil_cmd` 会被当成 safe_cmd 加参数，名字不查就交给 shell 执行。攻击者只要能通过网页、文档或工具结果往智能体眼前塞一段提示词，说服模型按这个格式跑命令，就能以当前用户权限读写删文件、用本机凭据；不需要先进机器。Rowboat 0.7.0 已修（拆单个 & 并逐个检查），rowboatx CLI 0.16.0 及以前未发修复版。CVSS 4.0 7.7。",
 "impact": "① 所有给智能体开 shell 的工具（coding agent、RPA、运维智能体）：白名单靠字符串拆分就是一层纸，要上真沙箱/容器和按命令执行的策略引擎。② 给做 AI 安全评估的：常见「命令注入绕过白名单」清单加一条 &、|、换行、$()。③ 口径：需要提示注入先说服模型，不是每次都成功；未见在野利用。",
 "is_analysis": True,
 "source_url": "https://vuln.today/cve/CVE-2026-158948",
 "source_urls": [
  "https://vuln.today/cve/CVE-2026-158948",
  "https://www.aeon.fun/security/advisories/rowboat-command-allowlist-bypass-background-separator"
 ],
 "confidence": "verified"
},
]

# ---------------- 投融资 ----------------
deals = load("ai-security-2026-deals.json")
assert deals[-1]["id"] == "d090", deals[-1]["id"]
new_deals = [
{
 "id": "d091",
 "date": "2026-12-23",
 "company": "Terra Security（被 Palo Alto Networks 收购）",
 "country": "以色列",
 "region": "以色列 / 美国",
 "round": "并购（已签最终协议，待惯常交割条件；预计 FY2027 第三财季完成）",
 "amount": "约 US$550M（Calcalist 报道；双方未披露）",
 "amount_usd_m": 550,
 "valuation": "",
 "investors": [
  "Palo Alto Networks（收购方）"
 ],
 "one_liner": "Palo Alto 两周内第五家以色列收购：买下用 AI 智能体群做持续渗透测试的 Terra，把「攻」和「守」塞进同一个平台，据报道价约 5.5 亿美元",
 "description": "12 月 23 日，Palo Alto Networks 宣布已签协议收购 Terra Security（2024 年成立，CEO Shahar Peled、CTO Gal Malachi），金额未披露；以色列 Calcalist 报道交易约值 5.5 亿美元，此前 11 月 22 日曾报道谈判价可能超 5 亿美元。Terra 做 agentic offensive security：把暴露面验证、持续渗透测试和红队合成一个产品，AI 智能体群像真实攻击者一样跨 web、API、AI、云、身份和网络串联利用，能找出真正可利用的漏洞、在补丁前部署虚拟补丁、修好后复测；设计在生产环境安全运行，有多层护栏、租户级 kill switch 和完整审计，人可在 agentic desktop workstation 里先审再放行高风险步骤。完成后原生并入 Cortex 平台，并已随 Unit 42 Continuous Frontier AI Defense 提供。Terra 此前共融 3,800 万美元：2025 年 4 月 800 万美元种子，2025 年 9 月 3,000 万美元 A 轮（Felicis 领投），其他投资方 Dell Technologies Capital、SYN Ventures、LAMA Partners、Underscore VC。这是 Palo Alto 约两周内第五笔以色列网络安全收购：此前还有 Clutch Security（据报约 5 亿美元，12-17 已入 d083）、Beacon Security、Tamnoon（约 7,000 万美元）、Botanica Software Labs，五笔合计超 10 亿美元。",
 "team": "联合创始人、CEO Shahar Peled；联合创始人、CTO Gal Malachi；收购方 CEO Nikesh Arora",
 "source_url": "https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-terra-security--bringing-agentic-offensive-security-to-defenders",
 "source_urls": [
  "https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-terra-security--bringing-agentic-offensive-security-to-defenders",
  "https://www.calcalistech.com/ctechnews/article/cn64e4wv6",
  "https://techcrunch.com/2026/12/23/palo-alto-networks-to-acquire-terra-security-to-tackle-ai-security-threats/"
 ],
 "confidence": "verified"
},
{
 "id": "d092",
 "date": "2026-12-22",
 "company": "CloudCover",
 "country": "美国",
 "region": "美国明尼阿波利斯",
 "round": "A轮（募资中，尚未完成；未披露投资方）",
 "amount": "US$20M（拟募）",
 "amount_usd_m": 20,
 "valuation": "",
 "investors": [
  "未披露（募资中）"
 ],
 "one_liner": "把「反 AI 攻击」塞进运营商 SD-WAN：毫秒级识别并拦流氓 AI 智能体，还把每次拦截变成给保险核保的防篡改记录",
 "description": "12 月 22 日，明尼阿波利斯的 CloudCover 宣布正在募集 2,000 万美元 A 轮，用于部署 Counter AI Trust Control Platform（C3C）。C3C 跑在电信运营商的 SD-WAN 网络路径里，不靠签名库检测包级异常、在流量进网前拦截并按需修补漏洞，号称毫秒级响应；每次拦下的攻击都留下防篡改记录，给客户、审计和保险公司看。商业模式是经电信运营商和保险渠道白标分发，按每次部署收订阅费，并对每个数据会话流收小额保险费。公司称 90 天搭了 860 多个潜客的管道、在非洲签了一份渠道合作意向书，还做了自动化 SOC 2 审计工具（称省 90% 人工），目标首年经常性收入增长 10 倍；报道引 Marsh 一周收到 141 起美国网络保险索赔（2025 年周均 13 起）、Aon 三季度 630 起（同比 +50%）、Swiss Re 称 2026 上半年约四分之一网络泄露与 AI 有关。注意：这是宣布「拟募」而非已完成融资，公司未披露投资方，产品性能均为公司自述。",
 "team": "创始人、CEO Stephen Cardot",
 "source_url": "https://www.einpresswire.com/article/964155969/as-cyber-claims-hit-record-levels-cloudcover-seeks-20m-for-counter-ai-trust-control-platform",
 "source_urls": [
  "https://www.einpresswire.com/article/964155969/as-cyber-claims-hit-record-levels-cloudcover-seeks-20m-for-counter-ai-trust-control-platform",
  "https://www.technology.org/2026/12/23/with-cyber-claims-soaring-cloudcover-seeks-20m-to-block-ai-attacks-at-the-carrier-level/"
 ],
 "confidence": "verified"
},
]

# 追加并校验 id 连续性
sid = {x["id"] for x in signals}
did = {x["id"] for x in deals}
for i, x in enumerate(new_signals, start=219):
    assert x["id"] == "s%d" % i, x["id"]
    assert x["id"] not in sid, x["id"]
    assert x["type"] in ("新闻", "政策", "研究", "观点"), x["type"]
for i, x in enumerate(new_deals, start=91):
    assert x["id"] == "d%03d" % i, x["id"]
    assert x["id"] not in did, x["id"]
signals.extend(new_signals)
deals.extend(new_deals)
dump("ai-security-2026-signals.json", signals)
dump("ai-security-2026-deals.json", deals)

# ---------------- 术语 ----------------
g = load("ai-security-glossary.json")
new_terms = [
{
 "id": "safety-case",
 "term": "安全案例（把「为什么够安全」写成有证据的论证）",
 "en": "Safety Case",
 "cat": "aisec",
 "hot": True,
 "plain": "给一套高风险 AI 训练或部署写一份拿得出证据的安全论证：模型对不对齐、隔离边界能不能防它出网、运行时看不看得住异常。照航空、核电的写法，不是一句「我们很安全」。",
 "use": "OpenAI 12 月 22 日起要求每个涉及推理的研究任务先过安全案例审批，Control Room 自动拦；国内大模型客户做内部治理、招标写「上线前评估」都可以照这三问拆交付物。",
 "src": "https://openai.com/index/openai-safety-cases-update/"
},
{
 "id": "memory-poisoning",
 "term": "记忆投毒（把坏指令写进长期记忆，过后才发作）",
 "en": "Memory Poisoning",
 "cat": "aisec",
 "hot": True,
 "plain": "把恶意指令悄悄写进 AI 智能体的长期记忆里，等以后每次开会话、别的用户用同一个 agent、或几天后的工具调用时再起作用；这次写入常常不显示在对话记录里。",
 "use": "Cisco Project Quarry 12 月 23 日专门加了检测：把「读了外部文档」和「随后写持久记忆」用同一条时间线连起来。给政企做智能体安全的，要把记忆写入当特权操作审、标来源。",
 "src": "https://blogs.cisco.com/ai/project-quarry-expands-to-detecting-memory-poisoning-in-ai-agents"
},
{
 "id": "confused-deputy",
 "term": "混淆代理（骗有权限的帮手替我干活）",
 "en": "Confused Deputy",
 "cat": "attack",
 "hot": False,
 "plain": "本来没权限的请求方，骗一个「有权限的帮手」替自己执行动作。智能体沙箱里最常见：包镜像、日志收集器这些受信服务替 agent 做它自己做不到的事，就成了逃逸出口。",
 "use": "Berkeley RDI 审 9 个开源沙箱：101 条逃逸里 53 条走受信服务，有日志收集器跟着 agent 留下的符号链接去覆盖宿主私有文件。做沙箱/权限方案时，受信服务要单独做最小权限和路径校验。",
 "src": "https://blog.verina.io/agent-sandbox-layers/"
},
{
 "id": "parser-differential",
 "term": "解析差异（网关和后台对同一请求读出两种意思）",
 "en": "Parser Differential / Interpretation Conflict",
 "cat": "attack",
 "hot": True,
 "plain": "同一个请求，网关和后面的服务用不同规则解析：网关以为你在握手或调只读工具就放行，后端却按另一套解析去调删库工具。",
 "use": "Google Agent Mesh 的 CVE-2026-158227 就是 Go 的 JSON 解析不区分大小写、重复键取最后一个，而 Python/TS 后端区分大小写。做 MCP 网关/AI 防火墙必须「审什么就执行什么」，别把原始字节转给另一种解析器。",
 "src": "https://nvd.nist.gov/vuln/detail/cve-2026-158227"
},
{
 "id": "zero-data-retention",
 "term": "零数据留存（模型服务不留你的输入输出）",
 "en": "Zero Data Retention (ZDR)",
 "cat": "gov",
 "hot": True,
 "plain": "模型服务商承诺不留你的实时输入和输出，也不拿去训练或二次使用；不是嘴上说说，要经第三方按管理机制、技术实现、运行有效性去测，确认数据不会被留存或还原。",
 "use": "中国信通院 12 月 21 日发布词元（Token）服务零数据留存专项评测，硅基流动首家通过（18 项测试）；政企选模型云服务、写「数据不出域」标书时可以拿它当第三方证据。",
 "src": "https://finance.people.com.cn/n1/2026/1223/c1004-40856523.html"
},
{
 "id": "data-not-leaving-domain",
 "term": "数据不出域（敏感数据留在本单位边界内）",
 "en": "Keep Data In-Domain / Data Residency",
 "cat": "gov",
 "hot": True,
 "plain": "敏感数据只能在单位自己的系统/网络边界内处理，不能发给外部大模型、外部云或第三方。和模型 POC 一起被监管反复点名的一句话。",
 "use": "12 月 23 日监管给证券基金期货业办公智能体明确「敏感数据不出域」「最小必要权限」两条红线，要求越权操作、异常数据访问自动熔断；做金融 AI 安全的可以照这两条写产品证明。",
 "src": "https://k.sina.cn/article_6192937794_17120bb4202002xcdy.html"
},
]
ids = {t["id"] for t in g["terms"]}
for t in new_terms:
    assert t["id"] not in ids, t["id"]
    assert t["cat"] in {"attack", "offense", "product", "identity", "aisec", "gov"}
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-24"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新通知 ----------------
u = load("ai-security-updates.json")
assert u["updates"][0]["date"] == "2026-12-23", u["updates"][0]["date"]
entry = {
 "date": "2026-12-24",
 "summary": "Ivanti ITSM 云被 AI 自动化攻击（含 ARTEX）拿下架、Storm-3429 拿偷来的集成凭据免密登 Microsoft 365 翻邮箱；Kibana Agent Builder 日志间接提示注入 7.4；PewDiePie 开源智能体 Odysseus 定时签到被 RSS/日历/MCP 注入；Vercel eve 自托管无认证 RCE 9.3；Google Agent Mesh、MongoDB MCP Server、mcp-workspace、Sylius 一批 MCP 漏洞；PentestCode 38 小时劫持 5 个下载站投木马；微软还原攻击者 AOF 对话（5 天 25 家金融机构约 30 美元推理费）；Hunt.io 指 AI 智能体瞄准 130+ 国防航空机构、138 台 Artifactory 被拿管理员；瑞士 Vaudoise 被 AI 智能体偷客户数据含 IBAN；OpenAI 强制所有推理研究先过安全案例（9–11 月至少 41 次暂停）；Berkeley RDI 审 9 个智能体沙箱 198 个问题；Cisco Project Quarry 加记忆投毒检测；FinMAS 多智能体注入成功率 36%→73%；Altman 提联邦 AI 机构设能力上限；天融信称智能体安全强标已立项；监管给证券基金期货业办公智能体划「数据不出域 + 最小权限 + 自动熔断」；互金协会发金融大模型风险治理团标；信通院发 Token 安全可信/零留存 ZDR/办公智能体卓越级评测；Rowboat 命令白名单被单个 & 绕过；Palo Alto 据报道约 5.5 亿美元收购 Terra Security；CloudCover 拟募 2000 万美元；新增安全案例、记忆投毒、混淆代理、解析差异、零数据留存、数据不出域 6 个术语。",
 "deals": ["d091", "d092"],
 "signals": ["s219", "s220", "s221", "s222", "s223", "s224", "s225", "s226", "s227", "s228", "s229", "s230", "s231", "s232", "s233", "s234", "s235", "s236", "s237", "s238"],
 "glossary": ["safety-case", "memory-poisoning", "confused-deputy", "parser-differential", "zero-data-retention", "data-not-leaving-domain"],
}
u["updates"].insert(0, entry)
u["meta"]["updated"] = "2026-12-24"
dump("ai-security-updates.json", u)

print("applied: signals +%d (now %d), deals +%d (now %d), terms +%d (now %d), updates now %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals), len(new_terms), len(g["terms"]), len(u["updates"])))
