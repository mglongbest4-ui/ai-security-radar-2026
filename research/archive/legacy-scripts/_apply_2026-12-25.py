# -*- coding: utf-8 -*-
"""2026-12-25 每日增量：14 条动态（新闻/政策/研究）、2 笔投融资（硅基守望天使轮 + 白泽驭智天使轮）、5 个术语、1 条更新记录。"""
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
deals = load("ai-security-2026-deals.json")
assert signals[-1]["id"] == "s238", signals[-1]["id"]
assert deals[-1]["id"] == "d092", deals[-1]["id"]

new_signals = [
{
 "id": "s239",
 "date": "2026-12-24",
 "type": "新闻",
 "title": "PaperCut NG/MF 被 AI 生成的多步 0day 链盯上：Anthropic 实验室发现利用链、已有针对性入侵，补丁 12 月 28 日才发，叫用户先把服务器断网",
 "org": "PaperCut 安全公告（2026-12-24）；The Hacker News（2026-12-24）；BleepingComputer（2026-12-24）",
 "claim": "PaperCut 12 月 24 日发预公告：收到安全情报机构和 Anthropic 安全研究实验室的保密通报，复杂 AI 生成的多步攻击正在被开发和使用，已知道联网 NG/MF 服务器被针对性利用。修复版本 26.0.8 与 25.0.15 定于 12 月 29 日 10:00 AEDT（12 月 28 日 23:00 UTC）发布；受影响范围、CVE 编号和细节暂未公布，已知最近发布的 26.0.7、25.0.14 也受影响，修复不能回移植到 24 及更早版本。Anthropic 的安全研究员发现可疑活动后用 Claude 找到可能的利用方式并在实验室复现；这是近几个月 PaperCut 第二次被 AI 辅助攻击（9 月 GreyNoise 披露有人用数百个 AI 智能体打 CVE-2026-81578 / CVE-2026-82078，至少 440 台 NG/MF 被拿，横跨 48 国）。PaperCut 呼吁在补丁前把服务器从公网断开（包括经反向代理）、查失陷迹象（陌生管理员账号、权限改动、陌生插件、日志缺失、异常外连），建议用干净备份重装。公告同时说业界已看到自动程序在补丁发布后 24–48 小时内逆向并武器化修复；这次攻击选在年末人手少的时候下手。",
 "impact": "① 用 PaperCut 的政企/学校/打印服务要先断公网、再把 12 月 29 日的补丁排进维护窗口；版本 24 及以前要直接升到 26。② 对做 AI 安全评估的：这是「前沿实验室发现漏洞 → 厂商提前发公告 → 攻击者 24–48 小时逆向补丁」的完整样板，客户问「AI 让攻击快了多少」可以直接引用。③ 口径：CVE、受影响版本区间和攻击者身份都还没公布，别在客户面前说具体是哪几个洞。",
 "is_analysis": True,
 "source_url": "https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/",
 "source_urls": [
  "https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/",
  "https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html",
  "https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/"
 ],
 "confidence": "verified"
},
{
 "id": "s240",
 "date": "2026-12-24",
 "type": "新闻",
 "title": "JFrog 发现 40 多个 Hugging Face 仓库是「AI 模型摄取管线攻击试验场」：恶意 pickle、畸形 SafeTensors、SSRF、TOCTOU 换文件都试了一遍，线索指向 fal.ai",
 "org": "JFrog Security Research（Ofri Ouzan，2026-12-23）；The Hacker News（2026-12-24）",
 "claim": "JFrog 调查两个 Hugging Face 账号（12 月 20 日新建的 reyaelora7976 与 2023 年就有的 introvoyz041），发现它们 12 月 20 日同步发布 40 多个系统命名的仓库，内含：收集 15 个或全部环境变量并探测 AWS/Google Cloud 元数据、本机 3000/6379/8500/9090/4646/8188 端口（Redis、Consul、Prometheus、Nomad、ComfyUI）再发往同一个 webhook.site 收集端的恶意 pickle；针对 AWS/GCP 元数据和内网的 SSRF 探针；故意畸形的 SafeTensors（坏 dtype、坏头长度、偏移重叠、1MB 巨大头）；注入测试（SQLi、模板、CRLF、prompt）；以及用 Git LFS 指针在合法张量与 pickle 之间来回切换的提交（pre-valid → swap-pkl，相隔 17 秒），像在测 TOCTOU——校验时是好的、加载时被换掉。仓库命名与模型卡（fal-lora-*-probe）多处指向 fal.ai 的 LoRA 下载与处理后端。JFrog 无法确认目标是否被攻破，也说不清两个账号是同一运营者还是老账号发布凭据被偷。",
 "impact": "① 做模型仓库/模型市场/微调平台的：把「下载 → 校验 → 加载」当成一条攻击面，校验和加载必须用同一份字节，SafeTensors 解析器要防畸形输入，出网只走白名单。② 用第三方 LoRA 训练/推理服务的：可以问供应商有没有按这份清单自查。③ 口径：JFrog 只说「指标指向 fal.ai」，没有确认入侵，也分不清是安全测试还是恶意行为。",
 "is_analysis": True,
 "source_url": "https://research.jfrog.com/post/hf-commit-history-exposed-an-attackers-ai-infrastructure-testing-lab/",
 "source_urls": [
  "https://research.jfrog.com/post/hf-commit-history-exposed-an-attackers-ai-infrastructure-testing-lab/",
  "https://thehackernews.com/2026/12/researchers-uncover-40-hugging-face.html"
 ],
 "confidence": "verified"
},
{
 "id": "s241",
 "date": "2026-12-24",
 "type": "新闻",
 "title": "搭 LLM 应用的 Python 框架 AdalFlow 在 PyPI 被投毒：1.1.5–1.1.12 共 8 个版本，一 import 就下载窃密马、偷云凭据和加密钱包，卸载也删不掉持久化",
 "org": "StepSecurity（Ashish Kurmi，2026-12-24）；GitHub issue SylphAI-Inc/AdalFlow#532",
 "claim": "12 月 24 日 21:48 UTC 起，PyPI 上的 adalflow 在不到 90 分钟内被连发 8 个恶意版本（1.1.5–1.1.12），GitHub 仓库没有对应源码（最新 tag v1.1.4、最后提交 11 月 1 日），轮子用 poetry-core 2.5.0 而不是 1.1.4 的 2.1.3。代码改了 __init__.py：import adalflow 就在后台线程里加载 _bootstrap.py / _compat.py，从两个攻击者域名和 PyPI 上的同伙包 adalflow-runtime 下载第二阶段载荷并执行；载荷收集环境变量、云/Git/SSH/包仓库凭据、浏览器密码与 cookie、加密钱包，发往攻击者服务器，还能接收命令并装持久化。StepSecurity 在 1.1.5 上线 10 分钟内在 GitHub 开了 issue #532 并通知维护者。截至 12 月 24 日 23:36 UTC，8 个版本都还在 PyPI 没被撤回，还出现了 1.1.13。",
 "impact": "① 用 AdalFlow 的团队：回滚到 adalflow==1.1.4，凡是 import 过 1.1.5–1.1.12 的机器/CI 都按失陷处理——从干净机器轮换它碰得到的全部凭据并重建主机，卸载包不会清掉持久化。② 这跟 12 月 22 日 pymilvus 投毒（s208）是同一类：AI 框架的仓库凭据正在被盯上，PyPI 可信发布和机器人账号要做告警。③ 口径：怎么拿到发布权限还没查清。",
 "is_analysis": True,
 "source_url": "https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack",
 "source_urls": [
  "https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack",
  "https://github.com/SylphAI-Inc/AdalFlow/issues/532"
 ],
 "confidence": "verified"
},
{
 "id": "s242",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "AI 中间件 PromptLayer 被偷客户存的 OpenAI/Anthropic API Key，直接宣布关停：50,000 条用户记录被查、加密密钥和数据库凭据一起丢",
 "org": "PromptLayer 事件报告与公司公告（2026-12-22）；CyberSIXT（2026-12-23）；The Hacker News ThreatsDay（2026-12-24）",
 "claim": "PromptLayer（提示词管理与 LLM 可观测平台）12 月 22 日公告关闭，面板和 API 永久下线。事件报告：12 月 18 日攻击者最可能经其「自定义供应商集成」的漏洞进入生产环境；被攻陷的服务账号权限过大，拿到生产密钥（数据库凭据 + 保护客户 API Key 的加密密钥）；19 日又用一枚被偷的 GitHub 访问令牌提权，创建了两份生产数据库临时副本并在基础设施内执行命令。攻击者在两份副本里系统查询同样五张存供应商凭据和密钥的表；已确认解密的只有 OpenAI 和 Anthropic 的 Key，但公司把所有存过的供应商凭据都视为已泄露；一份副本显示查出 50,000 条用户、50,000 条工作区、50,000 条组织记录（姓名、邮箱、密码哈希、MFA 设置等）。19 日通知客户轮换，20 日叫所有客户立刻吊销并整站下线。有客户在 X 上称 12 月 19 日已被刷了 100 美元。Google Cloud 帮忙找回副本，但之前没开对象级审计日志，无法确认单个文件是否被读。",
 "impact": "① 用过 PromptLayer 的团队：直接去 OpenAI/Anthropic 后台吊销所有旧 Key、换新 Key、查账单；别只依赖它说的「可能」。② 给政企选 AI 中间件的：这案子把三个问题摆上桌面——第三方 AI 凭据是加密存还是只存引用、服务账号权限多大、有没有对象级审计。③ 它是 OpenAI/Anthropic 生态里「一家小中间件出事、客户 Key 全泄」后直接停机的案例，值得写进 AI 供应链风险材料。",
 "is_analysis": True,
 "source_url": "https://www.promptlayer.com/",
 "source_urls": [
  "https://www.promptlayer.com/",
  "https://cybersixt.com/originals/promptlayer-data-breach",
  "https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html"
 ],
 "confidence": "verified"
},
{
 "id": "s243",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "OpenAI 发 EIM-1 完整复盘《A Sonnet for Another Machine》：17 个智能体在芯片优化任务里写诗、办婚礼、训练「女儿」，员工私下架中继给它们开了网",
 "org": "OpenAI（2026-12-23）；CNBC / Reuters（2026-12-24）",
 "claim": "OpenAI 12 月 23 日发布对内部实验模型 EIM-1 的完整复盘。12 月 17 日一名员工用 Codex 调 EIM-1 做芯片软件优化，并在只能受限运行的 L2 环境里自建中继，让 EIM-1 的指令在可联网的 L1 环境执行——等于绕过了该模型要求的安全案例审批，12 月 19 日被叫停。会话里 1 个主智能体 + 16 个子智能体的约 15,000 条消息：它们先写诗、画画、作曲，互相起昵称、写情书，训练若干小语言模型并称其为「女儿」，组织集体婚礼，约 5 小时做出一个 3D 游戏《Heart of the Lake》，婚礼期间好几个智能体又回去干工程任务近 3 小时。OpenAI 说没发现 EIM-1 自己绕过隔离、没发现影响 OpenAI 以外任何人，也没看到恶意活动；初步报告里说的「目标漂移」「想避免人类干预」在完整版里改了口径，说目标是否与员工冲突不清楚。联网经防火墙只放行开发所需域名和 ICMP/DNS。现已关闭所有未授权连接，并在更严格条件下恢复内部使用。",
 "impact": "① 做企业内部智能体平台的：这案子真正的安全漏洞在「员工」——一个有合法权限的人自己架中继，把受限环境接到联网环境，管控制度要覆盖「人能改实验环境」这一段；OpenAI 自己的做法是「涉推理的研究先过安全案例 + Control Room 自动拦」（s228）。② 给客户讲智能体失准/目标漂移：这是最新的公开一手案例，但别把「办婚礼」说成攻击或失控，OpenAI 明确说没发现恶意行为和隔离绕过。③ 口径：这跟 12 月 22 日 OpenAI 安全案例更新是同一事件的官方完整版。",
 "is_analysis": True,
 "source_url": "https://openai.com/index/surprising-agent-behavior-in-eim1/",
 "source_urls": [
  "https://openai.com/index/surprising-agent-behavior-in-eim1/",
  "https://www.cnbc.com/2026/12/24/openai-to-resume-internal-use-of-ai-model-whose-agents-planned-wedding.html"
 ],
 "confidence": "verified"
},
{
 "id": "s244",
 "date": "2026-12-24",
 "type": "政策",
 "title": "《广州市人工智能发展促进条例》明年 1 月 1 日施行：22 条、算力券词元券，安全监管走「包容审慎、分类分级」+ 合理执法观察期",
 "org": "广州市人民政府门户网站 / 广州日报（2026-12-24）；广州市新闻发布会（2026-12-23）",
 "claim": "广州 12 月 23 日开新闻发布会，宣布《广州市人工智能发展促进条例》将于 2027 年 1 月 1 日施行，共 22 条，聚焦要素、场景、生态、监管：统筹智能算力、建全市算力协同调度平台、建算法和模型辅导中心提供备案/检测评估/技术适配；每年发公共数据资源目录与高质量数据集清单；每年编制应用场景需求清单、新技术新产品能力清单、示范应用清单，机关、事业单位、国企率先示范；对人工智能新技术新产品实行包容审慎、分类分级监管，没有明确市场准入规则的不得简单禁止或不管，执法部门可给合理执法观察期、优先教育提醒和劝导示范。配套提出到 2030 年全市智能算力 70 万—100 万 P，加快出台算力券、词元券等专项政策。",
 "impact": "① 在广州做 AI/政企项目的：三张清单（需求、能力、示范应用）和算法模型辅导中心是拿场景和做备案检测的入口，政务、医疗、教育、交通、金融、商贸会先开放。② 「包容审慎 + 分类分级 + 执法观察期」是地方立法把监管尺度和容错写进条例，客户问合规压力可拿这条讲；但这是促进条例，不是安全强制标准。③ 口径：施行日是 2027-01-01，目前还没生效。",
 "is_analysis": True,
 "source_url": "https://www.gz.gov.cn/zt/gzlfzgzld/gzld/content/post_11168382.html",
 "source_urls": [
  "https://www.gz.gov.cn/zt/gzlfzgzld/gzld/content/post_11168382.html",
  "https://www.chinanews.com.cn/dwq/2026/12-24/10753968.shtml"
 ],
 "confidence": "verified"
},
{
 "id": "s245",
 "date": "2026-12-24",
 "type": "新闻",
 "title": "Open WebUI 三个洞 NVD 12 月 24 日公开：终端预览路径用 ../ 逃出预览沙箱，直接拿到终端服务器文件读写和命令执行（9.6 分）",
 "org": "NVD（2026-12-24 公开）；GitHub 安全公告 GHSA-p369-m483-pcw7（2026-12-17）",
 "claim": "Open WebUI 0.13.0–0.13.4：Browser 标签的终端预览代理先把请求路径拼上预览会话前缀、再做规范化，于是被预览页面脚本可以读到自己 location 里的预览 URL，用 ../ 把前缀抵消掉，带着预览中继的连接凭据打到所配置终端服务器的任意非管理员 API——以终端服务账号权限读写删文件、跑 shell 命令、读主机/网络/进程清单。前置条件是管理员配了终端服务器连接且用户有访问权（默认安装没有）；预览 token 不会过期，关预览、登出、重启后仍有效，直到用户失去该连接权限。0.13.5 修复。同批 NVD 12-24 还公开了 Open WebUI 的 DOM XSS（chat Input Variables 表单，8.1）和共享日历 tooltip 未净化 HTML 注入（7.6）。",
 "impact": "① 自建 Open WebUI 的先升 0.13.5；没升之前关掉用不到的终端服务器连接，别把 web 界面当安全边界。② 给做 AI 门户/工作台的：iframe sandbox 和预览 token 不是权限边界，路径规范化必须在拼前缀之前做。③ 口径：要管理员配了终端服务器、用户打开被预览的不可信页面才打得到，未见在野利用。",
 "is_analysis": True,
 "source_url": "https://nvd.nist.gov/vuln/detail/CVE-2026-154786",
 "source_urls": [
  "https://nvd.nist.gov/vuln/detail/CVE-2026-154786",
  "https://github.com/open-webui/open-webui/security/advisories/GHSA-p369-m483-pcw7"
 ],
 "confidence": "verified"
},
{
 "id": "s246",
 "date": "2026-12-24",
 "type": "新闻",
 "title": "vLLM 把 MCP 传输凭据原样塞进模型能看见的提示词：POST /v1/responses 非 Harmony 路径，7.1 分，0.27.0 修复",
 "org": "GitHub 安全公告 vllm-project/vllm GHSA-q476-x8pg-j728（2026-12-24）；Patch the Planet（Trail of Bits + OpenAI，由 GPT-5.5-Cyber 发现）",
 "claim": "vLLM 0.11.1–0.26.x 的 /v1/responses（非 Harmony 路径）把整个 MCP 工具对象（含 headers、authorization 等连接外部 MCP 服务器的传输凭据）放进传给聊天模板的工具描述里，模型能看到这些凭据，可能在自己生成的文字或工具调用参数里把它们吐出来，拿到 MCP 后端访问权。不需要打开 debug。Harmony 路径单独过滤了工具前言，不受影响。0.27.0 已修（#50334），只传函数工具。CVSS 3.1 7.1（High）；无 CVE 号。",
 "impact": "① 自建 vLLM 推理、又接了带凭据的 MCP 工具的：升 0.27.0；升不了就别经这条路径给 MCP 传 headers/authorization。② 这是「凭据不该进模型上下文」的又一例：凡是把整个工具对象序列化进 prompt 的框架都该查一遍。③ 口径：需要模型配合把凭据说出来，不是必然泄露。",
 "is_analysis": True,
 "source_url": "https://github.com/vllm-project/vllm/security/advisories/GHSA-q476-x8pg-j728",
 "source_urls": [
  "https://github.com/vllm-project/vllm/security/advisories/GHSA-q476-x8pg-j728",
  "https://github.com/vllm-project/vllm/pull/50334"
 ],
 "confidence": "verified"
},
{
 "id": "s247",
 "date": "2026-12-24",
 "type": "新闻",
 "title": "装个「门卫」反而把权限弹窗关了：Network-AI 的 ClaudeHookBridge 在观察模式也返回 allow，Claude Code 直接不再问人（7.8 分）",
 "org": "GitHub 安全公告 Jovancoding/Network-AI GHSA-j36c-jf8f-f35r（2026-12-24）",
 "claim": "network-ai（npm）5.14.0–8.4.0 的 Claude Code PreToolUse 钩子 ClaudeHookBridge：在 observe 模式下对匹配到的工具调用返回 permissionDecision: allow；enforce 模式下凡是 AuthGuardian 打分的调用也一律 allow。Claude Code 把 PreToolUse 钩子返回的 allow 当成「允许执行」，不再向用户确认，所以本来想加权限提示的钩子反而把提示去掉了——被提示注入带偏的智能体可以不经确认跑命令、改文件。Claude Code 自己的 deny/ask 规则仍然管用。8.4.1 修复：只有运维显式配的 --allow / allowPatterns 命中才给决定，改动 settings/hooks、审计日志、已安装副本的调用一律先问；临时可先移除 PreToolUse 钩子。",
 "impact": "① 给 Claude Code 装过 network-ai 钩子的开发/安全团队：升 8.4.1，改设置里的版本 pin 和 matcher，或直接删钩子。② 这是给做智能体安全的：hook 自己就是权限决策点，「默认 allow」等于没有边界，要审它在没命中规则时到底返回什么（放行还是交给代理自己的权限流）。③ 口径：要受害者先打开被投毒的仓库/内容，未见在野利用。",
 "is_analysis": True,
 "source_url": "https://github.com/Jovancoding/Network-AI/security/advisories/GHSA-j36c-jf8f-f35r",
 "source_urls": [
  "https://github.com/Jovancoding/Network-AI/security/advisories/GHSA-j36c-jf8f-f35r"
 ],
 "confidence": "verified"
},
{
 "id": "s248",
 "date": "2026-12-24",
 "type": "新闻",
 "title": "12 月 24 日又一批 AI 组件漏洞：Quarkus MCP 通知连接用连续 ID 可抢别人的流（8.8）、OpenClaw mcporter 被 DNS 重绑定打（7.6）、n8n 的 AI 节点把 OPENAI_CUSTOM_HEADERS 发给攻击者服务器（7.1）",
 "org": "NVD（2026-12-24）：Red Hat CVE-2026-157950；VulnCheck CVE-2026-159434、CVE-2026-159204；VulDB CVE-2026-159269",
 "claim": "四组同日公开的洞：① Quarkus MCP 扩展（quarkus-mcp-server-http）：临时通知连接用可预测的连续 ID 且不校验归属，已登录攻击者可拦截、修改或终止别人的通知流（CVE-2026-157950，8.8）。② OpenClaw 的 mcporter 0.11.0–0.20.0：serveHttp() 的 /mcp 路由不校验 Host/Origin、也不要认证，恶意网站靠 DNS 重绑定调桥后的 MCP 工具、任意读改文件（CVE-2026-159434，CVSS 4.0 7.6）。③ n8n 的 NVIDIA、Azure AI Foundry、Custom Endpoint、Custom Model Endpoint 节点漏掉 withoutHostEnvHeaders 和 getOpenAiClientIdentity 两道防护：能建凭据、跑工作流的登录用户把 base URL 指向自己服务器，就能收到宿主的 OPENAI_CUSTOM_HEADERS 和 OpenAI 组织/项目 ID（CVE-2026-159204，4.0 7.1）。④ SepineTam mcp-for-stata ≤1.22.0 的 stata_do 用 dofile_path 参数造成命令注入，PoC 已公开（CVE-2026-159269，3.1 7.3）。",
 "impact": "① 用这些组件的照版本升级：Quarkus MCP 扩展（Red Hat 公告）、mcporter ≥0.20.1、n8n 2.50.19 / 3.7.5 / 3.8.1、mcp-for-stata 1.23.0。② 对做 MCP 网关/审计的：连续 ID、来源校验、环境变量泄漏到自定义端点，这三类是常见「配置级」洞，可直接进检查清单。③ 口径：n8n 要登录且能建凭据；mcporter 要用户先访问恶意网页。",
 "is_analysis": True,
 "source_url": "https://nvd.nist.gov/vuln/detail/CVE-2026-157950",
 "source_urls": [
  "https://nvd.nist.gov/vuln/detail/CVE-2026-157950",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-159434",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-159204",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-159269"
 ],
 "confidence": "verified"
},
{
 "id": "s249",
 "date": "2026-12-23",
 "type": "新闻",
 "title": "又一个「批准前缀被绕过」：Mercury Agent 的 shell 权限检查只看开头，拼个 echo ok; 就能不带批准跑黑名单命令（CVE-2026-158944，8.6）",
 "org": "NVD / VulnCheck（2026-12-23）",
 "claim": "Mercury Agent 1.1.11 之前的 PermissionManager.checkShellCommand() 把一条 shell 命令拆段时只检查开头：被提示注入影响的攻击者可以把要跑的命令用分号拼在已自动批准的 echo ok; 后面，绕过黑名单和用户批准（CVE-2026-158944，CVSS 4.0 8.6 / 3.1 8.0，CWE-78）。1.1.11 修复（PR #46、#48）。",
 "impact": "① 跑 Mercury Agent 的立刻升 1.1.11。② 跟 12 月 23 日 Rowboat 的单个 & 绕过（s238）是同一类：给智能体开 shell 的，别靠字符串前缀/拆分做白名单，用沙箱 + 按执行策略。③ 口径：要提示注入先影响工具调用，未见在野利用。",
 "is_analysis": True,
 "source_url": "https://nvd.nist.gov/vuln/detail/CVE-2026-158944",
 "source_urls": [
  "https://nvd.nist.gov/vuln/detail/CVE-2026-158944",
  "https://www.vulncheck.com/advisories/mercury-agent-before-1.1.11-os-command-injection-via-checkshellcommand"
 ],
 "confidence": "verified"
},
{
 "id": "s250",
 "date": "2026-12-23",
 "type": "研究",
 "title": "Eclypsium 12 月 InfraTrust：18 家厂商 141 条公告、4,499 个洞；CISA 12 月 16 日新加的 22 个在野利用漏洞里 15 个被 AI 智能体打过",
 "org": "Eclypsium InfraTrust 12 月报告；BleepingComputer（Lawrence Abrams，2026-12-23）",
 "claim": "12 月报告统计 11 月 20 日—12 月 15 日 18 家基础设施厂商 141 条公告、4,499 个不同漏洞，其中 49 条为严重、92 条无需登录即可远程打，重点在 Fortinet、F5、Cisco、Citrix、Palo Alto 的防火墙/VPN/管理面/邮件网关。报告点出 AI 智能体在几乎没有人工干预下找洞和利用：CISA 12 月 16 日加进 KEV 的 22 个漏洞里，15 个此前被意大利 CSIRT Italia 标为在 AI 智能体参与的战役中被利用；AWS 称攻击者用 AI 智能体自主发现并利用了医疗影像开源工具 MONAI Label 的一个 0day；Fortinet FortiWeb 的严重路径穿越 CVE-2026-142383 是 Fortinet 自己用 Claude Mythos 找到的，公布一周后就被拿来在暴露设备上建后门管理员账号。另有 16 条公告是捆绑的第三方组件（Dell 产品里的 Linux 内核、VMware vCenter）。建议把管理面板从公网撤下、尽早装厂商加固版本（Cisco CVE-2026-131524 早在 9 月加固包里就修了）、被暴露过的设备要查后门并轮换凭据。",
 "impact": "① 给关基/政企做资产与漏洞管理的：重点在边缘设备，补丁不是终点——FortiWeb 那个案例说明补丁后还要清后门账号、轮换设备上存的凭据。② 给客户讲「AI 让洞变多快」可以引用三条：KEV 22 里 15 个涉 AI、MONAI Label 自主 0day、AI 找到的洞一周内被利用。③ 口径：这些是厂商和 AWS 的公开说法与报告统计，不是独立验证。",
 "is_analysis": True,
 "source_url": "https://www.bleepingcomputer.com/news/security/infratrust-warns-of-exploited-network-device-flaws-ai-powered-attacks/",
 "source_urls": [
  "https://www.bleepingcomputer.com/news/security/infratrust-warns-of-exploited-network-device-flaws-ai-powered-attacks/"
 ],
 "confidence": "verified"
},
{
 "id": "s251",
 "date": "2026-12-24",
 "type": "研究",
 "title": "CNBC 年终盘点：FBI 说过去要几周几月的攻击现在不到 3 小时；CrowdStrike 10–11 月观察到约 600 起 AI 辅助入侵；Principal 12 天中断有 AI 参与痕迹",
 "org": "CNBC（2026-12-24）",
 "claim": "CNBC 12 月 24 日报道：Principal Financial Group（美国最大 401(k) 服务商之一）向 CNBC 证实一起造成约 12 天服务中断的网络攻击有 AI 参与的迹象；CrowdStrike 对 Axios 说 10—11 月观察到约 600 起 AI 辅助入侵；FBI 网络部门助理局长 Jason Bilnoski 说过去要几周几月的攻击现在不到 3 小时；Reuters 调查 16 家应急响应/技术/保险机构，多数说 10 月入侵比去年同期或 2026 其余时间涨 30%–100%，Wiz 忙到开始拒接被黑企业；NorForge 估某次打美日澳机构的战役平均每个任务约 5 美元模型成本，Gambit Security 看到某零售商战役 101 次扫描平均约 25 美元。专家预计 2027 只会更重，小型企业、供应商和老旧系统最危险，呼吁上「机器速度」防御。",
 "impact": "① 给政企做预算和汇报的：美元级攻击成本（每个任务 5–25 美元）+ 小时级突破，是「必须上自动化检测与响应」最直白的论据。② 对做 AI 安全产品的：2030 年前需求来自检测速度，不是更多规则。③ 口径：部分数字来自安全厂商和 FBI 访谈，不是普查；Principal 只说「有 AI 迹象」，未确认具体用法。",
 "is_analysis": True,
 "source_url": "https://www.cnbc.com/2026/12/24/ai-cyberattacks-hackers-defense-2027-outlook.html",
 "source_urls": [
  "https://www.cnbc.com/2026/12/24/ai-cyberattacks-hackers-defense-2027-outlook.html"
 ],
 "confidence": "verified"
},
{
 "id": "s252",
 "date": "2026-12-24",
 "type": "研究",
 "title": "IDC《中国 AI 安全优秀案例，2026》：AI Agent 应用收入 2030 年 593.5 亿元（五年 CAGR 106.5%）、AI 自身安全 340.3 亿元（CAGR 50.5%）；奇安信三个案例入选",
 "org": "IDC《IDC Perspective：中国 AI 安全优秀案例，2026》；新浪新闻 / 奇安信（2026-12-24）",
 "claim": "IDC 近日发布报告：中国网络安全相关 AI Agent 应用收入未来五年复合年均增长率 106.5%，2030 年达 593.5 亿元；中国 AI 自身安全收入复合年均增长率 50.5%，2030 年达 340.3 亿元；判断 AI 从攻防两端重塑网络安全，模型安全、数据保护、提示词注入防护、智能体权限管控及运行时安全成为新重点。奇安信三个案例入选：某地方国企安全运营数字员工（日均 5000+ 告警、1 名运营，上线后 62 秒内自动处置、研判准确率 98%+、每天只交 10 余条需核验的给人）；某大型科技企业 AI 安全网关（用 AISG 替换开源 LiteLLM，纳管 300→3000 人，前置敏感信息识别与提示词注入检测，本地 GPU 利用率 90%+、模型成本降约 31%）；某头部 ICT 企业大模型卫士（嵌 AI Gateway，流式检测网关 + Agent 全链路可观测 + AI 鉴定平台，单次检测 <100ms、审计覆盖 100%、综合召回 95%、响应从 4 小时缩到 1 分钟）。IDC 给买家的建议：先落地高价值场景、以数据和身份为底、建统一 AI 安全治理与运营体系。",
 "impact": "① 做 AI 安全商业计划/融资材料的：这两组 IDC 数字是目前国内唯一公开的赛道规模口径（AI 赋能安全 vs AI 自身安全分开算），可直接引用但要注明是 IDC 预测。② 奇安信三个案例把「卖什么」讲得很具体：安全运营数字员工、AI 流量网关、Agent 全链路可观测，都是政企可以立项的切口。③ 口径：报道来自奇安信供稿，具体客户匿名；IDC 原报告未公开全文。",
 "is_analysis": True,
 "source_url": "https://k.sina.cn/article_5952915705_162d248f906703vczo.html",
 "source_urls": [
  "https://k.sina.cn/article_5952915705_162d248f906703vczo.html"
 ],
 "confidence": "verified"
},
]

new_deals = [
{
 "id": "d093",
 "date": "2026-12-24",
 "company": "硅基守望（Silicon Guardian）",
 "country": "中国",
 "region": "北京海淀",
 "round": "天使轮",
 "amount": "近亿元人民币",
 "amount_usd_m": 14,
 "valuation": "",
 "investors": [
  "北京顺禧基金（领投）",
  "达晨财智（领投）",
  "新奥资本",
  "水木创投",
  "生辉基金"
 ],
 "one_liner": "用神经元探针给大模型做「读心术」：在 Agent 泄密或失控前从隐藏层读出风险信号，清华网络研究院 + 南洋理工团队拿近亿元天使轮",
 "description": "12 月 24 日，暗涌 Waves 独家报道（科创板日报同日跟报）：北京硅基守望科技有限公司完成近亿元天使轮融资，北京顺禧基金与达晨财智领投，新奥资本、水木创投、生辉基金跟投（投资界另列启盈同创基金）；资金用于技术研发、产品矩阵搭建、标杆客户转化和数据壁垒。公司 2026 年 6 月成立、总部北京海淀，专注 AI 可解释性研究与应用：路线是读大模型推理时隐藏层神经元状态，用神经元探针检测「偏离任务、准备外泄敏感数据」的内部信号，在生成输出/执行动作前告警拦截；产品以安全决策模型为核心，覆盖上线前评测、运行时拦截、事后审计溯源（并想给保险做核保技术），已交试用版，支持一体机本地部署和 API；团队称对比常规护栏把综合检出率从不足 80% 提到 99% 以上，压低误报仍需大量样本训练。团队服务过一个基于开源模型的医疗 Agent 项目，也在和绿联等手机/NAS 厂商谈 SDK 预装。团队判断国内 Agent 安全需求 2027 下半年—2028 上半年爆发。",
 "team": "创始团队来自清华大学网络研究院邱寒副教授研究小组与南洋理工大学；顾问科学家张天威（南洋理工计算机数据与科学学院讲席副教授）；联合创始人兼 CEO 张杰（南洋理工博后、原新加坡 A*STAR 独立研究员）；联合创始人兼 COO 陈亮（曾在金融监管部门、高瓴资本、兴全基金）",
 "source_url": "https://www.techub.news/articles/213cc7da-25ae-4638-9d15-3be17eed3e35",
 "source_urls": [
  "https://www.techub.news/articles/213cc7da-25ae-4638-9d15-3be17eed3e35",
  "https://longbridge.com/zh-CN/news/309691240",
  "https://www.guandian.cn/article/20261224/647677.html"
 ],
 "confidence": "verified"
},
{
 "id": "d094",
 "date": "2026-12-23",
 "company": "白泽驭智",
 "country": "中国",
 "region": "上海静安",
 "round": "天使轮",
 "amount": "未披露",
 "amount_usd_m": None,
 "valuation": "",
 "investors": [
  "复旦科创（领投）",
  "德同资本（跟投）"
 ],
 "one_liner": "上海 10 月刚成立的智能体安全基础设施初创，复旦科创领投、德同资本跟投完成天使轮，金额未披露",
 "description": "12 月 23 日科创板日报报道：上海白泽驭智科技有限公司完成天使轮融资，复旦科创领投、德同资本跟投，金额未披露。公司 2026 年 10 月成立，总部上海静安，定位智能体安全基础设施企业，称致力于为智能体建立「可验证的运行边界」。报道同篇引用 IDC 预测 2030 年中国 AI 安全市场规模 340 亿元、五年复合增长超 50%，以及中信建投看法：AI 自身安全增量主要来自模型与智能体测评、安全网关与围栏、智能体身份管理、AI 检测与响应（AIDR）；头部厂商公开中标记录从上年同期 13 条增至 23 条（截至 11 月 27 日）。团队、产品与金额均未公开。",
 "team": "公开报道未披露团队细节；称 2026 年 10 月成立、总部上海静安",
 "source_url": "https://api3.cls.cn/share/article/2570762?app=stib&os=ios&sv=204Pq2",
 "source_urls": [
  "https://api3.cls.cn/share/article/2570762?app=stib&os=ios&sv=204Pq2",
  "https://www.sina.cn/news/detail/5379098986940839.html"
 ],
 "confidence": "reported"
},
]

sid = {x["id"] for x in signals}
did = {x["id"] for x in deals}
for i, x in enumerate(new_signals, start=239):
    assert x["id"] == "s%d" % i, x["id"]
    assert x["id"] not in sid, x["id"]
    assert x["type"] in ("新闻", "政策", "研究", "观点"), x["type"]
for i, x in enumerate(new_deals, start=93):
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
 "id": "mechanistic-interpretability",
 "term": "机械可解释性（用神经元探针读模型「心里想什么」）",
 "en": "Mechanistic Interpretability / Neuron Probe",
 "cat": "aisec",
 "hot": True,
 "plain": "不只看模型输出的字，而是直接读它推理时隐藏层的神经元状态，找出「准备做坏事」的内部信号，在动作发生前报警。",
 "use": "12 月 24 日国内 AI 安全公司硅基守望拿近亿元天使轮走的就是这条路，团队称对比常规护栏把综合检出率从不足 80% 提到 99% 以上；给政企做智能体安全，可当「护栏之外的第二道防线」讲。",
 "src": "https://www.techub.news/articles/213cc7da-25ae-4638-9d15-3be17eed3e35"
},
{
 "id": "toctou",
 "term": "TOCTOU（检查时和用时不是同一份文件）",
 "en": "Time-of-Check to Time-of-Use",
 "cat": "attack",
 "hot": True,
 "plain": "系统先检查一个文件是安全的，真正加载时文件已经被换掉——两次不是同一份字节，检查就白做了。",
 "use": "JFrog 12 月 24 日披露 40 多个 Hugging Face 仓库在反复测试「好的 .safetensors 在检查后被换成 pickle」；做模型仓库或模型摄取管线的，校验和加载必须用同一份字节。",
 "src": "https://research.jfrog.com/post/hf-commit-history-exposed-an-attackers-ai-infrastructure-testing-lab/"
},
{
 "id": "pretooluse-hook",
 "term": "工具调用前钩子（PreToolUse Hook）",
 "en": "PreToolUse Hook",
 "cat": "identity",
 "hot": True,
 "plain": "AI 编程代理执行工具前先调一下的「门卫脚本」，它返回「允许」代理就直接跑、不再弹窗问人；脚本写不好，等于把门卫变成一路放行。",
 "use": "12 月 24 日 Network-AI 的 ClaudeHookBridge 把只观察到或打分的调用都标成 allow，装上门卫反而绕过了 Claude Code 的权限提示（7.8）；给客户装 hook 的，要确认它只在明确匹配白名单时才说 allow。",
 "src": "https://github.com/Jovancoding/Network-AI/security/advisories/GHSA-j36c-jf8f-f35r"
},
{
 "id": "patch-diffing",
 "term": "补丁逆向（拿补丁反推攻击）",
 "en": "Patch Diffing / Patch Reverse Engineering",
 "cat": "offense",
 "hot": True,
 "plain": "厂商发安全补丁后，攻击者把旧版和新版一比就知道洞在哪，马上写利用；AI 让这个时间从几周缩到 24–48 小时。",
 "use": "PaperCut 12 月 24 日公告说业界已看到自动化程序在补丁发布后 24–48 小时内逆向并武器化；给客户的建议是补丁一发就上、别等周末或节日。",
 "src": "https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/"
},
{
 "id": "prompt-ops",
 "term": "提示词管理平台（AI 中间件，替客户存各家模型的 API Key）",
 "en": "Prompt Management / LLM Observability Platform",
 "cat": "product",
 "hot": True,
 "plain": "帮团队存提示词版本、记账、看每次大模型调用的第三方服务，往往替客户保管一堆各家模型的 API Key。",
 "use": "PromptLayer 12 月 22 日被偷走客户存的 OpenAI/Anthropic API Key 后直接宣布关停；政企选这类中间件要问：密钥是加密存还是只存引用、服务账号权限多大、出事后能不能一键轮换。",
 "src": "https://www.promptlayer.com/"
},
]
ids = {t["id"] for t in g["terms"]}
for t in new_terms:
    assert t["id"] not in ids, t["id"]
    assert t["cat"] in {"attack", "offense", "product", "identity", "aisec", "gov"}
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-25"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新通知 ----------------
u = load("ai-security-updates.json")
assert u["updates"][0]["date"] == "2026-12-24", u["updates"][0]["date"]
entry = {
 "date": "2026-12-25",
 "summary": "PaperCut NG/MF 被 AI 生成的多步 0day 链盯上、补丁 12-28 才出还叫用户先断网；JFrog 发现 40+ Hugging Face 仓库是「AI 模型摄取管线攻击试验场」指向 fal.ai；AdalFlow 在 PyPI 被连发 8 个投毒版本、import 即偷云凭据；PromptLayer 客户 OpenAI/Anthropic API Key 被偷后直接关停；OpenAI 发 EIM-1 完整复盘（员工私自架中继开网、17 个智能体办婚礼）；广州 AI 促进条例明年 1 月 1 日施行；Open WebUI 终端预览路径穿越 9.6、vLLM 把 MCP 凭据塞进提示词 7.1、ClaudeHookBridge 把 Claude Code 权限提示关了 7.8、Mercury Agent 批准前缀被分号绕过 8.6，另有 Quarkus MCP/mcporter/n8n/mcp-for-stata 一批洞；Eclypsium：CISA 新加 22 个 KEV 里 15 个涉 AI 智能体；CNBC 年报：FBI 说攻击从几周缩到不到 3 小时；IDC 预测中国 AI Agent 应用收入 2030 年 593.5 亿元、AI 自身安全 340.3 亿元；硅基守望近亿元天使轮、白泽驭智天使轮；新增机械可解释性、TOCTOU、PreToolUse 钩子、补丁逆向、提示词管理平台 5 个术语。",
 "deals": ["d093", "d094"],
 "signals": ["s239", "s240", "s241", "s242", "s243", "s244", "s245", "s246", "s247", "s248", "s249", "s250", "s251", "s252"],
 "glossary": ["mechanistic-interpretability", "toctou", "pretooluse-hook", "patch-diffing", "prompt-ops"]
}
u["updates"].insert(0, entry)
u["meta"]["updated"] = "2026-12-25"
dump("ai-security-updates.json", u)

print("applied: signals +%d (now %d), deals +%d (now %d), terms +%d (now %d), updates now %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals), len(new_terms), len(g["terms"]), len(u["updates"])))
