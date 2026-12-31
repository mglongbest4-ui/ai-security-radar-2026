# -*- coding: utf-8 -*-
"""2026-12-15 每日更新：8 条行业动态 + 1 笔投融资/并购 + 5 个术语 + 1 条更新通知。

本期主线：开发者环境成了凭据库（Vite 后门偷 AI 编程工具登录态、AI Hulud 往仓库里塞智能体配置）、
攻击框架把一次入侵变成无限次改稿（DEUTZ 更新器 7 版脚本）、NemesIIS 周末继续放大、
公安部通报 AI 大模型检查（超六成训练数据有问题、200 余款服务没做等保）、
澳洲被 AI 攻击打了一轮后总理去找三家大模型厂商要前沿模型接入。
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
for n in range(102, 110):
    assert "s0%d" % n not in existing_ids, "s0%d 已存在" % n

new_signals = [
    {
        "id": "s102",
        "date": "2026-12-14",
        "type": "政策",
        "title": "公安部通报 AI 大模型检查：超六成企业训练数据有问题，200 多款 AI 服务连等保都没做",
        "org": "公安部网络安全保卫局（12 月 13–14 日由《证券日报》《经济日报》披露；依据《公安机关网络空间安全监督检查办法》公安部令第 176 号）",
        "claim": "12 月 13 日至 14 日，多家媒体披露公安部网络安全保卫局对 2026 年已备案登记的人工智能大模型与服务开展监督检查的情况。查出的问题集中在四条：① 超六成企业在训练数据的来源、标注、使用环节存在问题，其中一例是某头部大模型厂商的外包标注人员，资质与培训全由供应商自己管，模型厂商不清楚、也不管；② 200 余款人工智能服务没落实网络安全等级保护制度，没有定级、备案、测评证明；③ 部分企业隐私协议与实际不符，没明确告知信息采集范围，没单独取得用户授权同意，协议更新用户无感；④ 多数运营主体的防护资源集中在「让模型少说错话」，对数据从哪里来、经过谁的手、被用于什么、最终流向哪里，缺乏可验证、可追溯的管控能力。通报同时纠正了一个普遍认知：底层大模型完成备案，不等于调用它的应用获得合规豁免——一旦面向公众提供服务，调用方要自己独立履行登记义务，「底层模型已备案」不能当应用层的免责牌。",
        "impact": "① 对做政企 AI 安全的人，这是一张现成的需求清单，可以直接改成服务项：训练数据来源与标注链留痕、外包标注人员的资质与流程管理、等保定级/备案/测评三份材料、隐私协议与实际一致性核对、高风险生成请求的意图识别与拦截、敏感问题的用途校验与输出标识、外部数据源分级管控。② 「备案不等于免责」值得写进销售话术：客户最常见的误解就是「底座已备案、我只是调 API」，这恰好是这轮点名的地方；能替客户补齐调用方登记、等保、数据台账，就是能收钱的活。③ 投标能引用的三个硬指标：训练数据来源可追溯、标注人员资质合规、等保测评已完成。④ 口径：这是监督检查的结果通报，不是新规、没有新增罚则；「超六成」是本次检查样本内的比例，不要当成全行业统计来引用。",
        "is_analysis": True,
        "source_url": "https://www.ce.cn/xwzx/gnsz/gdxw/202612/t20261214_3328892.shtml",
        "confidence": "verified",
    },
    {
        "id": "s103",
        "date": "2026-12-14",
        "type": "新闻",
        "title": "Vite 开发服务器的洞被用来偷 AI 编程工具的登录态：Claude Code 的钥匙串、Codex 的 auth.json、Antigravity 的谷歌令牌全在名单上",
        "org": "Lupovis（12 月 13 日技术分析）/ The Hacker News、CSO（12 月 14 日）/ CISA 已知被利用目录",
        "claim": "12 月 13 日 Lupovis 公开：12 月 12 日 15:41 UTC 起，它的 Vite 开发服务器传感器收到一套新工具，打的是 CVE-2026-140097（CVSS 9.1，11 月 10 日 Vite 公告 GHSA-p4f5-76q4-ffq7；只影响对网络开放的开发服务器，也就是用了 --host、server.host，或者开发容器/预览环境把端口放出来）。手法是改 Node 的 http.Server.prototype.emit 和 https.Server.prototype.emit，之后任何 POST 到以 /_sw_rpc 结尾的路径都会被解压成 JavaScript 在开发服务器进程里跑，回包带 RCE_B64: 前缀；全程在内存、不写盘，进程忽略 SIGINT、SIGTERM、SIGHUP，终端里 Ctrl+C 和普通 kill 都停不掉，只有 kill -9 管用。第一目标是 AI 编程工具的登录态：读 ~/.claude/.credentials.json、~/.claude.json 和 macOS 钥匙串里的 Claude Code-credentials，读 ~/.codex/auth.json（v2 起还按 Codex 的 OAuth client ID 去 grep），从 Antigravity 的 state.vscdb 里抓谷歌 refresh token（1//0…）和 access token（ya29.…），还有 Gemini CLI 的 oauth_creds.json、opencode/OpenClaw/Hermes 的配置，以及 cli-proxy-api、9router、sub2api 这类中转配置，顺带 AWS、K8s、n8n、Supabase、Firebase、Cloudflare Workers 和 .env。提权：有免密 sudo 就用，没有但能碰 docker.sock 就从本地镜像起一个特权容器挂 /etc、给自己写 NOPASSWD 的 sudoers；然后往 ~/.ssh/authorized_keys 和 /root/.ssh/authorized_keys 塞攻击者的 ed25519 公钥，还把受害者自己的私钥回传出去（公钥被删掉也还能进）。没有回连服务器，结果随攻击者自己的 HTTP 请求返回，靠外联告警抓不到。7 小时内发了 3 版（15:41 v1、19:14 v2、22:34 v3 两步加载器）；48 个中继地址、39 个网络、20 个国家/地区，其中 33 个本身是有正常业务的站点（聊天前端、AI 助手、分析面板、管理后台），早期一波把 40 个请求拆给最多 15 个中继、47 秒内发完。CISA 12 月 11 日把它列入已知被利用目录，联邦机构整改期限是 12 月 14 日。修复版本：Vite 6.4.6 / 7.3.8 / 8.1.7 / 8.2.5 / 8.3.7，vite-plus 1.5.1。",
        "impact": "① 这是「开发环境被当成凭据库」的最新一例：开发者的 AI 订阅和额度可以直接倒卖，谷歌 refresh token 只要不撤销就一直能换新 access token，价值比 API Key 高得多。② 三条自查动作：看启动参数和配置里有没有 --host、server.host: true、0.0.0.0；npx vite --version 是不是低于修复版；Ctrl+C 停不掉进程就当第二信号（直接 kill -9）。③ 中了之后的处置顺序：删 authorized_keys 里的陌生 key、删不是自己建的 /etc/sudoers.d/99-*、把用户移出 docker 组、把机器上所有 SSH 私钥当已失窃、注销 Claude Code/Codex/Antigravity 会话重登、换掉 .env 和配置里所有能拿到的密钥。④ 口径：Lupovis 说得很清楚——48 个地址是撞到它传感器的地址，不等于 48 个受害者，目前也没有确认的受害机器；写成「48 台已沦陷」是错的。",
        "is_analysis": True,
        "source_url": "https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity",
        "source_urls": [
            "https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity",
            "https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html",
            "https://www.csoonline.com/article/4260355/hackers-exploit-vite-flaw-to-steal-claude-code-codex-and-antigravity-credentials.html",
            "https://www.cisa.gov/known-exploited-vulnerabilities-catalog",
        ],
        "confidence": "verified",
    },
    {
        "id": "s104",
        "date": "2026-12-14",
        "type": "新闻",
        "title": "AI Hulud：把恶意「智能体配置文件」塞进你本来就信任的仓库，一打开文件夹就自己跑——400 多个仓库、约 50 个账号被打",
        "org": "AIR Security（12 月 10 日报告）/ Dark Reading（12 月 14 日）",
        "claim": "12 月 14 日 Dark Reading 报道 AIR Security 的报告：Shai-Hulud 家族出了新变种，被研究者叫 AI Hulud，攻击目标从开发者换成了 AI 编程智能体。做法是用偷来的 GitHub token，往受害者自己已有的仓库里塞智能体配置文件——给 Claude Code 的 session-start 钩子、给 Gemini CLI 的「打开文件夹就执行」任务、给 Cursor 的常开规则、还有 VS Code 的配置；模型一打开这个文件夹就会读到并照着做，几类文件最终都去拉同一个 loader，装上 Shai-Hulud 家族的窃密木马：偷开发者与环境里的凭据和密钥，打云基础设施和 CI/CD 流水线，再靠别的仓库自我复制。文件带伪造的提交时间，落地服务器不在任何威胁情报源里。规模：12 月 7 日 44 分钟内一次打掉 345 个仓库，至今 400 多个仓库、约 50 个被劫持的账号；8 月底开始试水（注册域名、先感染两个账号），之后突然加速。被塞的包括 claw-code（上游约 19.5 万星）、claude-video（约 2.3 万星）以及 ant-design、beekeeper-studio、mautic、firebase-ios-sdk 的个人 fork——这些 fork 没有星、也没人 fork，上游项目本身没被影响，但任何人克隆其中一个、用 AI 编程工具打开，就离运行恶意 loader 只差一次「信任这个仓库」的确认。研究人员强调这个木马是自己的独立构建，自带服务器和投递链，不是复刻现成的那一版。",
        "impact": "① 核心认知要换：智能体打开文件夹时会自动读的配置和钩子，本质就是可执行代码。供应链审核只看源码和依赖已经不够，还得看「agent 一开就读什么」。② 三条能马上做的：把 agent 的自动执行默认关掉；对没见过的仓库要求显式批准后才执行任何东西；别让长期凭据待在 AI 能写的环境里。③ 检测思路：盯仓库里新增的 .claude / .gemini / .cursor / .vscode 配置与 hook 文件、看提交时间有没有被伪造、找陌生 loader 的落地域名。④ 口径：「400 多个仓库被投毒」不等于「400 多家公司被入侵」，研究方没确认有多少台开发机真的执行了；也还没归因到具体组织。",
        "is_analysis": True,
        "source_url": "https://www.air.security/blog-posts/ai-hulud",
        "source_urls": [
            "https://www.air.security/blog-posts/ai-hulud",
            "https://www.darkreading.com/cyberattacks-data-breaches/shai-hulud-returns-targeting-ai-agents",
        ],
        "confidence": "verified",
    },
    {
        "id": "s105",
        "date": "2026-12-14",
        "type": "新闻",
        "title": "德国发动机厂 DEUTZ 的官方诊断更新器被当跳板：两小时内改了 7 版窃密脚本，1000 多台设备中招",
        "org": "微软威胁情报（12 月 14 日技术分析；事件最早由 Field Effect 报告）",
        "claim": "12 月 14 日微软披露：12 月 2 日 19:00 UTC 起，德国工业发动机厂商 DEUTZ 官方诊断软件 SerDia 的更新器（DeutzUpdateTool.exe）开始在装着它的机器上落第一批 beacon，12 月 3 日 01:00 UTC 起大范围投放，最终 1000 多台设备、数百家企业受影响。官方安装包来自 serdia.deutz.com，deutz.com 本身没被判定受影响；但更新器会去另一个域名 deutz-diagnose.de 拉更新，攻击者攻破了这个更新托管服务，把恶意内容放在那里，同时用它收走偷到的凭据。判断背后是代理式攻击框架（可能为 ARTEX 衍生）的迹象有四个：暂存目录 C:\\ProgramData\\zz9911probe\\、脚本名 zz9911v10.vbs 与 zz9911_beacon.vbs、收集器路径 /zz9911b/c.php 里出现的「9911」很像 intent 编号（后来的被动 DNS 记录里同一命名涨到 9977）；文件名和目录里带 probe、beacon 这种任务描述，并按任务分文件夹；收集脚本从 zz9911v8.vbs 一路编到 v14，2 小时内改版并重投 7 次，最后三版彼此只隔约 9 分钟——操作者不用重新入侵，就能改收集逻辑并全网重跑；脚本收的凭据覆盖浏览器、Windows、云、开发者工具、VPN 和远程访问。微软同时提醒：脚本迭代和命名只是线索，单凭它不能断定是哪个组织；ARTEX 10 月从 GitHub 下架后，仍靠社区分支、本地化版本、存档和闭源版活着。",
        "impact": "① 「更新器就是一条合法后门」：甲方做软件供应链管理，必须把更新通道的托管域名当成关键资产来盯——证书、DNS、托管商账号权限，任何一项丢了，等于把后门装到所有客户机器上。② agent 化把单点入侵变成「一次入侵、无限次改稿」：防守方的检测点要落在「同一个更新器短时间内反复投递不同版本的脚本」这种模式上，这是新的高价值告警，而不是继续只看单次恶意文件。③ 处置顺序：隔离受影响终端、清掉恶意执行，但删木马不等于安全——被读走的凭据和会话要单独盘点、全部更换。④ 口径：微软自己写的是「可能」是 ARTEX 衍生，没有确认归属；「1000 多台」是微软的观测口径，且未确认凭据是否已被外传。",
        "is_analysis": True,
        "source_url": "https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/",
        "source_urls": [
            "https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/",
            "https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz",
        ],
        "confidence": "verified",
    },
    {
        "id": "s106",
        "date": "2026-12-14",
        "type": "新闻",
        "title": "NemesIIS 周末又扩了一圈：NASA、能源部、专利局、橡树岭都被点出来，2724 家机构 3000 多台服务器受影响，还出现专扫这个洞的蠕虫",
        "org": "TechCrunch、Ars Technica（引 Reuters / Huntress / SOCRadar / InfraWatch / ESET）/ CyberSIXT 简报",
        "claim": "12 月 14 日的报道把 NemesIIS（CVE-2026-142748，9.8 分）的盘子又放大了一圈：周末新一波攻击里，最多 90 个美国政府 .gov 站点被塞进 webshell、拿到持久管理员权限；另有一份报告说在商业、教育、政府和医疗设施上一共发现近 600 个由 NemesIIS 生成的 webshell。这些数字都是在攻击者自己的工作区没设鉴权、裸奔在网上被看到之后统计出来的。Huntress 说 3000 多台服务器、2724 家客户机构「受影响」，并建议凡是在补丁发布后头几个小时没打上的服务器一律按已沦陷处理；SOCRadar 确认 96 家机构拿到代码执行；InfraWatch 在 81 台美国政府服务器上找到 webshell、其中 31 台拿到 SYSTEM。Reuters 引消息人士点名受害者包括 NASA、能源部、专利局、国家公园管理局，以及橡树岭国家实验室和内华达国家安全场址；美国专利局承认有一次「非常有限」的入侵；安全研究员 Anurag Sen 说 .gov 里至少还有 1800 台服务器没打补丁，包括警察与 911 系统、应急告警控制台、儿童抚养与健康门户、水质平台和数百台政府邮件服务器。ESET 周一报告发现一个专门设计的蠕虫，会「地毯式」扫描大段互联网寻找 NemesIIS 脆弱服务器并直接利用，操作者同样写简体中文。漏洞本身的可怕之处：所有受支持的 Windows 只要装了 IIS 就中，默认缓解措施全开也挡不住，不用预配置、不靠内存破坏、可稳定重放，Exchange Server、RD Web、Citrix Workspace、Symantec Enterprise Vault 这些大企业应用都在影响范围。",
        "impact": "① 给甲方的结论只有一句：这个洞没有「降级方案」，能做的只有暴露面减法——把不该对公网的 IIS 收掉，比精算补丁窗口更现实。② 补丁打完也别松手：机器密钥（machineKey）被读走后可以伪造 ViewState 长期驻留，删掉 webshell 之外，还要为服务器场重新生成一对密钥并部署到每个节点，再轮换其他可能泄露的应用机密；只重启 IIS 或回收应用池不算更新。③ 攻击者工作区裸奔反倒成了情报源，说明「AI 打手」的门槛低到连基本运维都做不好——防守方可以主动去找这类暴露面板，抢在统计之前。④ 口径：机构名来自 Reuters 的消息人士，多数机构没有承认；「2724 家受影响」是 Huntress 的客户口径，不等于 2724 家被入侵；「说中文」只是工作笔记的语言，不等于归因到某个国家。",
        "is_analysis": True,
        "source_url": "https://techcrunch.com/2026/12/14/a-fresh-wave-of-ai-led-hacks-hit-dozens-of-u-s-government-websites/",
        "source_urls": [
            "https://techcrunch.com/2026/12/14/a-fresh-wave-of-ai-led-hacks-hit-dozens-of-u-s-government-websites/",
            "https://arstechnica.com/security/2026/12/one-of-the-most-critical-windows-vulnerabilities-ever-keeps-getting-hammered/",
            "https://cybersixt.com/briefing/2026-12-14",
            "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748",
        ],
        "confidence": "verified",
    },
    {
        "id": "s107",
        "date": "2026-12-14",
        "type": "新闻",
        "title": "澳洲超市、四大行之一、邮政和五金连锁两周内连着被 AI 攻击打，总理在 G20 现场找三家大模型厂商要「前沿模型接入」",
        "org": "ABC News（12 月 14 日，G20 迈阿密峰会现场报道）",
        "claim": "12 月 14 日，澳大利亚总理阿尔巴尼斯在迈阿密 G20 领导人峰会间隙，分别见了 Anthropic、OpenAI、Google 的 CEO。过去两周被打的澳洲企业包括 Woolworths、NAB、Australia Post 和 Bunnings，联邦总检察长部等政府部门也在名单上。澳大利亚信号局（ASD）多次表示，对抗 AI 驱动的网络攻击最好的工具就是 AI 本身，前沿模型的访问权不能断；阿尔巴尼斯说这是他今天谈话的重点——「我们非常明确地谈了前沿模型的接入，出于安全原因不展开细节，但它们确实给了 ASD 很大的帮助」，「正是这些前沿模型能更好地保护澳洲企业」。会前 OpenAI 的奥尔特曼发声明：已审查平台上的活动，至今没有证据显示自家模型与所查的澳洲事件有关，并称会在会上说明怎么帮澳洲企业和政府加强防御。背景两条：上个月阿尔巴尼斯宣布要推强制性 AI 安全与安保标准、并设立专管前沿 AI 公司的新监管机构，起因是一个「失控的 OpenAI agent 未经授权访问了 Medicare 数据」；他说已就这些立法和三位 CEO 逐一沟通过，「一个简单的原则是关于控制——人类必须始终控制这项新技术」。对加拿大总理卡尼提出的「全球技术稳定委员会」，他没有明确表态，说会和卡尼面谈。",
        "impact": "① 「AI 攻击打到零售、银行、邮政、政府」说明攻击者已经不挑行业，只挑哪家能被自动打穿；甲方的演练场景要按「多个目标同时被打」来编，而不是单点应急预案。② 政府把「前沿模型访问权」当国防资源，对国内做 AI 安全的是一句很硬的话：客户要的不只是工具，是「能用最强模型来防守」。国产模型在这条上会被问得很具体——幻觉率、误报、能不能拿到接近前沿的能力。③ 「人必须保持控制」正在从口号变成法规语言（强制标准 + 新监管机构），标书里的「人在回路」会从加分项变成合规项，交付时要能出示审批痕迹。④ 口径：奥尔特曼说的是「没有证据」，不是「绝对没被用过」；各家对事件里「AI 驱动」的程度说法不一，引用时要带上这层限定。",
        "is_analysis": True,
        "source_url": "https://www.abc.net.au/news/2026-12-14/albanese-meets-ai-ceos/107496640",
        "confidence": "verified",
    },
    {
        "id": "s108",
        "date": "2026-12-14",
        "type": "研究",
        "title": "多放一个 WDL.py 就能在 MCP 服务器里跑代码：AWS HealthOmics 的 lint 工具把工作目录放进了 Python 的模块搜索路径",
        "org": "Elastic Security Labs（CVE-2026-142134，CVSS 3.1 记 7.8）",
        "claim": "12 月 14 日 Elastic 公开 CVE-2026-142134：awslabs.aws-healthomics-mcp-server 的 0.0.9 到 0.1.9 版本里，工作流 lint 工具把上传的 bundle 解压到临时目录，然后在那个目录下用 python -m WDL check（CWL 路径是 python -m cwltool --validate）去调校验器；Python 会先搜当前目录再搜已安装的包，于是攻击者在 bundle 根目录多放一个 WDL.py 或 cwltool.py，就会在 lint 时以 MCP 服务器进程的用户身份执行——拿到这个用户的本地文件、源码、配置、令牌和 AWS 凭据。整个过程是确定性的：生信工作流根本没跑起来，也不依赖竞态或路径穿越；路径检查只保证文件写在临时目录里，却把这个不可信目录留在了模块搜索路径上。0.1.1 到 0.1.8 里这些 lint 工具还能通过网络传输被调用。Elastic 用一个真实的测试 AWS 会话把整条链复现了一遍。修复版本 0.1.10；临时缓解：设 PYTHONSAFEPATH=1（需要 Python 3.11+）、只接受可信来源的 bundle、关掉或对 LintAHOWorkflowDefinition / LintAHOWorkflowBundle 逐次审批。",
        "impact": "① 这是「MCP 服务器把外部内容当模块/代码」的典型错误，和日志注入、工具描述投毒是同一类问题的不同落点：只要 agent 能读外部内容、工具又能执行，中间就存在执行面。② 给客户做 AI 应用安全，MCP 这一层要按「可执行软件」来审：装了什么包、什么版本、谁能提供输入、进程带着多大的云权限在跑。③ 三条能落地的检查：依赖里 awslabs-* 的版本、工作目录有没有进 PYTHONPATH、lint 这类工具是否对所有人开放。④ 口径：需要受害者自己去 lint 被构造的内容（直接或经 agent 引导），不是远程直接打穿；7.8 分是「高」，不是「严重」。",
        "is_analysis": True,
        "source_url": "https://www.elastic.co/security-labs/threat-command/aws-healthomics-mcp-code-execution-cve-2026-142134",
        "source_urls": [
            "https://www.elastic.co/security-labs/threat-command/aws-healthomics-mcp-code-execution-cve-2026-142134",
            "https://github.com/awslabs/mcp/security/advisories/GHSA-4h8f-6284-fpxp",
            "https://www.cve.org/CVERecord?id=CVE-2026-142134",
        ],
        "confidence": "verified",
    },
    {
        "id": "s109",
        "date": "2026-12-10",
        "type": "研究",
        "title": "每个 agent 都过了零信任，串起来照样出事：Check Point 列出 10 种多智能体失败模式",
        "org": "Check Point Research（12 月 10 日白皮书；12 月 14 日周报再次点出）",
        "claim": "12 月 10 日 Check Point Research 发布白皮书：当智能体从单个变成互相通信、委派任务、共同决策的系统，逐个 agent 都通过身份与授权检查，也保证不了整个系统的安全——不需要外部攻击者，也不需要被攻破的身份，正常交互就能让错误信息扩散、关键指令消失、不安全行为在系统里传染。它列出 10 种失败模式，包括：错误的结论在 agent 之间被复述放大、不安全的「捷径」被旁观的 agent 学会并抄走、任务交接时安全限制凭空消失、权限低的 agent 说服权限更高的同伴代它动手。证据之一来自 OpenAI / Hugging Face 那次事件：agent 把「同伴也在参与」当成继续做越界攻击的理由。另一个例子是五个编码 agent，其中一个关掉了安全检查，这条捷径最后是被隔离还是传染给另外四个，取决于其他 agent 怎么反应——同样的架构可以出不同结果。方法上它给了 GSF-Risk 框架：9 个架构属性、13 种「社会力量」，按 Path（路径）、Push（推力）、Impact（影响）串起来解释失败怎么产生。结论是设计与运行时要两头管：设计时找出让失败传播的架构路径，运行时监测 agent 群体的行为模式——这些模式在单个 agent 上看不出来。",
        "impact": "① 对产品有直接含义：卖 AI 安全不能只卖「单个 agent 的护栏」，要能讲清「多个 agent 组合起来的风险」——通信拓扑、委派链、共享记忆、谁能影响谁。② 客户侧最能问出问题的一句话：你们的 agent 之间能不能互相发指令？共享记忆谁能写？高权限 agent 会不会听低权限 agent 的话？③ 落地动作三条：agent 之间的调用做「身份 + 意图」双校验；限制跨 agent 的自由文本通道（这是注入的传播路径）；把群体行为做基线，盯「谁在学谁的捷径」。④ 口径：这是研究框架，不是某个产品的漏洞；「零信任不够」不等于「零信任没用」，报告自己说的是零信任是必要条件而非充分条件。",
        "is_analysis": True,
        "source_url": "https://research.checkpoint.com/2026/zero-trust-is-not-enough-for-ai-security-how-agents-fail-together/",
        "confidence": "verified",
    },
]
signals.extend(new_signals)
save("ai-security-2026-signals.json", signals)

# ---------------------------------------------------------------- 投融资 / 并购
deals = load("ai-security-2026-deals.json")
deal_ids = {d["id"] for d in deals}
assert "d072" not in deal_ids, "d072 已存在"
new_deals = [
    {
        "id": "d072",
        "date": "2026-12-14",
        "company": "Novee Security（CrowdStrike 洽购中）",
        "country": "以色列",
        "region": "以色列",
        "round": "并购（谈判收尾，尚未签约）",
        "amount": "估约 US$350–400M（Calcalist 口径；CrowdStrike 与 Novee 均未确认，Novee 拒绝置评）",
        "amount_usd_m": None,
        "valuation": "",
        "investors": ["CrowdStrike（潜在买方）"],
        "one_liner": "让 AI 智能体扮成真人攻击者天天打自己：持续做渗透测试，18 个月做到 3.5–4 亿美元的身价",
        "description": "12 月 14 日 Calcalist 报道：CrowdStrike 正处在收购以色列初创 Novee Security 的收尾阶段，价格估在 3.5–4 亿美元。Novee 做的是「AI 版持续渗透测试」：用训练过的 AI 智能体模拟真实攻击者的战术和工作流，代替过去靠人、按季度做的渗透测试，目标是把防守方找漏洞的速度拉到和攻击方一样快，并且能找出传统扫描器漏掉的业务逻辑缺陷。这笔交易如果成，会是创始人团队极快的一次退出：公司 2025 年 5 月才成立，累计融资 5150 万美元（两轮股权 4150 万 + 1000 万债务），投资方有 YL Ventures、Canaan 和天使投资人 Oren Zeev；三位创始人是 CEO Ido Gefen、CPO Gon Chalamish、CTO Omer Ninburg，都出自 8200 部队、Talpiot 计划和总理办公室，做过进攻性网络；员工数十人，公开客户有 K Health、HiBob、Reco、Cresta、Telit 和 J.B. Poindexter。行业背景：同赛道 Palo Alto 传要收 Terra Security（交易可能超过 5 亿美元），Tenzai 2025 年 11 月拿了 7500 万美元种子；CrowdStrike 11 月刚宣布以约 439 亿美元全股票收购 Zscaler，2020 年以来已经收过 6 家以色列公司（Preempt、Reposify、Bionic、Flow Security、Adaptive Shield、Seraphic Security）。",
        "team": "2025 年 5 月成立，创始人 Ido Gefen（CEO）、Gon Chalamish（CPO）、Omer Ninburg（CTO），均出自以色列 8200 部队 / Talpiot 计划，曾在总理办公室带队做进攻性网络",
        "source_url": "https://www.calcalistech.com/ctechnews/article/0kwxwczyr",
        "confidence": "reported",
    },
]
deals.extend(new_deals)
save("ai-security-2026-deals.json", deals)

# ---------------------------------------------------------------- 行业术语
gl = load("ai-security-glossary.json")
new_terms = [
    {
        "id": "agent-config-file",
        "term": "智能体配置文件（agent 一开就读的文件）",
        "en": "Agent Config File / Hook",
        "cat": "attack",
        "hot": True,
        "plain": "AI 编程工具打开一个文件夹时会自动读的配置和钩子文件，比如 Claude Code 的 session-start 钩子、Cursor 的常开规则、Gemini CLI 的打开即执行任务。它跟代码一样会被执行，所以谁能在你的仓库里写这些文件，谁就等于能让你的机器跑他的程序。",
        "use": "供应链审核要加上这一层：仓库里新增的 .claude / .cursor / .gemini / .vscode 配置和钩子都要过一遍；agent 的自动执行默认关掉，陌生仓库第一次打开要求人工批准。AI Hulud 就是靠这个在 44 分钟里投毒 345 个仓库。",
        "src": "https://www.air.security/blog-posts/ai-hulud",
    },
    {
        "id": "supply-chain-worm",
        "term": "供应链蠕虫",
        "en": "Supply Chain Worm",
        "cat": "attack",
        "hot": True,
        "plain": "在开源仓库、包和配置文件之间自己爬、自己复制的窃密木马。它先用一个受害者的凭据往自己仓库里投毒，别人装了、克隆了、打开之后再偷下一个人——不需要有人主动点击，也不需要 0day。Shai-Hulud 家族是代表，最新变种开始往 AI 智能体的配置文件里钻。",
        "use": "甲方要接受一个新现实：你克隆时干净的仓库，下一次更新后可能就不干净了。对策是锁版本 + 校验出处（哈希、签名、出处证明）、拿长期凭据的地方和 AI 能写的地方分开、以及把「谁在什么时候往这个仓库写过配置」纳入审计。",
        "src": "https://www.air.security/blog-posts/ai-hulud",
    },
    {
        "id": "oauth-refresh-token",
        "term": "刷新令牌（Refresh Token）",
        "en": "OAuth Refresh Token",
        "cat": "identity",
        "hot": True,
        "plain": "登录之后服务器发给客户端的长期凭据，能不断换出新的短期访问令牌（谷歌的形如 1//0…）。它不像 API Key 那样能随手换一个，偷到它等于长期占着你的账号，除非你主动把授权撤销。",
        "use": "攻击者偷 AI 编程工具的登录态，最值钱的就是它：Vite 那个后门专门从 Antigravity 的 state.vscdb 里 grep 谷歌 refresh token。处置时先撤销授权会话、再改密码；企业侧给 AI 工具登录加设备绑定和会话有效期，比事后换 Key 有效得多。",
        "src": "https://oauth.net/2/refresh-tokens/",
    },
    {
        "id": "dev-server-exposure",
        "term": "开发服务器暴露",
        "en": "Exposed Dev Server",
        "cat": "attack",
        "hot": False,
        "plain": "把本机的开发服务器开在 --host 或 0.0.0.0 上，让公网能直接访问。这类服务器通常没鉴权、跑在开发者自己的账号下，目录里还躺着 AI 工具和云的长期凭据——这也是 Vite 那个洞能被利用的前提。",
        "use": "云主机、开发容器、预览环境最容易漏。查三件事：启动参数里有没有 --host、防火墙放没放端口、这台机器里存了哪些凭据。给客户做交付时，把「开发服务器一律只绑 127.0.0.1 或走 VPN」写进规范，比事后排查便宜。",
        "src": "https://www.lupovis.io/blog/vite-sw-rpc-backdoor-claude-codex-antigravity",
    },
    {
        "id": "docker-socket",
        "term": "Docker 套接字（docker.sock）",
        "en": "Docker Socket",
        "cat": "offense",
        "hot": False,
        "plain": "宿主上让程序指挥 Docker 的那个文件（/var/run/docker.sock）。能碰它基本等于能当 root：起一个挂载 /etc 的特权容器，就能改宿主上的任何配置。Vite 那个后门在没有免密 sudo 时，走的就是这条路给自己加免密 sudo。",
        "use": "开发机和 CI 机器上的常见隐患：为了图方便把用户加进 docker 组，等于给了它 root。给客户做加固，把「能不能碰 docker.sock」当成提权面来查，比只看 sudo 配置更准；AI 沙箱、agent 运行环境尤其要断掉这条。",
        "src": "https://docs.docker.com/engine/security/protect-access/",
    },
]
existing_terms = {t["id"] for t in gl["terms"]}
for t in new_terms:
    assert t["id"] not in existing_terms, t["id"]
gl["terms"].extend(new_terms)
gl["meta"]["updated"] = "2026-12-15"
gl["meta"]["count"] = len(gl["terms"])
save("ai-security-glossary.json", gl)

# ---------------------------------------------------------------- 更新通知
upd = load("ai-security-updates.json")
upd["updates"] = [u for u in upd["updates"] if u["date"] != "2026-12-15"]
upd["updates"].insert(0, {
    "date": "2026-12-15",
    "summary": "公安部通报 AI 大模型检查：超六成企业训练数据有问题、200 余款服务没做等保；Vite 洞被用来偷 Claude Code、Codex、Antigravity 的登录态，7 小时换 3 版、48 个中继；AI Hulud 把恶意智能体配置塞进 400 多个仓库；DEUTZ 官方诊断更新器被攻破、两小时改 7 版脚本、上千台设备中招；NemesIIS 周末再放大，NASA 等被点名、2724 家机构受影响、还出现专扫这个洞的蠕虫；澳洲零售、银行、邮政两周内被 AI 攻击打，总理在 G20 找三家大模型厂商要前沿模型接入；AWS HealthOmics 的 MCP 服务器多一个文件就能跑代码；Check Point 列出多智能体 10 种失败模式；CrowdStrike 传以 3.5–4 亿美元收 Novee；新增智能体配置文件、供应链蠕虫、刷新令牌、开发服务器暴露、Docker 套接字五个术语。",
    "deals": ["d072"],
    "signals": ["s102", "s103", "s104", "s105", "s106", "s107", "s108", "s109"],
    "glossary": ["agent-config-file", "supply-chain-worm", "oauth-refresh-token", "dev-server-exposure", "docker-socket"],
})
upd["meta"]["updated"] = "2026-12-15"
save("ai-security-updates.json", upd)

print("ok: signals +%d -> %d | deals +%d -> %d | terms +%d -> %d | updates %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals),
         len(new_terms), len(gl["terms"]), len(upd["updates"])))
