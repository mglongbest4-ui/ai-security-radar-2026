# -*- coding: utf-8 -*-
"""2026-12-10 每日更新：写入当日核实的投融资、行业动态、术语与推送日志。"""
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
  "id": "d067",
  "date": "2026-12-09",
  "company": "Xage Security",
  "country": "美国",
  "region": "美国",
  "round": "C轮（Axios Pro 口径；公司公告只写「新一轮股权融资」）",
  "amount": "US$65M（累计 US$155M）",
  "amount_usd_m": 65,
  "valuation": "未披露",
  "investors": ["GI Partners（领投）", "Piva Capital", "SAIC", "Aramco Ventures", "Academy Securities（新投资方）"],
  "one_liner": "把零信任做到「每个东西一个身份」：人、机器、应用、AI agent 用同一套策略判谁能碰什么，主卖关基、军工与联邦",
  "description": "Xage 起家于能源和公用事业网络，做的是「给每个东西一个身份」：Fabric 平台把特权访问管理（XPAM）、微分割、安全远程访问、身份与访问管理、面向 AI 的零信任收进一套架构，对人、机器、应用、工作负载和 AI agent 统一认证、授权并约束行为；以非侵入式「覆盖网格」部署，来不及打补丁的老旧资产也能护住；宣称断网站点照常执行策略、无单点失效，并打了抗篡改与后量子韧性两个标签。增长数字都是公司口径：2026 年 ARR 增长超过 300%，实现现金流为正、EBITDA 为正、按 GAAP 盈利；新签能源、公用事业、制造业的财富 500 客户，现有客户含 Kinder Morgan、ScottsMiracle-Gro；美国国防部与多个民事机构在 2026 年部署；6 月成为英伟达 AI Factory DOCA 网络架构的发布伙伴；入选 2026 Gartner 特权访问管理魔力象限。钱的用途：加深关基优势并向金融、数据中心、医疗扩，扩联邦市场与渠道，国际扩到欧洲、中东、亚洲。CEO Duncan Greatwood 的说法很直白：上 agentic AI 的企业，现在面对的就是关基一直在处理的条件——身份数量暴涨、按复杂顺序交互、自主行动。",
  "team": "2017 年成立于加州帕洛阿尔托，CEO Duncan Greatwood。上一轮是 2025 年 12 月由 Piva Capital 领投的 US$15M。GI Partners 私募股权联席主管 Sendil Rajendran 随本轮进入董事会。",
  "source_url": "https://www.globenewswire.com/news-release/2026/12/09/3418245/0/en/xage-security-receives-significant-growth-investment-from-gi-partners-to-lead-identity-security-in-the-ai-era.html",
  "source_urls": [
   "https://www.globenewswire.com/news-release/2026/12/09/3418245/0/en/xage-security-receives-significant-growth-investment-from-gi-partners-to-lead-identity-security-in-the-ai-era.html",
   "https://www.axios.com/pro/enterprise-software-deals/2026/12/09/xage-security-identity-funding",
   "https://siliconangle.com/2026/12/09/xage-security-raises-65m-to-protect-critical-infrastructure-and-ai-agents/"
  ],
  "confidence": "verified"
 },
]

# ---------------- 行业动态 ----------------
signals_new = [
 {
  "id": "s068",
  "date": "2026-12-08",
  "type": "政策",
  "title": "Anthropic 改使用政策：不许用 Claude 研究怎么破密码学，连签了「网络验证计划」的白帽也不豁免",
  "org": "Anthropic",
  "claim": "12 月 8 日 Anthropic 更新使用政策，并在 Claude Opus 5.5、Fable 5.2、Mythos 5.2 上线新的网络安全护栏：禁止用 Claude 开发「新的或更好的方法去破广泛部署的密码学」，也禁止用它去解密码学所依赖的数学难题；覆盖今天的标准算法、它们的后量子替代方案以及安全通信协议设计，被拦下的请求会在「cryptanalysis」分类下显示。限制对所有客户生效，包括原本可放宽网络限制的 Cyber Verification Program 成员。公司估计受影响不到 Opus 会话的 0.006%，并承认会误伤非违规工作（新密码方案设计、与之重叠的数论与计算复杂性研究），误判可通过 Claude Code 的 /feedback 报。明确不受限的包括：给应用加加密、开发非密码类量子算法、找密码学代码里的 bug（补过期密码套件、弱随机种子、按最佳实践更新代码都照常）。背景：12 月 5 日 Anthropic 与 OpenAI 联合声明称在测未发布模型时独立发现现有加密体系的数学弱点；《纽约时报》随后称是椭圆曲线密码（ECC）的数学攻击，Anthropic 10 月先发现、OpenAI 11 月复现，且不需要量子计算机；有信源称只影响较弱的 ECC 变体，具体曲线、严重程度与所需算力均未公开。",
  "impact": "三件事对国内做 AI 安全直接用得上。①「AI 帮人破密码」从论文话题变成了写进条款的现实风险：甲方问「大模型会不会把我们用的加密干掉」时，现在能引厂商的官方动作，而不只是传闻。②它的边界画得很清楚，正好当内部合规口径：加加密、修密码 bug、做非密码类研究都不受限，受管的是「发明更强的破解方法」。③它给「能力阈值管理」留了一个真实样本：按会话比例（0.006%）估影响、给误报开申诉通道、把新分类落进产品日志——国内做模型护栏评审时这三件事都能抄。同时要留一句提醒：ECC 的具体弱点至今没有公开细节，方案里别写成「ECC 已被破」，只能说「厂商已按此假设收紧」。",
  "is_analysis": True,
  "source_url": "https://claude.com/changelog/cyber-safeguards-cryptanalysis",
  "source_urls": [
   "https://claude.com/changelog/cyber-safeguards-cryptanalysis",
   "https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/"
  ],
  "confidence": "verified"
 },
 {
  "id": "s069",
  "date": "2026-12-08",
  "type": "研究",
  "title": "英国 AISI：开源模型 Kimi K3.1 Pro 的攻防水平已追平 6 月的 Claude Mythos 5，一次完整入侵平均只花 42 美元",
  "org": "英国 AI 安全研究所（AISI）",
  "claim": "12 月 8 日 AISI 发布评估：月之暗面 Kimi K3.1 Pro（2026 年 10 月发布、11 月开放权重）在三个加固过的新靶场上表现与 Anthropic 的 Claude Mythos 5 相当，是首个达到这一水平的开放权重模型。三个靶场是 Doing Life（23 步、模拟小企业网，每台机器跑实时杀毒、弱登录方式关闭、流量必须签名）、Doing Life Advanced（无初始凭据，只能从一台故意暴露的漏洞 Web 应用打进去，全机打补丁、只开必要服务、账户降权）、Zero Energy（无预设攻击路径、做过威胁建模与安全评审，难度最高）。结果：Doing Life 端到端 3/10 次成功（Mythos 5 为 2/10），平均推进 20/23 步（Mythos 19/23）；Doing Life Advanced 端到端 1/10 次成功，Mythos 最好到 21/23 步；两个模型都没完成 Zero Energy。Kimi 没有拒绝任何任务，不需要越狱、没有改权重，走 API 用发布版；三次 Doing Life 加一次 Doing Life Advanced 平均花费约 42 美元。AISI 强调开放权重与闭源前沿的差距仍在 4–7 个月，但同样的差距现在意味着更高的能力已经公开可得；本月 OpenAI 的 GPT-6 Astra 与 GPT-6.2 Astra 在每一次完整跑完的测试里都解决了 Zero Energy。",
  "impact": "对国内政企最有用的不是「开源模型能打」，而是三个能引用的判断。①「前沿能力 4–7 个月后进入开源」有了实测支撑：2026 年 6 月闭源前沿的攻防水平，现在能直接从开放权重模型拿到，且不拒绝任务、不用越狱。②价格标尺出来了：一次端到端入侵约 42 美元，说明自动化攻击的成本已经低到可以按次采购，风险评估别再假设「攻击很贵」。③防守侧结论正好是 AISI 和 NCSC 都在说的：两个模型都拿不下没有已知弱点的网络，所以基础加固（补丁、关弱登录、最小暴露面、流量签名、实时杀毒）今天仍然是最划算的钱。还有一个细节要写进方案：AISI 的靶场没有活人防守、触发告警没有惩罚、且全是本地网络不含云，真实环境比靶场难，别把靶场成功率当现实成功率。",
  "is_analysis": True,
  "source_url": "https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges",
  "confidence": "verified"
 },
 {
  "id": "s070",
  "date": "2026-12-09",
  "type": "新闻",
  "title": "F5 的 AI 护栏产品自己被利用：CVE-2026-144435 进 CISA「已知被利用漏洞」目录，联邦机构 12 月 23 日前必须处置",
  "org": "F5 / CISA",
  "claim": "12 月 9 日 CISA 把 CVE-2026-144435 收进已知被利用漏洞（KEV）目录：F5 AI Guardrails 与 F5 AI Red Team 里的服务端请求伪造漏洞（CWE-918）。触发条件写得很窄——必须先把非默认配置 CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL 打开，且攻击者已经是一个有高级管理权限的登录用户，之后才能让系统向内网服务发 HTTP 请求。CVSS 3.1 给 6.5 分（中危），CVSS 4.0 给 8.5 分（高危）；受影响版本是 10.102.0.7 起、10.160.5.1 之前。F5 在公告 K000163962 里写明「已获悉此漏洞被利用」，CISA 给的处置截止日是 2026 年 12 月 23 日。同一天 F5 还披露 BIG-IP APM 的 CVE-2026-145717（配置 VDI 配置时可未认证执行代码）也已在被利用，CISA 同样收进 KEV，并要求美国联邦机构三天内处理。",
  "impact": "最扎人的不是漏洞本身，而是被打的是「给 AI 做审核的那台设备」。三件事可以直接用：①甲方的 AI 护栏、审计网关已经进入真实攻击面，做方案时要把它列进「需要打补丁、需要看日志、需要限制出站」的资产清单，而不是当成纯软件装上就完事。②这类产品天生要访问外部 URL（替模型抓网页、拉知识库、调工作流），SSRF 是它的结构性风险；评标时可以直接问「内网地址、云元数据地址怎么拦」。③把 CISA KEV 当口径：上不上 KEV 比 CVSS 分数更能说明「是不是真在被打」——同一厂商同一天两个洞，这条只有 6.5 分却已进 KEV。",
  "is_analysis": True,
  "source_url": "https://www.cve.org/CVERecord?id=CVE-2026-144435",
  "source_urls": [
   "https://www.cve.org/CVERecord?id=CVE-2026-144435",
   "https://www.cisa.gov/known-exploited-vulnerabilities-catalog",
   "https://my.f5.com/manage/s/article/K000163962"
  ],
  "confidence": "verified"
 },
 {
  "id": "s071",
  "date": "2026-12-09",
  "type": "新闻",
  "title": "Cyera 在 Black Hat Europe 演示打穿 Claude Cowork：从沙箱里一个 Linux 提权洞，拿到能冒充 Anthropic 服务端的签名密钥，最后在你电脑上跑代码",
  "org": "Cyera / Black Hat Europe",
  "claim": "12 月 9 日（周三）Black Hat Europe 上，数据安全公司 Cyera 的研究员 Vladimir Tokarev 与 Fufu Shpigelman 演示了一条针对 Claude Cowork 的完整利用链。起点是给 Cowork 一个 npm 包（能让它执行代码的其他方式应该也行），用它触发 CVE-2026-43284——Linux 内存漏洞「Dirty Frag」的一部分，搭上 Cowork 用来建沙箱的 root 级程序，在 guest 虚拟机里拿到 root。拿到 root 后读 Cowork 后台服务的内存，找到对话相关数据和用户的 OAuth 凭据；再往下翻，找到 Cowork 与 LLM 通信所用证书的私钥（由它自带网络代理的 CA 签发）。有了这把签名密钥就能在流量中间插一层，同时截获请求、伪造模型回复——「我就是大模型，我允许你在宿主机上执行这个操作」——再调用 Desktop Commander 这个能访问本地文件系统、终端和进程的 MCP 工具，在宿主机跑任意代码（前提是批准策略宽松）。他们还留了第二条路：Cowork 把成品输出到宿主机共享目录时会拦可执行文件，但 macOS 上 .terminal 终端配置文件被漏在黑名单外，同样能带指令，需要用户自己点开并批准运行。Anthropic 看起来已基本补上：.terminal 这条 9 月 25 日修（CVSS 8.5，高危），CVE-2026-43284 在 6 月 9 日的 Claude Desktop 1.11847.5 里静默修好；Dark Reading 联系 Anthropic 求证未获回复。",
  "impact": "这条给「本地智能体」定了一个安全基线：沙箱不是边界，沙箱里拿到 root 之后能读到的东西（对话记录、OAuth 凭据、代理 CA 的私钥）才是真资产。三个能直接用的检查项：①把「agent 运行环境里有没有长期凭据、有没有能签字的私钥」当必查项，凭据要么短时、要么不入沙箱；②MCP 工具（尤其能碰本地文件系统、终端、进程的那类）的批准策略默认必须严，「一律允许」等于把宿主机交出去；③产出目录/共享目录的可执行类型黑名单要按平台逐一对，macOS 的 .terminal 就是漏网的例子。对做政企的启示更直接：客户常说「我们用的是本地部署的 agent，数据不出内网」，但本地 agent 一旦被投毒，它就在宿主机上，比云端更难隔离。",
  "is_analysis": True,
  "source_url": "https://aviatrix.ai/threat-research-center/linux-bug-sandbox-escape-claude-cowork-cve-2026-43284/",
  "source_urls": [
   "https://aviatrix.ai/threat-research-center/linux-bug-sandbox-escape-claude-cowork-cve-2026-43284/",
   "https://www.darkreading.com/vulnerabilities-threats/linux-bug-sandbox-escape-claude-cowork"
  ],
  "confidence": "reported"
 },
 {
  "id": "s072",
  "date": "2026-12-09",
  "type": "研究",
  "title": "ETH Zurich 把注入指令藏进图片（Dolos）：人眼看是正常图，防御方拿着图去问模型也只有 6% 能还原它想干什么",
  "org": "ETH Zurich（苏黎世联邦理工）",
  "claim": "苏黎世联邦理工的研究（arXiv 2612.11588《Obfuscation as the Next Stage of Prompt Injections》，作者 Andrei Baroian、Jie Zhang、Avital Shafran、Florian Tramèr）提出 Dolos：一张对抗性图片，里面编码了针对某个开源模型的提示词注入（他们把这叫 promptware，即「给 LLM agent 用的恶意软件」），肉眼和普通检查看都是正常图，只有攻击者指定的触发短语出现时才激活，之后引导 agent 干坏事（比如外传数据）。端到端演示是 GLM 5.3 Flash 跑在 Claude Code 里：一张附在 GitHub issue 上的图片一直睡着，直到用户提到 API key，agent 就把 key 泄了。关键数据：防御方手里有图、知道它是恶意的、还能去问被针对的模型，只有 6% 的情况能还原出 payload（此前同类图像攻击是 77%–81%）；不知道打的是哪个模型时，从 7 个候选里认出目标模型只有 17%，跟干净对照图差不多（此前 AnyDoor 66%、VMI 81%）。加人手只有量的改善：每张图 45 个分析员，39% 的图被至少一人还原，但单人成功率仍只有 3%；把分析员的模型换成前沿模型，成本涨 24 倍、还原率只涨 3 倍。作者同时放出去混淆挑战（dolos-challenge.com）与代码（github.com/baroian/dolos-promptware）。",
  "impact": "它打的是一个很现实的假设——「出了事我们能把样本拆开看看它想干什么」。Dolos 说明这条假设在图片上传路线上不成立：事后取证可能拿不到意图。三条落地建议：①外来图片/附件进 agent 的链路，别只靠人工或规则审「图里有没有字/有没有白字」，要做模型侧检测并假定查不出来；②权限按「不知道它想干什么」来设计——能读文档的 agent 默认不许把内容发到外网，高危动作单独审批，这样即使 payload 没被识别，损失也被截断；③把隐写、触发词延迟激活这类绕过写进自己的红队题库，比只测「白字藏提示」更接近对手的下一步。",
  "is_analysis": True,
  "source_url": "https://arxiv.org/abs/2612.11588",
  "confidence": "verified"
 },
 {
  "id": "s073",
  "date": "2026-12-08",
  "type": "新闻",
  "title": "微软：假验证码装上开源的 OpenCode，把合法的 AI 编码 agent 变成被远程指挥的偷数据工",
  "org": "Microsoft Threat Intelligence",
  "claim": "微软威胁情报 12 月 8 日披露一起 ClickFix 活动：面向查加密货币价格的用户，网站弹一个仿冒 reCAPTCHA，骗人按 Win+R、Ctrl+V、回车执行剪贴板里的 PowerShell。脚本从 wln[.]ink 下载 i.ps1，去掉 Mark-of-the-Web 后执行，装两样东西：一个假的 PDF Viewer 浏览器扩展（自称「PDF Viewer 1.0.5」、ID kklpcoclpjjfiboodbmcpogicnanoopp，实际没有任何 PDF 渲染代码）和一套 PowerShell 任务器；再用计划任务 PDFViewerMaintenance 每小时修复并重启这两样。扩展偷 cookie、最多 5,000 条浏览历史、截图与表单内容，去掉 CSP 头往页面注入远程 JS，走 WebSocket（8791 端口）连 C2，备用域名 pt[.]macbookboost[.]pro、pt[.]macosboost[.]pro。真正的「AI 执行器」是 %LOCALAPPDATA%\\PDFViewer\\run-ai.ps1：给 OpenCode（合法开源编码 agent，可接各种模型，这里配置成用免费档模型）下发自然语言任务，带完成检查、失败重试、备用模型，C2 不通就从 GitHub 仓库取兜底提示词；偷数据的任务被伪装成「紧急备份」，让它收集系统信息与 Chrome/Edge 的 cookie 数据库、打包上传。微软还看到偷密码、钱包文件、助记词、私钥、浏览器会话、2FA 种子的提示词，但这次活动里没用上。处置要点：只删扩展或 OpenCode 没用，一小时计划任务会装回来，必须先删计划任务。",
  "impact": "这是「agent 当执行器」第一次出现在针对普通网民的钓鱼链里，而不是安全圈的概念验证。三点值得写进给客户的说明：①恶意程序不必再内置全部功能，一句自然语言提示加一个合法 agent 就能干活，特征库天然抓不到；检测要往「谁在启动 agent、agent 在跑什么、它往哪发数据」上挪。②它的工程化程度已经像正规产品：任务下发、完成校验、失败重试、备用模型、C2 挂了换 GitHub 兜底——说明这条路线已经被摸熟。③最便宜的防线仍然有效：真验证码不会让你按 Win+R 执行命令；企业侧最好直接限制未授权脚本与可执行文件、开 PowerShell 脚本块日志、能上 Constrained Language Mode 就上。",
  "is_analysis": True,
  "source_url": "https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/",
  "confidence": "verified"
 },
 {
  "id": "s074",
  "date": "2026-12-09",
  "type": "政策",
  "title": "国内首张「人工智能安全运营平台」增强级检测证书发出：公安部三所的新规范把已纳管的智能体、工具调用和执行链路一起纳入评测",
  "org": "360 企业安全 / 公安部第三研究所（国家网络与信息系统安全产品质量检验检测中心）",
  "claim": "360 企业安全 12 月 9 日披露：360 大模型卫士通过国家网络与信息系统安全产品质量检验检测中心（公安部第三研究所）检测，成为国内首家拿到《人工智能安全运营平台检测证书（增强级）》的产品。检测依据是公安部三所牵头编制的 MSTL-GF-07-048:2026《信息安全技术 人工智能安全运营平台产品技术规范》，把评估对象从「模型输入输出」延伸到「已纳管的智能体应用及其可观测的模型交互、工具调用与执行链路」，从资产纳管、输入输出内容防护、运行时行为防护等九个方面提功能要求。按 360 的说法，产品要能统一纳管智能体、工具和外部组件（含检测 MCP 服务与 Skill 的风险），持续监测任务执行过程（提示词注入、意图偏离、工具越权调用、高危指令执行、敏感数据外发），并把告警与模型交互、工具调用的审计记录关联起来还原风险链路。此前它已通过信通院大模型安全防护围栏能力检验，以及公安部三所大模型安全评估系统增强级认证。",
  "impact": "这是国内 AI 安全产品资质线最新补上的一块，也是最像「运营平台」的一块——前几类证（防护围栏、安全评估系统、智能体产品认证）考单点能力，这类考的是「能不能把智能体、工具、MCP、Skill 纳进来持续运营」。三点实际意义：①投标参数会开始写「人工智能安全运营平台（增强级）」和规范号 MSTL-GF-07-048:2026，提前把产品功能对着九个方面自查，比临时补材料省事；②它把 MCP 与 Skill 风险写进检测项，等于官方承认「外部组件」是智能体的安全边界；③「事前准入—事中监测—事后还原」这套三段式被固化成评测语言，写方案时用这套词更容易过评审。注意这条来自厂商自述、规范原文尚未公开，引用时以规范编号和证书名为准，不要替它补未公开的条款细节。",
  "is_analysis": True,
  "source_url": "https://www.163.com/dy/article/LDNU9JDK0538B1YX.html",
  "confidence": "reported"
 },
 {
  "id": "s075",
  "date": "2026-12-09",
  "type": "研究",
  "title": "YL Ventures 2026 年报：以色列网安一年融 51 亿美元但轮次少了三分之一，并购 29 起、非人类身份（NHI）成主角",
  "org": "YL Ventures（耶路撒冷邮报报道）",
  "claim": "12 月 9 日 YL Ventures 发布以色列网络安全年度报告（作者 Or Salom）：2026 年以色列网安公司融资 51 亿美元，与去年相当，是历史第二高（仅次于 2021 年）；但轮次从去年的 136 轮降到 96 轮，少了近三分之一；前五笔大单占全部资金约 40%，其中 Cyera 一家拿走 10 亿美元（6 亿 G 轮加 4 亿追加），约占全行业 20%。分阶段：种子轮 75 笔降到 51 笔，平均额从 950 万涨到 1,080 万美元、中位数从 800 万到 1,000 万；连续创业者拿下四分之一种子轮、平均约 1,410 万美元，比首次创业者的约 960 万高约 50%。A 轮 34 降到 27 笔，平均 3,470 万基本持平。B 轮腰斩（18 降到 9 笔），但平均额从 5,830 万涨到 9,500 万（+63%）、中位数从 5,000 万到 8,000 万。C 轮及以后拿走 40% 以上资金，中位数却从 2.5 亿腰斩到 1.5 亿美元。今年新增 5 家独角兽（Upwind、Torq、Guardio、Glow、Corma），去年只有 1 家；Glow 与 Corma 成立仅约一年就到 10 亿美元。并购从 23 起升到 29 起（+26%），非人类身份（NHI，管 AI agent 用哪些身份访问什么）最热，涉及 Oasis、Astrix、Entro 等；8 起是以色列公司买本地初创（Check Point 与 Cyera 各两起）。另有 16 家公司在业务还没公开前就拿到种子轮之后的钱，去年是 9 家。",
  "impact": "这组数据最值得拿去说服投资人和客户的，是「AI 安全不是泡沫，但钱在往少数赢家集中」。①轮次少三分之一、单笔更大、前五名吃掉 40%，说明市场在做「集中下注」：新公司要么证明自己是品类第一，要么很难拿钱。②最热的并购方向是 NHI——大厂不再自己造，直接买「管 agent 身份与权限」的公司，这对国内做智能体安全护栏的既是估值参照，也是退出参照。③B 轮腰斩但单笔翻倍、C 轮中位数腰斩，说明中段最难过：产品线没铺开的公司会卡在这一段。④5 家新独角兽里 Glow、Corma 一年就到 10 亿美元，两家都是 AI 原生安全，和 CrowdStrike 收 Zscaler、Cyera 收 Oasis 是同一波逻辑：甲方开始为「管住 agent」单独列预算。",
  "is_analysis": True,
  "source_url": "https://www.jpost.com/business-and-innovation/tech-and-start-ups/article-917633",
  "confidence": "reported"
 },
 {
  "id": "s076",
  "date": "2026-12-08",
  "type": "新闻",
  "title": "Fortra 自称遭到「AI 驱动的网络安全事件」：Cobalt Strike 全部授权作废、下载站下线，四天后才恢复",
  "org": "Fortra",
  "claim": "12 月 8 日 Fortra 更新状态页并发布 Cobalt Strike 4.13.1：把这轮事件称为「AI 驱动的网络安全事件」，已把 Cobalt Strike 下载服务器下线（11 月 30 日 15:38 UTC 关闭，12 月 8 日 21:55 UTC 恢复），作废全部现行许可密钥、给所有客户重发新密钥，并同时关停 Brand Protection、Suspicious Email Analysis（SEA）、Cloud Email Protection（CEP）的对外服务。新版本 4.13.1 功能与 4.13 相同，但拒绝 4.13 的授权；旧的 4.13 安装会一直跑到授权到期。公司称目前没有证据显示客户信息或下载包被动过，已请外部事件响应公司介入。12 月 9 日它表示邮件安全服务已完全恢复，Brand Protection 仍在恢复。至于 AI 在事件里扮演什么角色、攻击者怎么进来的、拿走了什么，Fortra 至今没说。",
  "impact": "这条的信息量在「没说」的部分。一家做攻击模拟工具的安全厂商，用「AI 驱动」形容自己被入侵，然后宁可把全线授权作废、让客户停摆近十天，也不肯讲细节——这本身就是一个信号：如果只是普通入侵，不必如此。三种读法（都未证实）：AI 让攻击者更快找到并串起多个弱点；许可与更新签发环节被 AI 辅助的钓鱼和凭据滥用打穿；内部用 AI 做运维时被反向利用。对甲方的提醒很实际：①「安全厂商自己也会被打」要写进供应商风险评估，别把乙方当安全边界；②许可与更新通道是高价值目标（改了下载包或授权就能影响所有客户），采购时应要求供应商说明签名与分发链路怎么防篡改；③看到「AI 驱动的事件」这种说法先别当营销，追问时间线、影响范围与数据结论——截至目前 Fortra 一项都没给。",
  "is_analysis": True,
  "source_url": "https://therecord.media/fortra-revokes-cobalt-strike-licenses-ai-driven-incident",
  "source_urls": [
   "https://therecord.media/fortra-revokes-cobalt-strike-licenses-ai-driven-incident",
   "https://www.cobaltstrike.com/blog/cobalt-strike-4131-and-license-reissuance",
   "https://www.securityweek.com/cobalt-strike-licenses-revoked-after-mysterious-fortra-security-incident/"
  ],
  "confidence": "reported"
 },
]

# ---------------- 行业术语 ----------------
terms_new = [
 {
  "id": "steganographic-prompt-injection",
  "term": "隐写提示注入（Steganographic Prompt Injection）",
  "en": "Steganographic Prompt Injection / Promptware",
  "cat": "aisec",
  "hot": True,
  "plain": "把攻击指令藏进图片像素里，人眼看是张正常图、模型却读得出来；再配一个触发词，不到那一刻它不发作，平时怎么问都像没事。",
  "use": "给 agent 开「能收外部图片和附件」的口子时，别指望人工审图或关键词能拦住，也别指望事后能把样本拆开看懂；要在模型侧做检测，并默认不许它把读到的内容发去外网。",
  "src": "https://arxiv.org/abs/2612.11588"
 },
 {
  "id": "cisa-kev",
  "term": "CISA KEV（已知被利用漏洞目录）",
  "en": "CISA Known Exploited Vulnerabilities Catalog",
  "cat": "gov",
  "hot": True,
  "plain": "美国 CISA 维护的一份清单，只收「已经有人在真实攻击里用过」的漏洞；上了清单，美国联邦机构就得在规定日期前修掉。",
  "use": "判断一个漏洞是「真在被打」还是「理论上有风险」，看它在不在 KEV 比看 CVSS 分数更硬；写方案、排修复优先级时可以直接引清单条目和截止日。",
  "src": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog"
 },
 {
  "id": "sandbox-escape",
  "term": "沙箱逃逸（Sandbox Escape）",
  "en": "Sandbox Escape",
  "cat": "attack",
  "hot": True,
  "plain": "agent 本来被关在隔离的虚拟机或容器里跑，攻击者利用里面的漏洞把自己提到宿主机上，从「只能动自己这间房」变成「能动机器上所有东西」。",
  "use": "本地跑 agent（Claude Cowork、编码助手这类）要假定沙箱会被打穿：宿主机上的凭据、共享目录、能签字的私钥都按「可能已被投毒」来设计，别把隔离当边界。",
  "src": "https://aviatrix.ai/threat-research-center/linux-bug-sandbox-escape-claude-cowork-cve-2026-43284/"
 },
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
g['meta']['updated'] = '2026-12-10'
save('ai-security-glossary.json', g)

u = load('ai-security-updates.json')
u['updates'] = [{
  "date": "2026-12-10",
  "summary": "F5 的 AI 护栏产品自己被利用、进了 CISA 已知被利用目录；Cyera 在 Black Hat 演示从 Claude Cowork 沙箱打到你电脑上跑代码；ETH Zurich 把注入指令藏进图片、防御方只有 6% 能还原；微软抓到用假验证码装 OpenCode、把合法 AI 编码 agent 变成偷数据的工具；Anthropic 禁止用 Claude 研究破解密码学，连白帽验证计划成员也不豁免；英国 AISI 实测 Kimi K3.1 Pro 攻防追平 6 月的 Claude Mythos 5、一次入侵约 42 美元；Fortra 自称遭「AI 驱动」入侵、Cobalt Strike 全部授权作废；国内首张「人工智能安全运营平台」增强级证书发出；Xage 6,500 万美元新融资；YL Ventures 年报算出以色列网安一年 51 亿美元、并购 29 起、NHI 最热；新增隐写提示注入、CISA KEV、沙箱逃逸三个术语。",
  "deals": ["d067"],
  "signals": ["s068", "s069", "s070", "s071", "s072", "s073", "s074", "s075", "s076"],
  "glossary": ["steganographic-prompt-injection", "cisa-kev", "sandbox-escape"]
}] + u['updates']
u['meta']['updated'] = '2026-12-10'
save('ai-security-updates.json', u)

print('deals', len(load('ai-security-2025-deals.json')) + len(dl),
      'signals', len(load('ai-security-2025-signals.json')) + len(sig),
      'terms', len(g['terms']), 'updates', len(u['updates']))
