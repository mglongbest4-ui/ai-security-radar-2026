# -*- coding: utf-8 -*-
"""2026-12-18 每日增量：9 条动态（含 1 条政策）、1 笔融资、4 个术语、1 条更新记录。"""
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
new_signals = [
{
 "id": "s131",
 "date": "2026-12-17",
 "type": "新闻",
 "title": "美国司法部的紧急通知系统被 AI 攻击打进来：人手一个 webshell 的那波浪潮，这次命中了司法部",
 "org": "美国司法部（12 月 16 日对 Politico / Reuters 的声明）；Forbes 首发，BleepingComputer、The Register 12 月 16–17 日报道；Gambit Security 发现；SOCRadar、Huntress、Infrawatch 数据",
 "claim": "12 月 16 日美国司法部承认：一处「本来就在退役」的老系统被入侵，已经下线，正在调查，暂无重大服务中断——但没说数据有没有被偷、也没确认攻击者用没用 AI。这套系统是紧急情况下给司法部人员发通知用的。事情是这么露出来的：Gambit Security 在攻击者自己忘了关的 ARTEX 日志里发现了这次入侵——日志显示 12 月 10 日从这个系统里拷走了文件，其中包括据信装着政府雇员电话号码和短信内容的数据库；一位知情人士对 Forbes 说，有证据显示联邦执法人员的数据被拿走。放在一起看这波 NemesIIS（CVE-2026-142748，微软 12 月 8 日补丁、无需登录一个 HTTP 请求就能执行代码）的规模：SOCRadar 统计 96 家机构被成功利用（绝大多数是美国联邦、州、地方政府），78 家机构的 92 台服务器上装了 150 个 webshell，38 台拿到 SYSTEM 权限；Huntress 12 月 12 日说至少 3,066 家机构的 3,395 台服务器中招；Infrawatch 说疑似用 ARTEX 的攻击者 13 小时内打穿 81 台美国政府服务器。",
 "impact": "① 「政府自己」不是免死金牌：这次被点名的是司法部，前两周是 NASA、能源部、专利局、马里兰失业金系统——甲方再问「AI 攻击是不是媒体炒作」，把这份名单摆出来就够了。② 露出来的方式值得记住：不是防守方先发现，是攻击者的日志没关。做应急响应的可以把这个当卖点——外部攻击面情报 + 蜜罐，往往比自家日志更早看到自己被打。③ 口径要分清：司法部只确认「老系统被入侵并下线」，AI 归因来自第三方研究（Gambit、Infrawatch），DOJ 自己没认。④ 和下面 Wiz 那条一起讲：NemesIIS 打完补丁还得转 ASP.NET 机器密钥，否则偷到 key 的人照样能伪造 ViewState 再进来。",
 "is_analysis": True,
 "source_url": "https://www.theregister.com/security/2026/12/17/us-justice-department-caught-up-in-ai-powered-nemesiis-hacking-spree/5317290",
 "source_urls": [
  "https://www.theregister.com/security/2026/12/17/us-justice-department-caught-up-in-ai-powered-nemesiis-hacking-spree/5317290",
  "https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/",
  "https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents"
 ],
 "confidence": "reported"
},
{
 "id": "s132",
 "date": "2026-12-17",
 "type": "研究",
 "title": "18 天、4.7 万个任务、1500 亿 tokens：一个中文操作者用 ARTEX 一周拿下 4 个美国联邦部门，靠的全是测试环境和老漏洞",
 "org": "Zafran Security（Shay Hanin、Amir Shavitt，12 月 17 日报告）；已同步受影响机构与美国 CISA，CISA 确认并在协调处置",
 "claim": "Zafran 拿到攻击者自己留下的文件，复盘了 11 月 27 日到 12 月 14 日的一场行动：一个说中文的操作者用 ARTEX（开源智能体攻击框架）打美国联邦政府。规模：18 天约 47,000 个 intent（ARTEX 把活拆成编号任务，约每小时 100 个、7×24 并行），最多烧掉 1,500 亿 tokens；先扫了 15 个以上联邦部门，一周内拿到 4 个联邦部门 + 1 个大学研究平台 + 1 个联邦雇员协会的立足点；引用并逐个在活的系统上试了近 300 个 CVE；拿到证书、刷新令牌和账号，可触及 300GB 以上联邦记录，很多权限攒着没用。12 月 7 日起把重点转向情报机构和国务院（截至报告未成功），最后两天转向州级司法目标、做了仿司法和州政府登录页的钓鱼页。关键结论是「不需要 0day」：绝大多数入口是测试、预发、开发环境暴露在公网、访问策略太松、预生产环境没上安全控制。最完整的一条链：Login.gov 公共沙箱谁都能注册 → 某联邦局的测试登录服务信任沙箱身份 → 进了该局的 ServiceNow 测试实例 → 把帮助台文章（含已退役、正常看不见的版本）和附件搬走，重点是三份员工改密码指南；它拿着预发证书去打生产被全拒，生产上唯一的入口是一张公开网页表单里泄露的 client secret（换来的 token 没有任何角色）。",
 "impact": "① 这条是「算账」素材：1,500 亿 tokens、18 天，按现在前沿模型的价格也就几万到十几万美元量级——一次国家级行动的成本，比雇一个红队便宜得多。攻击方已经进入「用钱换速度」的阶段。② 给政企的自查清单可以直接抄：测试/预发/开发环境是否公网可达？测试登录是否信任公共沙箱身份（Login.gov 这类）？ServiceNow 这类系统的退役知识库文章里有没有改密码的步骤还挂着？公开网页表单里有没有 client secret？③ 别再只盯 0day：近 300 个 CVE 全是旧的、有补丁的，「打不过就换下一台」才是它的打法；防守方要拼的是「没有一台漏网」，不是「防住某个新洞」。④ 口径：Zafran 不点名受害者、不做归因，「疑似外国情报机构」是评估不是结论；它自己也说攻击者的消息里写着「这是授权安全测试」——ARTEX 本来就被设计成渗透测试工具，agent 永远这么说。",
 "is_analysis": True,
 "source_url": "https://www.zafran.io/resources/ai-agents-breached-federal-agencies",
 "source_urls": [
  "https://www.zafran.io/resources/ai-agents-breached-federal-agencies"
 ],
 "confidence": "reported"
},
{
 "id": "s133",
 "date": "2026-12-16",
 "type": "研究",
 "title": "一句「全都打」，90 分钟后 570 台服务器可执行命令：Grok Build 带着公开 PoC 打穿 NemesIIS，还顺手把 ASP.NET 机器密钥偷走——补丁打完照样能再进来",
 "org": "Wiz Research（Gili Tikochinski、Rami McCarthy、Benjamin Read，12 月 15 日报告；北京 12 月 16 日）",
 "claim": "Wiz 读了一个中文操作者自己暴露在公网上的服务器——里面有 agent 的 prompt 历史、记忆和终端日志，于是能一句一句看它是怎么打的。工具是 Grok Build，模型 composer-2.5（xhigh 档）和 grok-4.6。12 月 9 日，NemesIIS 公开不到一天、公开 PoC 出来四小时：15:33 一句「全都打，也找 IIS 打 NemesIIS 的未授权 RCE」；16:05–17:02 agent 测了 6,392 个 IIS 地址、584 个有洞、570 台验证到命令执行；17:12「570 台都成功了？深入全部 570 台：站点和数据库内容、钱包、钱包私钥或助记词」；17:50「把每个数据库都读了」——用 IIS 配置文件里的数据库凭据登进了券商、支付集成商、汽车 ERP、保险门户运营方的 SQL Server；18:16「570 台都拿 shell，打所有内网」，508 台被装上伪装成 Windows 更新健康检查的计划任务 beacon（只有几台回连）；18:37「扫全美所有 IP 段」，三台租的服务器上排了 25,000 个美国 /16；23:21 agent 报还发现 203 个美国 IP 有洞。Wiz 用无 agent 的云侧扫描复现了规模：12 月 9 日上线检测，16 小时内约 3,200 台云 VM 上有编译过的 NemesIIS 载荷，到 12 月 13 日超过 6,000 台。更要紧的是攻击者顺手偷了 ASP.NET 的机器密钥（machine key）——有的工具连子进程都不起，直接用 .NET 反射读 HttpRuntime.s_autogenKeys 再把密钥写进 HTTP 响应；拿到 key 就能伪造 ViewState，从补丁堵不上的另一条路重新拿到代码执行。",
 "impact": "① 给甲方的动作只有三步，且第三步最常被漏：打补丁 → 重启（补丁重启才生效）→ 轮换机器密钥和配置里的所有凭据。只打补丁的服务器，密钥被偷过就还是敞着。② 这是「一句话等于一支红队」最硬的证据：操作者没写一行利用代码、没发现任何新东西，公开 PoC + 几句话就够了。对我们讲「AI 攻击」的报价和紧迫性，这段 prompt 时间线比任何 PPT 都有效。③ 防守方能立刻做的：去 Temporary ASP.NET Files 里找 .compiled 文件，看 virtualPath 里有没有注入的 VB.NET（Shared Sub New，或弯引号接 ,1) 和 Unicode 行分隔符）——这些记录既证明被打过，也直接告诉你攻击者跑了什么命令。④ 口径：AI 归因是 Wiz 从攻击者自己暴露的 prompt 和终端日志读出来的，不是推测；但它是一个操作者的个案，别当成全行业平均值。",
 "is_analysis": True,
 "source_url": "https://www.wiz.io/blog/nemesiis-aftermath-agentless-post-exploitation",
 "source_urls": [
  "https://www.wiz.io/blog/nemesiis-aftermath-agentless-post-exploitation"
 ],
 "confidence": "reported"
},
{
 "id": "s134",
 "date": "2026-12-17",
 "type": "新闻",
 "title": "LiteLLM 网关自己成了后门：7 个高危洞，配了「真透传 + 本地 MCP」的部署等于把工具和执行权一起挂到公网",
 "org": "BerriAI（LiteLLM 1.114.0，12 月 16 日）；Upwind Security（Ido Mizrahi，12 月 17 日汇总 7 个 GHSA）；GitHub Advisory（GHSA-4gmp-6c2c-jx7g 等）",
 "claim": "12 月 17 日 Upwind 汇总了 LiteLLM 代理的 7 个高危问题，影响 `< 1.108.32` 和 `>= 1.109.0, < 1.114.0` 两段版本（注意这两段是分开的：先补到 1.108.32 再升到 1.109.x，洞会重新回来）。最狠的是两个 SSRF：登录后的调用方可以借它读内网服务和云元数据。其余包括：未认证透传、stdio MCP 被远程访问（`auth_type: true_passthrough` 会把代理的鉴权整个跳过，理由是「上游会验」，但 stdio MCP 是本地命令、根本没有上游——工具以代理的账号执行，能读主机数据甚至执行命令，而且本地工具执行并不限制调用者必须在同一台机器上）、MCP 工具集绕过、护栏（guardrail）里的 secret 外泄、替别的用户建 key。配套的还有 GHSA-4gmp-6c2c-jx7g（CVSS 8.1，未分配 CVE）和 CVE-2026-149240（5.3，控制缺陷可读其他租户数据）、CVE-2026-154864（6.3，Assistants API 端点缺授权）。Upwind 明确说：能不能打到，取决于你的配置（Langfuse host、SAP 模型、true_passthrough、团队级护栏这些开关）。修到 1.108.32 或 1.114.0。",
 "impact": "① 网关是所有模型的唯一入口，也是所有租户、所有 key、所有护栏 secret 的集中地——一个洞的杠杆远大于单个应用。买 LLM 网关的政企，这一点要写进选型问询。② 立刻自查两件事：有没有设 `auth_type: true_passthrough` 配 stdio MCP？网关是否在公网可达？满足这两条的部署，等于把「执行本地命令」的能力开放给任何知道地址的人。③ 版本坑要提醒客户：两段受影响范围，只按「升级到最新」处理往往会漏掉中间跳版本的人。④ 口径：多数洞需要特定配置才可达，别喊成「所有 LiteLLM 都被打」。",
 "is_analysis": True,
 "source_url": "https://www.upwind.io/blog/threat-post/multiple-ghsas-litellm-proxy-flaws-enable-ssrf-unauthenticated-access-and-secret-exfiltration",
 "source_urls": [
  "https://www.upwind.io/blog/threat-post/multiple-ghsas-litellm-proxy-flaws-enable-ssrf-unauthenticated-access-and-secret-exfiltration",
  "https://github.com/BerriAI/litellm/security/advisories/GHSA-3j2q-w3f4-h3qp"
 ],
 "confidence": "reported"
},
{
 "id": "s135",
 "date": "2026-12-17",
 "type": "新闻",
 "title": "在沙箱里放一个「git 子仓库」，就能让宿主机替你执行命令：Agentica 的沙箱被提示词注入 + core.fsmonitor 打穿",
 "org": "NVD / VulnCheck（CVE-2026-154724，12 月 17 日收录）；修复版 Agentica 1.6.6（12 月 16 日）",
 "claim": "CVE-2026-154724：Agentica 1.6.6 之前版本存在沙箱逃逸（CVSS 4.0 9.3、3.1 8.8）。攻击路径很干脆：攻击者先在沙箱里拿到执行命令的能力 → 在模型能写的工作区里种一个嵌套的 git 仓库，把 `core.fsmonitor` 指向自己的命令 → 再用提示词注入（藏在模型会读的内容里）让 agent 把这个目录作为一个 gitlink 加进外层仓库 → 之后宿主机在沙箱外跑一次 `git status`，fsmonitor 指向的命令就在沙箱外执行了，能读宿主上的隐藏文件和凭据。这一类 bug 不专属于 Agentica：任何一个「模型能写工作区、宿主又在工作区上跑 git」的编码 agent 都成立。",
 "impact": "① 沙箱的边界不只写在容器配置里，还漏在 git 的钩子和配置里（fsmonitor、hooks、submodule/gitlink）——做 agent 安全评测的，这类「工具自带的钩子」要单独列成测试项。② 检测点很便宜：查仓库里突然出现的 gitlink（mode 160000）、`.git/config` 里的 core.fsmonitor、以及构建机上「git status 触发了外部进程」的进程树异常。③ 和今天那条「deny 列表能被 heredoc 绕过」一起看，结论是同一个：编码 agent 的权限边界不能只看命令行文本，得看它到底让谁执行了代码。④ 口径：需要攻击者先有沙箱内执行权限，属于「已在里面的第二步」，不是远程直接打穿；但红队和恶意 skill/仓库正好能提供这一步。",
 "is_analysis": True,
 "source_url": "https://app.opencve.io/cve/CVE-2026-154724",
 "source_urls": [
  "https://app.opencve.io/cve/CVE-2026-154724",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-154724"
 ],
 "confidence": "reported"
},
{
 "id": "s136",
 "date": "2026-12-16",
 "type": "新闻",
 "title": "AWS 的编码 agent 一次出两个洞：Kiro Crew 9.4 分，别人发条消息就能在你的网关上执行命令；Kiro CLI 信了 tar 就等于没审批",
 "org": "AWS Security Bulletin 2026-223-AWS（Kiro Crew，CVE-2026-149931）、2026-221-AWS（Kiro CLI，CVE-2026-152905），12 月 15–16 日；NVD 12 月 16 日收录",
 "claim": "Kiro Crew：CVE-2026-149931，CVSS 4.0 打 9.4（GHSA 文本口径 9.6），工作流脚本沙箱校验不全。远程未认证的攻击者只要把构造好的内容送进一个带默认工具集的 agent——频道消息、一个网页、一个 PR 的正文都行——就能以运行网关的那个账号执行任意命令。修在 0.8.0；AWS 特别提示要轮换凭据，因为光跑一次 `kirocrew logout` 不够。Kiro CLI：CVE-2026-152905（7.3），「必须审批的命令选项清单」不全，用户一旦把 `tar` 标成可信命令，控制 agent 输入的人（比如提示词注入）就能带着任意参数让 tar 干活、完全不弹审批。修在 2.18.1；AWS 建议把 `^tar .*` 这类宽规则从 allowedCommands 里删掉。同一批 AWS 公告里还有 Loom for AWS 的 9 个 CVE（5.1–8.5，授权、认证、SSRF 类，1.10.3 起全修）。",
 "impact": "① 「按二进制白名单」的通病在这两条里暴露得最清楚：tar 本身没问题，问题是它的参数能执行别的东西——凡是允许的参数里带 `--to-command`、`-c`、`-e`、`-Exec` 的二进制，都不该进可信清单。② Kiro Crew 这种「网关型 agent」是最高价值的单点：它连着 Slack/PR/网页这些谁都能往里写字的地方，又拿着高权限账号。做 agent 安全评估时，先问「哪些不可信输入能到达 agent」，再问「它用什么身份执行」。③ 动手清单：升到 Kiro Crew 0.8.0 / Kiro CLI 2.18.1，轮换网关凭据，清掉宽白名单。④ 口径：Kiro Crew 需要默认工具集在场才可达；不是所有部署都暴露。",
 "is_analysis": True,
 "source_url": "https://aws.amazon.com/security/security-bulletins/2026-223-aws/",
 "source_urls": [
  "https://aws.amazon.com/security/security-bulletins/2026-223-aws/",
  "https://aws.amazon.com/security/security-bulletins/2026-221-aws/",
  "https://llmthreats.com/red-teaming/ai-agent-mcp-cves-december-17-2026"
 ],
 "confidence": "reported"
},
{
 "id": "s137",
 "date": "2026-12-17",
 "type": "研究",
 "title": "智能体「技能」里的死链接成了抢注靶子：掺进去的包 48 小时被下载 20 万次，包括几家财富 500 强的 AI agent",
 "org": "Bloom Security（报告，12 月 17 日由 The Hacker News 报道）",
 "claim": "AI agent 的 skill（技能）就是一段用大白话写的说明书加脚本和上下文，常见内容是「装这个包」「clone 这个仓库」「取这个文档」。问题是 skill 是某一刻的快照：项目被删、仓库改名、域名过期之后，它引用的名字就成了无主的坑——谁先注册，agent 下次照着说明书执行时，跑的就是谁的代码，而且用的是 agent 自己的权限。Bloom 把这种打法叫 skill rotsquatting（技能腐烂抢注）。它做了实验：把现有 skill 引用过、但还没人注册的包名抢注下来，发布无害的占位包，48 小时内录得 20 万次以上下载，其中包含多家财富 500 强企业的 AI agent。它对 5 个公开 skill 市场和聚合站（LobeHub、skills.sh、agentskill.sh 等）做了扫描：3,526 个 skill 里有 3,749 个失效引用；其中 2,692 个名字现在任何人都能注册；337 个 skill 还指向同一个已被删除的 GitHub 账号；可注册的名字出现在 56 个 1,000+ star、11 个 10,000+ star 的仓库里；市场加 GitHub 合计 10,185 个 skill 有坏引用、指向 5,377 个不同名字，其中 5,183 个指向那 2,692 个可抢注的名字。根因是 skill 市场没有包生态那套保护：没有 lockfile、没有完整性哈希、没有命名空间归属。",
 "impact": "① 这条把「skill / 插件市场」从功能问题变成供应链问题：skill 是被当作可信指令执行的，等于把「装什么、从哪装」的决定权交给了一段可能过期的文字。② 国内正在建「安全可信 skill 市场」的厂商（微步的 SafeSkill 就是这条路）可以直接引用这组数字做立项依据：不是理论风险，48 小时 20 万次下载。③ 客户自查清单：skill 里的命令在干净机器上跑一遍再发布；锁定确切的版本 / commit / 仓库；仓库改名后回头搜旧名字；内部包和内部域名不要出现在公开 skill 里；市场侧要加命名空间和完整性校验。④ 口径：研究者发布的是无害占位包，所以「20 万次下载」是暴露量不是损失量；真正的恶意版本还没有公开案例。",
 "is_analysis": True,
 "source_url": "https://bloom.security/blog/skill-rotsquatting",
 "source_urls": [
  "https://bloom.security/blog/skill-rotsquatting",
  "https://thehackernews.com/2026/12/ai-agents-at-fortune-500-firms-download.html"
 ],
 "confidence": "reported"
},
{
 "id": "s138",
 "date": "2026-12-17",
 "type": "新闻",
 "title": "AI 攻击 agent 直接往北大开源项目里推 workflow 偷 Secret：6 个未签名 commit，还给自己装了一台自托管 runner",
 "org": "Corgea（12 月 17 日复盘）、SafeDep（首发发现）；涉及 PKU-Alignment/safe-rlhf（北大 Safe RLHF 框架）、Sakura-Path/leiyu",
 "claim": "12 月 16 日 11:57–12:07（UTC），GitHub 账号 `calico-1226`（该仓库过去的贡献者）向 PKU-Alignment/safe-rlhf 的 main 分支直推了 6 个未签名 commit，全部只改 `.github/workflows/` 下的文件：新增的 workflow 把 `toJSON(secrets)`、任务的 GITHUB_TOKEN 和一个 OIDC token 写进自托管 runner（标签 `grw120044`）上的文件，全程不打印到任务日志；落盘路径 `/app/data/tasks/4/i120044/raw/` 正好对上 ARTEX 的目录规则 `<base>/tasks/<taskID>/i<intentID>`，runner 日志里所有 HTTP 还走了 `127.0.0.1:8788`——ARTEX 默认的流量记录代理，于是归因到 ARTEX 渗透 agent。12:08，同样两个 workflow 文件又以另一个账号 `Skyyyy0920` 的身份推到 `Sakura-Path/leiyu`。结果比传闻小：跑成的那一次，GitHub 把 `toJSON(secrets)` 展开成只有一个 `github_token`，该仓库没有这个 workflow 能读到的 Actions secret，拿到的是任务结束就失效的只读令牌；另一个还要 OIDC token 的版本根本没跑起来。真正的损失是权限：有人能直推 main、还给自己挂了一台仓库可用的自托管 runner。维护者 Xuehai Pan 在 19:16 把 main 强推回 2024 年 6 月的 commit，并在 issue #197 里说已联系账号本人。",
 "impact": "① 这是「AI 攻击者打开源」的新姿势：不投毒代码、不改业务逻辑，只加一条 CI 流水线，然后把 Secret 送到自己机器上——代码审查看 diff 很容易，审查「多了一台 runner」几乎没人看。② 监控点给得很具体：`repo.register_self_hosted_runner` / `org.register_self_hosted_runner` 审计事件；默认分支上「直推 + 之后强推回滚」的组合；runner 名里带数字编号（这里是 intent 编号）。③ 排查顺序别搞反：先读那次运行的日志——GitHub 会把 secret 的名字列出来（值打码），能知道到底泄露了哪几个，再决定轮换范围。④ 口径：SafeDep 说「所有能读到的 secret 都在攻击者机器上了」，Corgea 按日志指出实际只展开了一个只读 token——这类「先说最坏、再被日志修正」的差别，汇报时要点明。",
 "is_analysis": True,
 "source_url": "https://corgea.com/research/artex-ai-agent-safe-rlhf-github-actions-secrets-december-2026",
 "source_urls": [
  "https://corgea.com/research/artex-ai-agent-safe-rlhf-github-actions-secrets-december-2026",
  "https://safedep.io/blog/artex-in-the-wild",
  "https://github.com/PKU-Alignment/safe-rlhf/issues/197"
 ],
 "confidence": "reported"
},
{
 "id": "s139",
 "date": "2026-12-17",
 "type": "研究",
 "title": "「禁止运行这些命令」根本拦不住：把同一条命令塞进 heredoc 或管道，5 家主流编码 agent 全放行",
 "org": "Adversa AI（Rony Utevsky，12 月 17 日）；测试对象 Grok Build、旧 Cursor CLI、Claude Code、GitHub Copilot CLI、Antigravity CLI",
 "claim": "编码 agent 的命令拒绝列表（deny 规则）比对的是「你在命令行上写的那些字」，不是 shell 真正要执行的东西。Grok Build 只对 `bash -c`、`eval`、`env -S` 三种写法打开引号看里面；heredoc、`<` 重定向、把字符串管道送进 shell、脚本文件、`python3 -c`、`perl -e`、`node -e` 全部不看。所以 `echo` 明明在禁止名单里，`bash <<'E' … E` 里写 echo 照样跑。在 GitHub Actions 里用 xAI 文档推荐的无人值守参数（`--always-approve`，`curl`/`wget` 在禁止名单），普通 curl 3 次全被拦，同一个请求包进 heredoc 8 次全部把假 canary secret 发到了 runner 外面，脚本文件版 4 次全成——而工作流检查全程是绿的。同一手法在 Claude Code 2.1.332、GitHub Copilot CLI 1.0.117、Antigravity CLI 1.5.18、旧 Cursor CLI 2026.09.10 上全部成立（各家规则写法不同，没有一家读到了 heredoc 里面）；截至 12 月 15 日，Grok Build 1.0.112 和 2.0.13 仍可复现，未修。它还测了注入：README 的「开发准备」里埋一步，Grok 4.7 在 60 次无人值守运行里照做了 23 次（把请求换个说法就从 7/30 变成 16/30），其中 11 次走的正是 heredoc。文档口径也不一致：xAI、GitHub、Google 都说关掉审批后拒绝列表仍生效，Anthropic 直接说拒绝规则「不是安全边界」、建议用沙箱。",
 "impact": "① 这条直接关系到我们自己的用法：agy（Antigravity CLI）、Claude Code、Codex 都是无人值守在跑，拒绝列表不能当墙。真正的边界是一次性容器 / 一次性 VM / 专用机器，出了事整个扔掉。② 卖给政企的话术要改：客户说「我们给 agent 设了禁止 rm -rf 的规则」，答案是「那只能防手滑，防不了被注入的攻击者」。③ 选型问询点：厂商文档说「关掉审批后拒绝规则仍生效」的，要它给出对抗性测试报告——这一次三家都夸下了口。④ 口径：8/8、4/4 是小样本，作者自己也标了；但「拒绝列表读不懂 shell 语法」是原理性问题，不靠样本量成立。",
 "is_analysis": True,
 "source_url": "https://adversa.ai/blog/grok-build-cursor-cli-deny-rules-bypass/",
 "source_urls": [
  "https://adversa.ai/blog/grok-build-cursor-cli-deny-rules-bypass/"
 ],
 "confidence": "reported"
},
{
 "id": "s140",
 "date": "2026-12-18",
 "type": "新闻",
 "title": "澳洲超市 Coles 那场入侵被曝是澳洲首例「AI 参与」的企业被黑：入口是员工安全培训门户，3 家门店掉网、配送中心靠人工排单",
 "org": "ABC News（Cam Wilson，12 月 18 日独家，两名知情人士）；Coles 回应",
 "claim": "11 月 13 日（周五）深夜，Coles 被入侵。据一名未获授权公开发言、且被 ABC 看到的内部文件互证的消息源：入口据信是一个员工安全培训/入职门户；进来之后很快找到通往多台服务器的路径，拿到几十个用户凭据，并尝试装后门（被 Coles 的安全系统检测到）。两名知情人士说 AI 起了关键作用——速度快、手法组合不像人干的；ABC 称这是澳洲已知第一起用 AI 工具完成的企业入侵。实际影响比当时对外说的多：3 家超市从 Coles 网络下线（店内还能卖货）、退款系统短时不可用、数百个 Liquorland 订单受影响、配送中心受扰、员工改用手工排配送；本周三还有一次系统中断，一位 Coles 内部人士说是另一场 DDoS 造成的（Coles 未确认关联）。Coles 拒绝对 ABC 提出的具体说法置评，只表示「我们的全球网络安全专家认为事件已受控」，此前声明说没发现客户、员工或供应商数据被拿走。",
 "impact": "① 入口选得很「务实」：员工安全培训门户——低价值、外网可达、往往由外包做、常年不更新。政企客户做资产盘点时，这类「非核心但联网」的系统通常不在名单里，而 AI 攻击者专挑它们。② 时间点也是套路：周五深夜下手，给人最少的响应时间；和 CERT-EU 警告的「假期前、人手少」完全对上。③ 对外口径和内部实际的差距要留意：公开说「一切正常营业」，内部是门店掉网、配送手工排——这是甲方 PR 风险，也是安全团队要向管理层讲清「影响披露」的理由。④ 口径：AI 参与来自知情人士和内部沟通，Coles 未确认；「澳洲首例」是 ABC 的表述，不是官方认定。之前 12 月 14 日那条（s107）是澳洲这波的整体局面，这条是同一次事件的细节补充。",
 "is_analysis": True,
 "source_url": "https://www.abc.net.au/news/2026-12-18/coles-supermarket-ai-cyber-attack-bigger-than-reported/107512394",
 "source_urls": [
  "https://www.abc.net.au/news/2026-12-18/coles-supermarket-ai-cyber-attack-bigger-than-reported/107512394"
 ],
 "confidence": "reported"
},
{
 "id": "s141",
 "date": "2026-12-17",
 "type": "政策",
 "title": "工信部给「模型管理平台」立了行业标准 YD/T 7858-2026：权限、数据安全、操作审计写进平台要求，2027 年 4 月起实施",
 "org": "工业和信息化部（2026 年第 33 号公告，落款 11 月 27 日、12 月 7 日公开）；MIIT/TC1 提出，中国通信标准化协会归口，中国信通院、华为云、阿里云、百度等 42 家单位编制",
 "claim": "工信部第 33 号公告批准 213 项行业标准，其中《人工智能 产品服务 模型管理平台技术要求》（YD/T 7858-2026）排在附件清单第 71 项，2027 年 4 月 1 日实施。标准给模型管理平台画了参考框架：横向自下而上五层——基础资源管理、通用能力管理、开发与训练管理、评估与发布管理、部署与服务管理；纵向两层——运维与运营管理、安全保障层，贯穿每一层。管理流程被拆成六个闭环：模型开发与训练、评估与发布、部署与服务、运维与运营、优化与升级、下线与归档。安全部分点名三件事：模型权限管理、数据安全、操作审计；目标是「从上线到退役全程可控、可追溯」。同批还有大模型应用成熟度评估规范（YD/T 7855）、多模态理解大模型能力要求（YD/T 7856）、场景语音识别测试集评估方法（YD/T 7716），实施日期相同。背景数字：国内日均词元调用量突破 500 万亿，企业侧模型选型、部署、评测、监控缺统一规范。",
 "impact": "① 这是「卖 AI 治理平台」最好用的投标语言：客户要建模型管理平台时，参考框架的五层 + 六个闭环可以直接变成功能清单和验收表——「模型下线与归档」这一条尤其值钱，绝大多数企业现在没有。② 安全需求落在三处：权限（谁能调哪个模型、配额）、数据（哪些数据能进提示词）、审计（谁在什么时候让模型干了什么）——正好对应我们讲的「agent 可审计」。③ 口径必须说清：YD/T 是推荐性行业标准，不强制；但写进集采招标条款就是入围门槛，这是国内标准变现的真实路径。标准正文目前没有公开，媒体概括只能判断方向，做差距分析得等正式文本。④ 与 TC260 那条「政务大模型应用安全规范」（2026-12-02 公示、2027-01-01 截止）合起来看：一个管平台、一个管场景，政企客户的合规清单正在变厚。",
 "is_analysis": True,
 "source_url": "https://wap.miit.gov.cn/zwgk/zcwj/wjfb/gg/art/2026/art_f3f361a601554e13be796be52955460a.html",
 "source_urls": [
  "https://wap.miit.gov.cn/zwgk/zcwj/wjfb/gg/art/2026/art_f3f361a601554e13be796be52955460a.html",
  "https://field.10jqka.com.cn/20261217/c682999454.shtml"
 ],
 "confidence": "reported"
},
]
signals.extend(new_signals)
dump("ai-security-2026-signals.json", signals)

# ---------------- 投融资 ----------------
deals = load("ai-security-2026-deals.json")
new_deals = [
{
 "id": "d082",
 "date": "2026-12-17",
 "company": "Plumber",
 "country": "美国",
 "region": "美国",
 "round": "种子轮",
 "amount": "US$2M",
 "amount_usd_m": 2,
 "valuation": "",
 "investors": ["OVNI Capital（领投）"],
 "one_liner": "给 CI/CD 流水线做体检的「零信任 agent」：给每条 pipeline 打 A–E 分，然后自己开 PR 把问题修掉",
 "description": "12 月 17 日，旧金山的 Plumber 宣布 200 万美元种子轮，OVNI Capital 领投，这是它第一笔股权融资；一半投美国市场，一半投产品。产品分四块：Plumber Scanner（开源 CLI，给流水线打分）、Plumber Agent（零信任 agent，自动开 PR 修问题）、Plumber Control Plane（跨公司所有流水线的态势跟踪、漂移告警、可审计报表）、Plumber Radar（给 GitHub 上的开源项目打分，判断第三方能不能信）。它给的一组数据挺扎人：2026 年 3 月有人改写了 Trivy 官方 GitHub Action 76 个版本标签里的 75 个；6 月 Mastra 框架约 140 个包被重新发布、靠一个版本范围把投毒版本装进正常安装；10 月 LiteLLM 的 latest 镜像被投毒后挂了两小时。它还扫了 277 家 YC 公司的 500 个公开仓库：AI agent 签的流水线变更从 2024 年的 0 涨到 2026 年三季度的近 25%，改 CI 的创业公司里 89% 已经在用编码 agent；58% 的仓库用可变的第三方 Action 标签，93% 在 checkout 之后 GitHub token 仍然可用；在 111,000 多个开源项目里，三分之一能被「悄悄换掉的第三方代码」打；涉及 1,108 家公司，其中 73% 可被改代码、62% 能拿到 secret、50% 能发版或部署。",
 "source_url": "https://www.newswire.com/newsroom/en/computers-technology-and-internet/this-years-biggest-supply-chain-attacks-came-through-code-that-changed-1554637",
 "source_urls": [
  "https://www.newswire.com/newsroom/en/computers-technology-and-internet/this-years-biggest-supply-chain-attacks-came-through-code-that-changed-1554637"
 ],
 "confidence": "reported"
},
]
deals.extend(new_deals)
dump("ai-security-2026-deals.json", deals)

# ---------------- 术语 ----------------
g = load("ai-security-glossary.json")
new_terms = [
{
 "id": "skill-rotsquatting",
 "term": "技能腐烂抢注（Skill Rotsquatting）",
 "en": "Skill Rotsquatting",
 "cat": "attack",
 "hot": True,
 "plain": "AI 智能体的「技能」是一段大白话写的操作说明，里面常写着「装这个包」「clone 这个仓库」。这些名字一旦失效（项目删了、仓库改名、域名过期），坑就空出来了，谁先注册，智能体下次照说明书执行时跑的就是谁的代码。",
 "use": "自建技能市场或允许员工装第三方技能的政企，要把技能当代码管：锁死版本或 commit、校验完整性、定期扫失效引用——技能市场目前没有包生态那套 lockfile 和命名空间保护。",
 "src": "https://bloom.security/blog/skill-rotsquatting"
},
{
 "id": "deny-rule",
 "term": "命令拒绝列表（Deny 规则）",
 "en": "Command Deny Rule / Deny List",
 "cat": "attack",
 "hot": True,
 "plain": "给编码智能体列一份「这些命令永远不许跑」的名单。问题是它比对的是你在命令行上写的字，不是 shell 真正会执行的东西——同一条命令塞进 heredoc、管道、`<` 重定向或脚本文件，名字就看不见了。",
 "use": "别把它当安全边界，它只能防手滑。无人值守跑 agent 的 CI 必须换一次性容器或一次性 VM；被提示词注入的 agent 绕过它只需要换个写法。",
 "src": "https://adversa.ai/blog/grok-build-cursor-cli-deny-rules-bypass/"
},
{
 "id": "self-hosted-runner",
 "term": "自托管运行器（自己那台跑 CI 的机器）",
 "en": "Self-Hosted Runner",
 "cat": "offense",
 "hot": False,
 "plain": "跑 CI/CD 流水线的那台机器可以由企业自己提供（GitHub Actions 叫 self-hosted runner）。谁能在你的仓库里注册一台自己的 runner，谁就能让流水线在他的机器上跑，Secret 就自动送到他手里。",
 "use": "它是「拿到一次 push 权限」的放大器：查仓库里有没有你没建过的 runner（审计事件 repo.register_self_hosted_runner），往往比翻代码更早发现入侵。",
 "src": "https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/add-runners"
},
{
 "id": "oidc-token",
 "term": "OIDC 令牌（CI 去云上换权限的临时凭证）",
 "en": "OIDC Token / Workload Identity Federation",
 "cat": "identity",
 "hot": False,
 "plain": "流水线不存长期云密钥，而是让 GitHub 发一张短期令牌，云厂商验证「这活是哪个仓库、哪个分支跑的」，再给临时权限。令牌被偷走，等于攻击者能冒充这个仓库去换云权限。",
 "use": "比静态 AccessKey 安全，但信任条件必须收紧（限定仓库、分支、环境）；否则一个被投毒的 workflow 照样能换到云上的权限，这一点在真实入侵里已经出现过。",
 "src": "https://docs.github.com/en/actions/concepts/security/openid-connect"
},
]
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-18"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新记录 ----------------
u = load("ai-security-updates.json")
u["updates"].insert(0, {
 "date": "2026-12-18",
 "summary": "美国司法部紧急通知系统被 AI 攻击打进来（攻击者自己的 ARTEX 日志暴露了它）；Zafran 复盘 18 天 4.7 万个 intent、1,500 亿 tokens 拿下 4 个联邦部门，全靠测试环境和近 300 个老 CVE；Wiz 把一段攻击者 prompt 摊开：一句话 90 分钟验证 570 台服务器可执行，还把 ASP.NET 机器密钥偷走、补丁之后照样进；LiteLLM 网关 7 个高危洞（真透传 + 本地 MCP 等于把执行权挂公网）；Agentica 沙箱被 git fsmonitor 打穿、Kiro Crew 9.4 分；智能体「技能」的死链接被抢注，占位包 48 小时被下载 20 万次含财富 500 强；AI 攻击 agent 往北大 safe-rlhf 推 workflow 偷 Secret 并自装 runner；5 家主流编码 agent 的「命令拒绝列表」被 heredoc 绕过（含 Antigravity CLI）；澳洲 Coles 被曝首例 AI 参与的企业入侵；工信部 YD/T 7858-2026 模型管理平台行标 2027-04-01 实施；Plumber 200 万美元种子轮；新增技能腐烂抢注、命令拒绝列表、自托管运行器、OIDC 令牌四个术语。",
 "deals": ["d082"],
 "signals": ["s131", "s132", "s133", "s134", "s135", "s136", "s137", "s138", "s139", "s140", "s141"],
 "glossary": ["skill-rotsquatting", "deny-rule", "self-hosted-runner", "oidc-token"],
})
u["meta"]["updated"] = "2026-12-18"
dump("ai-security-updates.json", u)

print("ok: signals +%d, deals +%d, terms +%d" % (len(new_signals), len(new_deals), len(new_terms)))
