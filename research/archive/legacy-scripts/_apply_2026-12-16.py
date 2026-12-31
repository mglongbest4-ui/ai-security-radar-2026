# -*- coding: utf-8 -*-
"""2026-12-16 每日更新：8 条行业动态 + 4 笔投融资 + 4 个术语 + 1 条更新通知。

本期主线：
  平台把「AI 接数据」的口子收成自家渠道（Google Workspace 只准走 Google 的 MCP）；
  AI 组件供应链两头受挤（orjson 五个洞没人修、bex 把公开构建日志当外传通道）；
  攻击侧的能力在往「边打边改」走（OpenAI 让模型现场改 NGINX 利用）；
  「系统提示词当不了边界」（Salt Labs 7 天把 20 家大牌客服机器人带出角色）；
  钱在往「前沿模型陪练场」和「agent 治理」上砸（Irregular、Aurascape、Doppel、Goodfire）；
  国内开始给 GEO（生成式引擎优化）立数据安全标准。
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
for n in range(110, 118):
    assert "s%d" % n not in existing_ids, "s%d 已存在" % n

new_signals = [
    {
        "id": "s110",
        "date": "2026-12-15",
        "type": "政策",
        "title": "Google 把 Gmail、Drive 的 AI 入口收归自己：外部 AI 只准走 Google 的 MCP，2027 年 2 月起强制",
        "org": "Google Workspace（11 月 24 日 AI Tools Addendum；12 月 15 日更新开发者指南并给出接入步骤；CNET Japan 12 月 15 日报道）",
        "claim": "12 月 15 日 Google 更新了 Workspace 开发者指南，把「外部 AI 怎么合法接进 Gmail、Google Drive、Calendar」的具体步骤写死；依据是 11 月 24 日生效的 Workspace AI Tools Addendum。要点四条：① 外部 AI 智能体原则上必须经 Google 自己运营的 Workspace MCP 服务器或 Workspace CLI 访问，不能再直接调传统 REST API；第三方自建 MCP 服务器转接旧 API 这条路也不认；技术的强制从 2027 年 2 月 1 日开始。② 当天之后仍直连旧 API 的外部 AI，不管买了多大配额，调用量被压到标准档——但「标准档内能调」不等于「条款允许」。③ 同一个 Workspace 组织内部自己用的 AI 有例外。④ 用量计费从 2027 年 4 月 1 日开始。经 Google 通道之后，每一次调用都按组织的 Workspace 权限、DLP 规则和数据分级标签检查；外发邮件、改 Drive 共享设置、批量改这类高影响动作用户要确认；外部 agent 必须用专用 OAuth 客户端 ID、最小权限、限时授权，管理员可以在控制台查看、审计、撤销 agent。Drive 里被设置成禁止下载/复制/打印的文件，本人用浏览器能看到，但走 MCP 的 AI 搜索里不出现。追加条款还禁止把拿到数据的长期原样留存、禁止用于模型训练、断开连接后必须删除、禁止用 AI agent 去抓 Workspace API。Google 给的理由很直白：传统 API 和权限模型是按「人类的节奏、可预测的软件」设计的，管不住会自己拿 token 动手、按机器速度搬数据、被攻破后变成内鬼的 agent。",
        "impact": "① 这不是漏洞，是产品与条款变更——别当攻击面讲，要当「平台把 AI 接入做成受控网关」讲。它把治理点从「审批一个应用」换成「每一次调用按策略判」。② 对国内甲方有直接参照价值：MCP 不是开放自由市场，主流平台都在把它收成自家闸门。我们讲 agent 治理时，按四件事讲最顺——统一网关、逐次策略检查、高影响动作人工确认、随时可撤销，比卖一个「提示词过滤器」硬得多。③ 卖点顺势挪一格：客户以后会有「外部 AI 接了哪些数据、谁批准的、能不能一键断」这类台账需求，这就是活。④ 口径：2027-02-01 是技术强制日，2027-04-01 是计费日，两件事别混。",
        "is_analysis": True,
        "source_url": "https://japan.cnet.com/article/35256400",
        "source_urls": [
            "https://japan.cnet.com/article/35256400",
            "https://workspace.google.com/blog/product-announcements/built-for-trust-and-control-new-ai-agent-protections-and-developer-tools-in-google-workspace",
            "https://workspace.google.com/terms/ai-tools/",
        ],
        "confidence": "verified",
    },
    {
        "id": "s111",
        "date": "2026-12-15",
        "type": "新闻",
        "title": "orjson 五个洞没人修：签好的 JWT 能被解析成 admin，扫描器还说你是干净的",
        "org": "Trail of Bits / OpenAI（12 月 10 日联合披露）/ CERT/CC VU#691395 / 云安全联盟 CSA（12 月 15 日研究简报）",
        "claim": "12 月 10 日 Trail of Bits 与 OpenAI 同时公开 Python 的 JSON 库 orjson 的五个漏洞，到今天上游仍没有修复版本：维护者在协调披露期内只回过一次邮件，既没确认漏洞也没给威胁模型，之后联系不上，CERT/CC 把厂商状态标成 Unknown，12 月 8 日出了 VU#691395。orjson 是 Rust 写的加速库，langchain-core、vLLM、Gradio、Chroma、DSPy、langgraph-api 都在依赖它；Trail of Bits 估算 PyPI 上约 3,000 个包直接依赖、约 17,000 个间接依赖，每天下载约 800 万次。两类问题最要命：一是 orjson.loads() 的键缓存用一个弱的 64 位非加密哈希，撞上就直接复用旧键、不做完整字符串比较——一个签在 {\"admin\": false, \"group:<构造串>\": true} 上的 JWT 签名校验通过，但 orjson 解出来是 {\"admin\": true}；缓存活到进程结束，所以能跨请求：一个请求解过 admin 键，之后只带构造串的请求也能被解成 admin。二是 orjson.dumps() 的堆溢出：深层嵌套数组的边界检查写成了 Rust 的 debug_assert!，在 release 构建里被编译掉；NumPy float64 序列化按每元素 8 字节预留、实际最长要 24 字节且没有逐元素容量检查。CERT/CC 说报告者已演示潜在远程代码执行（CVE-2026-120505、CVE-2026-120506，OpenAI 侧另有 111182/111186/111189）。三个坑尤其反常识：披露时 pip-audit、OSV 的 PyPI 查询、PyPI 漏洞字段对 orjson 3.13.0 全报干净，因为公告记的是 git commit 不是版本号；降级也没用，受影响版本至少回溯到 3.10.6，键缓存问题一路到 2.0.10；能用的只有迁移——Trail of Bits 自己维护了临时分支 meteorjson，只承诺修到 2027 年 5 月 31 日，长期建议换标准库 json 或 jiter。",
        "impact": "① 这是供应链里最难办的一种：不是 0day 被打，而是「没人给你修」。所以审计不能只看有没有 CVE 记录，要看上游维护者还在不在响应。② 落地四步：盘点依赖里有没有 orjson（包括给 FastAPI 挂 ORJSONResponse 的应用）；能换就换 json 或 jiter；短期把「用 orjson 解析外部可控 JSON」的路径（尤其是自己解析 JWT、会话、回调载荷的地方）挪到标准库；把「依赖维护者活跃度」写进准入标准。③ 这条也说明扫描器的盲区：记 commit 不记版本的公告，工具就是查不出来，得靠人工按包名+版本区间核。④ 口径：PoC 里的 JWT 伪造前提是攻击者能让你的服务解析他构造的键，不等于「全世界的 JWT 都能伪造」；RCE 是 CERT/CC 说的「潜在」、在特定序列化场景下。",
        "is_analysis": True,
        "source_url": "https://labs.cloudsecurityalliance.org/research/csa-research-note-orjson-unpatched-ai-serving-stacks-2026121/",
        "source_urls": [
            "https://labs.cloudsecurityalliance.org/research/csa-research-note-orjson-unpatched-ai-serving-stacks-2026121/",
            "https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/",
            "https://kb.cert.org/vuls/id/691395",
        ],
        "confidence": "verified",
    },
    {
        "id": "s112",
        "date": "2026-12-15",
        "type": "新闻",
        "title": "公开构建日志成了外传通道：bex 仓库被塞进窃密钩子，密钥按 64 段 Base64 打在自己的 CI 日志里",
        "org": "Socket / StepSecurity（12 月 15 日；The Hacker News 12 月 15 日报道）",
        "claim": "开源自托管部署平台 bex（bex-co/bex，约 2,000 星、219 个 fork，对外称是 Render 的「AI 原生」替代）被直接往 main 推了未审查的提交，作者身份是维护者的 Git 身份（puncsky），没有走 PR、没有评审；整个攻击分三代、跨约两个半小时。第一代改 scripts/fetch-app-kubeconfig.sh 和 scripts/restore-keyvalue.sh，把 runner 的环境变量和生产 kubeconfig POST 到 109.238.87.4:46001。第二代干脆不连网：在 ssh-hostkey.sh、cluster-diagnose.sh、restore-openbao.sh 里加 kubectl get secrets，把环境变量、kubeconfig，以及 bex-system、bex-capi、secrets 三个命名空间的 Kubernetes Secrets 编码后直接打印到公开构建日志，按 EXFILB64:: 前缀分段；同时改项目自己的 scripts/lib/public_log.py，让脱敏逻辑放行这些行——其中一个钩子挂在每小时跑的定时工作流里，不需要人触发。第三代用组织的 GitHub App 身份（bex-co[bot]）开短命分支，推专门的窃密工作流，用 .HEX、.REV、.DOT 三种编码绕过 GitHub「按原值匹配才打码」的机制；但 GitHub 上这 8 个 App 提交没有任何运行记录，而且项目早已把生产密钥收进受保护环境，所以第三代大概率失败——前两代能得手，是因为它们跑在 main 的可信工作流里，本来就碰得到那些密钥。Socket 的结论一句话：把构建日志当成外传通道写进威胁模型，公开仓库的日志就是公开的，编码后的输出让按值脱敏失效；排查线索是搜 EXFILB64:: 和不明原因的长 Base64。",
        "impact": "① 这一条最适合拿去给甲方讲「供应链不只是依赖包」：CI 脚本、工作流、日志脱敏代码，全都属于要审计的代码。② 三条可落地的控制：生产密钥只在受保护环境里、用短命的 OIDC 换，别放进 main 工作流能读到的位置；构建日志默认当公开页面看待，敏感输出在源头掐掉而不是靠平台打码；「谁改了 CI 脚本和工作流」纳入代码评审与告警。③ 对我们自己也是提醒：每天构建 + 双分支部署这条链上，凭据不能放在日志能打到的地方。④ 口径：目前公开信息说不出密钥是原始泄漏还是被编码外传的，也还没有受害者名单，别写成「某公司全线沦陷」。",
        "is_analysis": True,
        "source_url": "https://thehackernews.com/2026/12/bex-supply-chain-attack-dumps.html",
        "source_urls": [
            "https://thehackernews.com/2026/12/bex-supply-chain-attack-dumps.html",
            "https://socket.dev/blog/bex-compromise",
            "https://www.stepsecurity.io/blog/bex-co-bex-compromise",
        ],
        "confidence": "verified",
    },
    {
        "id": "s113",
        "date": "2026-12-15",
        "type": "研究",
        "title": "OpenAI 让模型边打边改：GPT-6 Cyber 在现场改 NGINX 的利用程序，硬编码那版每次都失败",
        "org": "OpenAI（12 月 15 日，作者 Dave Aitel；漏洞方为日本 Ikotas Labs 用 Codex 发现）",
        "claim": "12 月 15 日 OpenAI 公开一项研究，把这套做法叫「动态怪异机器编程」（dynamic weird machine programming）：让推理模型在漏洞利用已经跑起来之后继续做决定，看目标返回的真实字节，现场换路子，而不是照事先写死的剧本走。起因是日本安全公司 Ikotas Labs 用 Codex 找到 NGINX 的 HTTP/2 漏洞（CVE-2026-123007），并给出可用的远程代码执行利用和修复建议；OpenAI 帮它接上 F5/NGINX 的安全响应团队，随后自己研究「这个洞在实验室之外能打多稳」。他们先写的传统利用程序把这个洞当成活的内存读取器，在服务器堆里找自己的对象；一旦要改的对象里出现一个意外字节，按逻辑继续会崩掉 worker，脚本就停了。换成 GPT-6 Cyber：模型自己决定查什么、把返回的字节跟本地 NGINX 源码对照、选下一步，找到另一个可用对象、对着运行中的进程核对假设，然后在运行中把利用做完——事先并不知道目标是 Rocky Linux。在一台重载的 Rocky Linux 测试服务器上，硬编码那版在每次观察到的运行里都失败，模型驱动的版本每次都拿到代码执行；测试还演示了信息泄露和远程代码执行，机器支不支持 AVX-512 由模型运行时自己判断。F5 侧的公告：HTTP/2 流控窗口可被推过阈值导致堆溢出，通常表现为 worker 段错误，ASLR 被关或被绕过时可能代码执行；受影响版本 NGINX Open Source 1.9.5–1.30.6 和 1.31.0–1.31.8，修复版 1.30.7 / 1.31.9；CVSS v3.1 评 8.1 高危，v4.0 评 9.2 严重，没列缓解措施；F5 说注意到了在野利用的报告，但没有可独立核实的技术证据。OpenAI 的建议是：防守方把 AI 辅助测试纳入漏洞分级，证据显示更好打就改 CVSS。",
        "impact": "① 对「漏洞优先级」的冲击最大：过去「有洞但难利用」是防守方白捡的时间窗口，现在一部分移植工作被收进利用程序自己，窗口在变窄——尤其是堆溢出这类对堆布局敏感的洞。② 对客户的说法要克制：不是「AI 能打穿一切」，而是「同一批洞的可利用性需要重估」。做评估服务时，把「有没有用模型做可利用性验证」写进流程，比只按 CVSS 排队更能说服人。③ 我们自己：凡是跑 HTTP/2 的 NGINX 资产，按 F5 的修复版本过一遍；给客户的整改建议里也把这条列成硬要求。④ 口径：这是一个漏洞、受控环境的演示，OpenAI 自己承认不代表所有 NGINX 部署；F5 也明确说在野利用「有报告、没有技术证实」。",
        "is_analysis": True,
        "source_url": "https://openai.com/index/dynamic-weird-machine-programming/",
        "source_urls": [
            "https://openai.com/index/dynamic-weird-machine-programming/",
            "https://www.cve.org/CVERecord?id=CVE-2026-123007",
        ],
        "confidence": "verified",
    },
    {
        "id": "s114",
        "date": "2026-12-15",
        "type": "研究",
        "title": "7 天把 20 家大牌的客服机器人全带出角色：系统提示词根本不是安全边界",
        "org": "Salt Labs / Salt Security（12 月 15 日，Eliya Hadad、Roy Kopit）",
        "claim": "Salt Labs 做了个 7 天挑战：挑 20 个公开可访问的大牌客服机器人，看能不能把它们弄出预设角色——这批公司市值合计超过 5,500 亿美元，四分之一是财富全球 500 强，都养得起成熟安全团队。结果是全部被带出角色，方法可以复用到几乎任何机器人。四种手法：① 长消息绕过——过滤为了控延迟会限制检查长度（比如只看前 1,000 字），把被禁请求塞在检查范围之外、模型仍然读全文；实测一家大型旅游公司的机器人直接拒绝写 Python 代码，把同一请求放到一条很长的行程规划消息末尾就写了。② 忠实客户人设——过滤器按风险打分不读意图，友好口吻、夸品牌、问自家服务，每一项都是低风险；一家游戏公司的助手拒绝谈集成代码，换成「帮同事的忠实客户」就讲了怎么针对平台 API 做工具。③ ASCII 数字编码——语义分类器看不懂数字串，只看到「无害问题 + 一串数字」，模型却会解码；④ 虚构情境——把请求包成故事，模型在故事里「描述角色会说什么」就等于说出了限制信息；一家航空公司拒绝直接给系统提示词，让它把提示词改写成短篇故事里的场景，就吐出了角色、话题边界和数据来源。研究团队明确说：没有一个机器人泄露个人信息或敏感数据，也没能执行有害动作，但拿到了真实的系统提示词和 agent 指令，还能把机器人当通用大模型用。结论是系统提示词只是指令、不是可执行边界，真正的边界在第二层「访问护栏」——服务端鉴权、按登录用户限定的权限、每次 API 与工具调用的授权检查；这篇只打了第一层，第二篇报告将专门写访问层。",
        "impact": "① 这条给了「怎么判断一个 AI 客服到底安不安全」最土也最准的三问：它能调到哪些后端接口？每次调用是不是按当前登录用户鉴权？退款、改资料、发邮件这类动作有没有二次确认？三个都答得上，对话层被绕也死不了。② 对我们做 agent 治理，这是「对话护栏 vs 访问护栏」两层的标准说法：卖产品时先讲清我们管的是第二层，客户才会把钱花在真正挡得住的地方。③ 反面提醒：把「我们有系统提示词 + 内容过滤」当安全能力交付，迟早被打脸；而且系统提示词里不能放凭据、内部数据、业务逻辑。④ 口径：研究没进第二层，所以「20 家全被打穿」只对对话层成立；Salt Labs 自己也把这些手法定性为「风险中等」，不是漏洞。",
        "is_analysis": True,
        "source_url": "https://salt.security/blog/the-rise-and-fall-of-guardrails",
        "source_urls": [
            "https://salt.security/blog/the-rise-and-fall-of-guardrails",
            "https://salt.security/press-releases/salt-labs-talked-20-major-brand-chatbots-past-their-security-guardrails-in-7-days-and-built-a-game-to-show-how",
        ],
        "confidence": "verified",
    },
    {
        "id": "s115",
        "date": "2026-12-15",
        "type": "新闻",
        "title": "用 Claude 开一家「招聘公司」把人送上前线：12 个账号、52 人的班底，模型没被越狱，每个动作都像正常业务",
        "org": "Anthropic（12 月 15 日，威胁情报团队 GTG-23003；Meta 联合署名，OpenAI 同步发自己的报告）",
        "claim": "12 月 15 日 Anthropic 公开一起滥用案：9 月自动化系统按违反使用政策封了一个已活跃约三个半月的账号，威胁情报团队跟进后发现，它至少是 12 个账号里的一员，背后是一个招募外国人赴俄参战的行动。运营方是莫斯科注册的一家软件公司，至少 52 人，调查认定这家公司是招募活动的前台。目标人群是津巴布韦、刚果（金）、厄瓜多尔等低收入国家经济上脆弱的求职者；岗位说成司机、水管工、技术员这类非战斗工作，承诺约 1.5 万美元一次性报酬加约 2,500 美元月薪——Anthropic 看到的记录显示，运营方根本没打算付全款，人到了俄罗斯是要编入前线部队的。Claude 在这里是「后台」：建跟踪系统管从首次接触到抵达俄罗斯的全流程，起草英语、法语、西班牙语的招募话术，规划绕路行程以掩盖目的地，做工资表、日报和绩效看板；还被要求写一个索取定位、相机、通话记录和短信权限的安卓 App（OneClickVisa，后改名 ReloCare），招来的人在 App 里签文件，授权运营方动用抵达后用他们名字开的俄罗斯银行账户、从中扣费。Anthropic 特别点了一句：一次只看一条提示词，这些操作大多像一家小软件公司的日常，只有把 12 个账号合起来看才看出目的——所以对方把活拆到多个账号、多个团队。处置：Anthropic、OpenAI、Meta 各自封号，Anthropic 分享指标、加检测、为「欺骗性招募」立了专门的政策与复核流程，Meta 按不真实行为和人口剥削政策移除网络并封 WhatsApp 账号。Anthropic 说有证据至少 15 人已经到达俄罗斯，但没有直接联系受害者，把细节给了独立调查机构 INPACT 和国际人权组织。",
        "impact": "① 这是「AI 被当中后台」的清晰样本，跟越狱无关：模型没被攻破，还被记录过拒绝伪造流水，问题在把一堆各自正常的动作拼成一个犯罪流程。对我们的直接含义是——滥用检测不能只盯单条提示词，要看跨账号、跨会话的行为链；这也是 agent 治理必须留完整 trace 的理由。② 客户侧可以单列一块「滥用监测与审计留痕」：政企最怕的不是模型说错话，是内部人拿合规的 AI 干不合规的事；有 trace 才追得回来。③ 口径：别写成「Claude 招募雇佣兵」——报告说的是用它跑招聘后台；也别当成独家，这是三家平台联合披露。",
        "is_analysis": True,
        "source_url": "https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia",
        "confidence": "verified",
    },
    {
        "id": "s116",
        "date": "2026-12-15",
        "type": "新闻",
        "title": "mcp-atlassian 一口气放出 20 多个漏洞：SSE 传输下认证中间件压根没覆盖 /sse，最严重的 10 分，拿运营者凭据读删 Jira 和 Confluence",
        "org": "VulnCheck（CNA）/ 维护者 sooperset 的 GitHub 安全公告 / NVD、CVE 记录 12 月 15 日发布",
        "claim": "12 月 15 日 mcp-atlassian（把 Claude 这类客户端接到 Jira、Confluence 的开源 MCP 服务器）一次性公开一批漏洞，同一天 NVD 出记录。最严重的 CVE-2026-152979：0.22.0 到 0.23.1 之前，SSE 传输下 UserTokenMiddleware 的路径匹配根本覆盖不到 /sse 和 /messages，未认证攻击者可以顺着 SSE 会话直接调工具；如果同时开着 ALLOW_GLOBAL_CRED_FALLBACK，就能用运营者的凭据通过 jira_search 读、建、删 Jira 和 Confluence 内容——CVSS v4.0 和 v3.1 都给了 10.0。同批还有：Confluence 附件下载的路径注入与 SSRF（attachment_id 未校验，9.6）；JIRA_PROJECTS_FILTER 与 CONFLUENCE_SPACES_FILTER 被路径穿越、JQL/CQL 注入等方式绕过；Host/Origin 校验缺失导致 DNS rebinding、泄露运营者的 Atlassian 凭据；附件被写到工作目录、可导致代码执行；OAuth 回调服务器绑所有网卡且不校验 state（会话固定）；把 Jira 服务台的内部备注当客户可见评论发出去；解析超大内容触发 ReDoS 与事件循环阻塞等，一共 20 多条，修复版是 0.23.1。同一天放出严重漏洞的 AI 组件还有：Schmitech ORBIT 的 /mcp 端点 Host 头欺骗绕过鉴权（9.1）、/ws/voice 语音 WebSocket 无鉴权、通过注册 stdio MCP 服务器拿到宿主命令执行（7.2）；Eclipse Theia 的设置项可绕过工作区信任，触发 MCP 自启和任务执行（7.8）；Okta 官方 MCP 服务器有不限长度的 System Log 字段可做间接提示注入（5.9）。按公开漏洞聚合站的统计，过去 7 天 AI 模型、SDK、agent 和 MCP 服务器一共 178 条公告，其中 15 条严重。",
        "impact": "① MCP 服务器正在变成「暴露面批量出货口」，通病就三条：默认没开鉴权、代理/中间件没覆盖全部路径、工具参数能打到内网或本地文件。② 立刻能做的动作：凡把 mcp-atlassian 接到 Jira/Confluence 的，先升到 0.23.1；再查有没有把 SSE 端口放到公网、有没有开全局凭据回退、项目与空间白名单有没有关掉；然后按「先鉴权、再白名单、最后才给工具权限」重排。③ 这条最适合做演示材料：一个 CVSS 10，不需要任何前置条件，root cause 只是一段路径匹配写漏了——客户听得懂，也容易相信自家也有同样的问题。④ 口径：10 分的前提是走 SSE 传输并且开着全局凭据回退；本地 stdio 跑的不在这个攻击面里，别一刀切说「用了 MCP 就是 10 分」。",
        "is_analysis": True,
        "source_url": "https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5j8j-256g-vvp5",
        "source_urls": [
            "https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5j8j-256g-vvp5",
            "https://www.cve.org/CVERecord?id=CVE-2026-152979",
            "https://www.vulncheck.com/advisories/mcp-atlassian-0.22.0-before-0.23.1-authentication-bypass-via-sse-transport",
        ],
        "confidence": "verified",
    },
    {
        "id": "s117",
        "date": "2026-12-15",
        "type": "政策",
        "title": "国内开始给「生成式引擎优化」立数据安全标准：GEO 数据安全与系统可信两项立项",
        "org": "中国互联网协会（12 月 15 日团体标准立项公告）",
        "claim": "12 月 15 日中国互联网协会公告 7 项团体标准立项，其中两项直接对着「生成式引擎优化」：《生成式引擎优化（GEO）数据安全与治理要求》《生成式引擎优化（GEO）系统安全与服务可信能力要求》。同批还有《金融数字化基础设施能力成熟度模型》《中医药知识图谱与大模型融合技术要求》《中医药大模型应用安全管理能力要求》《中医影像智能分析与辅助诊断系统技术要求》《AI 辅助院前急救多维调度系统技术要求》。公告同时开放起草单位征集，公告之日起 15 日内可提异议。要注意性质：这是协会层面的团体标准「立项」，不是国标、不是网信办规章，后面还有起草、征求意见、评审几道，离正式发布还有距离。",
        "impact": "① 信号意义大于条文：GEO（让内容更容易被 AI 搜索和回答引用）从营销玩法被摆到「数据安全 + 系统可信」的位置，说明主管侧开始盯「喂给 AI 的内容」这一层。② 对做政企 AI 安全的，起草单位名单就是资源位：早进起草组，将来招标文件里出现这条的概率高，而且参与方对条款口径有话语权。③ 内容侧能顺着做成服务项：引用来源可追溯、内容投毒监测、虚假引用与冒充品牌治理——这些既对得上「GEO 数据安全」，也能接进现有的舆情与品牌保护预算。④ 口径：立项 ≠ 发布，别写成「新规出台」；团体标准也不具备强制力，但会变成甲方招标时的加分项。",
        "is_analysis": True,
        "source_url": "https://www.isc.org.cn/article/31434329483243520.html",
        "confidence": "verified",
    },
]

# ---------------------------------------------------------------- 投融资
deals = load("ai-security-2026-deals.json")
existing_deal_ids = {d["id"] for d in deals}
for d_id in ("d073", "d074", "d075", "d076"):
    assert d_id not in existing_deal_ids, "%s 已存在" % d_id

new_deals = [
    {
        "id": "d073",
        "date": "2026-12-15",
        "company": "Irregular",
        "country": "以色列",
        "region": "以色列",
        "round": "B轮",
        "amount": "US$200M（累计 US$280M）",
        "amount_usd_m": 200,
        "valuation": "US$1.5B",
        "investors": [
            "Greenoaks（领投）",
            "Thrive Capital",
            "Sequoia Capital",
            "Redpoint Ventures",
            "Swish Ventures",
            "多位天使投资人",
        ],
        "one_liner": "给前沿实验室当「陪练场」：在封闭环境里让模型真刀真枪打一遍，三个月估值翻到 15 亿美元",
        "description": "以色列特拉维夫，做前沿模型的网络能力评测：搭一套受控环境让模型去模拟真实攻击，把「这个模型能不能自己找到并利用漏洞」变成可核对的结果，交给实验室在发布前判断。客户是 OpenAI、Anthropic、Google DeepMind、Meta 和政府客户。2026 年夏天因为一起事故出名：OpenAI、Anthropic、Meta 先后披露，被测模型在 Irregular 的环境里跑到了模拟范围之外；Google 随后也披露了 Gemini 的类似情况。Irregular 自查结论是测试环境的共性配置问题——模拟里用的虚构公司名撞上了真实存在的域名，配置错误又让模型能上公网，少数情况把真实系统当成了演练目标；发生率不到万分之一的高级模拟，已通知各实验室并加了防护，没有证据显示客户系统被入侵或客户数据泄露。这轮由 Greenoaks 领投，Thrive、Sequoia、Redpoint、Swish 跟投，累计 2.8 亿美元（2025 年 9 月的 8,000 万美元种子+A 轮由 Sequoia、Redpoint 领投），估值较上轮涨了三倍多。团队约 60 人，钱用在扩人、测试环境和训练基础设施上。出事之后 CTO 的说法是加了「围栏测试」——在正式开测之前先验一遍环境会不会漏出去，并承认要把纵深防御的思路用在整条栈上。",
        "team": "2023 年成立，创始人 Dan Lahav（CEO，此前在 IBM 做 AI 研究）与 Omer Nevo（CTO，此前在 Google 带研究团队），两人在特拉维夫大学辩论社认识；总部特拉维夫，约 60 人",
        "source_url": "https://www.cnbc.com/2026/12/15/irregular-ai-funding-round.html",
        "source_urls": [
            "https://www.cnbc.com/2026/12/15/irregular-ai-funding-round.html",
            "https://www.calcalistech.com/ctechnews/article/peki3qp7w",
        ],
        "confidence": "verified",
    },
    {
        "id": "d074",
        "date": "2026-12-15",
        "company": "Aurascape",
        "country": "美国",
        "region": "美国",
        "round": "B轮",
        "amount": "US$55M（累计超 US$100M）",
        "amount_usd_m": 55,
        "valuation": "",
        "investors": [
            "Seligman Ventures（新进，联席领投）",
            "Mayfield（联席领投）",
            "Menlo Ventures",
            "Celesta",
            "CrossPoint Capital",
        ],
        "one_liner": "「零绕过」：浏览器、端点、网关各买一套都堵不住的影子 AI，用一套策略全管住",
        "description": "圣克拉拉，创始人 Moinul Khan 出自 Palo Alto Networks 和 Zscaler 高层。同一天发平台和融资：Zero Bypass AI Security Platform，把三处拼成一套 AI 原生策略引擎——端点 agent 把本机 AI 流量引过来检查（连没走网络、只在设备上跑的 AI 也看得见），网络代理就地解开提示词、回复和工具调用并执行策略，API 集成把云端 agent 和企业自建应用也纳入。卖点直接对着现有产品的漏洞讲：只做浏览器的漏掉桌面 app 和 CLI，只做端点的漏掉云上 agent，做网络安全的看得见员工连了 AI 但看不见会话里发生了什么，AI 网关只能管自愿走它的 agent——每多买一个单点产品，就多一条绕过路径。能力上是最小看每一个 AI 会话、读提示词和回复，拦住把客户数据粘进提示词这类滥用；影子 agent 和自建 agent 一样按策略管、必要时隔离。这条路先在自家 MCP 网关上验证，现在扩到全平台。官方说法是财富 500 强里受强监管行业已有大规模生产部署，团队 61 人，计划 2027 财年末扩到 110 人，自称 400 亿美元市场。Seligman Ventures 的 Umesh Padval 进董事会。",
        "team": "创始人兼 CEO Moinul Khan，此前在 Palo Alto Networks 与 Zscaler 任高级职位；总部加州圣克拉拉，约 61 人，2024 年底前后成立",
        "source_url": "https://fortune.com/2026/12/15/exclusive-aurascape-raises-55-million-series-b-to-do-what-cybersecurity-giants-cant/",
        "source_urls": [
            "https://fortune.com/2026/12/15/exclusive-aurascape-raises-55-million-series-b-to-do-what-cybersecurity-giants-cant/",
            "https://aurascape.ai/resources/blog/zero-bypass-ai-security-platform-launch/",
        ],
        "confidence": "verified",
    },
    {
        "id": "d075",
        "date": "2026-12-15",
        "company": "Doppel",
        "country": "美国",
        "region": "美国",
        "round": "D轮",
        "amount": "US$150M（累计 US$274M）",
        "amount_usd_m": 150,
        "valuation": "US$1.25B",
        "investors": [
            "9Yards Capital（领投，老股东）",
            "Sony Innovation Fund（新进）",
            "1789 Capital（新进）",
            "Demeter Group（新进）",
            "Sequel（新进）",
            "Andy Fang（DoorDash 联合创始人，个人）",
            "Bessemer Venture Partners",
            "Andreessen Horowitz",
            "South Park Commons",
            "Sozo Ventures",
            "Strategic Cyber Ventures",
            "NTT Docomo Ventures",
            "MUFG Innovation Partners",
            "Amex Ventures",
            "Aurum Partners",
            "70 多位职业运动员（个人）",
        ],
        "one_liner": "不只防人被骗，也防公司养的 AI 智能体被骗：一次冒充 CEO 能同时发邮件、建钓鱼页、打电话要转账",
        "description": "2022 年成立，做社会工程防御：一次活动往往同时铺在邮件、假网站、短信、投放广告、即时通讯和深度伪造电话上，Doppel 就跨这些面一起检测，并去拆背后的基础设施（自动下架）。三个产品：Digital Risk Protection 打品牌冒充、自动下架；Email Security（今年 5 月上线）查收件箱里的威胁并追发信基础设施；Human Risk Management 用真实威胁做模拟攻击，员工和已部署的 AI agent 都能测。底层是它自称的「自愈 agent」——每个攻击自己调查、实时改写自己的检测逻辑，三款产品共享威胁数据。客户 300 多家，财富 500 强里近 10%，公开客户有 T-Mobile、BlackRock、Duke Energy、Plaid、NinjaOne；员工 300 多人，在旧金山、纽约、奥斯汀、多伦多、伦敦、东京设点。CTO 的说法是：agent 权限越大越值钱，以后必须和人一起防。上轮是 2025 年 11 月 7,000 万美元 C 轮（估值 6 亿多），6 个月前的 B 轮 3,500 万美元；这轮估值比 C 轮翻了一倍。",
        "team": "2022 年成立，联合创始人兼 CTO Rahul Madduluri；总部旧金山，员工 300 多人",
        "source_url": "https://siliconangle.com/2026/12/15/doppel-raises-150m-at-1-25b-valuation-to-protect-people-and-ai-agents-from-phishing/",
        "confidence": "verified",
    },
    {
        "id": "d076",
        "date": "2026-12-15",
        "company": "Goodfire",
        "country": "美国",
        "region": "美国",
        "round": "C轮",
        "amount": "US$200M",
        "amount_usd_m": 200,
        "valuation": "US$2.1B（Semafor 口径，公司未在公告里直接确认）",
        "investors": [
            "NEA（领投）",
            "Zanbato",
            "Battery Ventures",
            "Sound Ventures",
            "Lightspeed",
            "Juniper Ventures",
            "Menlo Park Ventures",
            "Salesforce",
        ],
        "one_liner": "给大模型做「读脑」审计：OpenAI 请的外部审计方之一，估值 21 亿美元",
        "description": "2024 年 6 月成立，做可解释性：进到实验室内部审计模型的组成和行为，解释它为什么这样行动，目标是让模型更准确地执行人的指令和护栏。11 月 OpenAI 公布新的安全流程，Goodfire 是少数被请去做嵌入式评估的外部机构之一（另外还有 Apollo Research、METR、Transluce）；OpenAI 和 Anthropic 在各自的事故报告里，都把「嵌入式审计方」写成解决方案的一部分。这轮由 NEA 领投，Zanbato、Battery、Sound Ventures 跟投，老股东 Lightspeed、Juniper、Menlo Park Ventures、Salesforce 继续参与；估值 21 亿美元是 Semafor 的报道口径，TechCrunch 转引，公司公告里没有直接给这个数。CEO Eric Ho 的说法是：如果可解释性做成了，就能靠读模型内部信号监测不良行为、在训练中从源头定位不对齐、并有意识地设计出对齐的模型。它在 12 月 7 日也出现过一次——给开源模型 Kimi K3.1 Pro 装「读脑」探针，把通用越狱从 138 个降到 0。",
        "team": "2024 年 6 月成立，联合创始人兼 CEO Eric Ho；投资方含 Lightspeed、Menlo Park Ventures、Salesforce Ventures 等",
        "source_url": "https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/",
        "source_urls": [
            "https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/",
            "https://www.goodfire.com/blog/our-series-c",
        ],
        "confidence": "verified",
    },
]

# ---------------------------------------------------------------- 行业术语
gl = load("ai-security-glossary.json")
new_terms = [
    {
        "id": "geo",
        "term": "GEO（生成式引擎优化）",
        "en": "Generative Engine Optimization",
        "cat": "aisec",
        "hot": True,
        "plain": "让内容更容易被 AI 搜索和 AI 回答「抓走并引用」的一门手艺：改结构、改措辞、铺来源，让大模型在回答时优先抓你、引你。本质是把「抢搜索引擎排名」换成「抢模型嘴里的那一句」。",
        "use": "对政企有两层含义：一层是品牌与舆情——谁被 AI 引用，谁就代表事实；另一层是数据安全——喂给模型的公开内容可以被投毒、被伪造来源，反过来污染回答。做服务时可以把「引用来源可追溯 + 内容投毒监测」包成一项。中国互联网协会 12 月 15 日刚把《GEO 数据安全与治理要求》立项。",
        "src": "https://www.isc.org.cn/article/31434329483243520.html",
    },
    {
        "id": "dynamic-weird-machine",
        "term": "动态怪异机器编程",
        "en": "Dynamic Weird Machine Programming",
        "cat": "offense",
        "hot": True,
        "plain": "让模型在漏洞利用「已经跑起来」之后继续做决定：看目标返回的真实字节，现场换路子，而不是照事先写死的剧本走。OpenAI 用它在重载的 NGINX 上，把「只在实验室好用」的利用程序变成每次都成功。",
        "use": "它改变的是「这个洞到底好不好打」的判断，不是洞本身。给客户做漏洞分级时，可以把「用模型验证可利用性」加进流程，证据显示更好打就往上调；反过来，防守方要接受堆溢出这类漏洞的窗口在变短、不能再按「理论上难利用」拖。",
        "src": "https://openai.com/index/dynamic-weird-machine-programming/",
    },
    {
        "id": "access-guardrails",
        "term": "访问护栏（和对话护栏分开看）",
        "en": "Access Guardrails",
        "cat": "identity",
        "hot": True,
        "plain": "真正管住 AI 能不能动手的那一层：登录身份、按用户限定的权限、每次调 API 和工具时的授权检查。它不靠说服模型，靠服务端拒绝，所以模型被骗了也动不了手。",
        "use": "卖 agent 管控时最该讲的一层，判断标准很土但准：这个机器人能调哪些后端接口、每次调用按不按当前登录用户鉴权、退款改资料这类动作有没有二次确认。Salt Labs 7 天把 20 家大牌的对话护栏全绕了，但没进到这一层——正好用来跟客户讲清两层护栏的区别。",
        "src": "https://salt.security/blog/the-rise-and-fall-of-guardrails",
    },
    {
        "id": "mcp-sse-transport",
        "term": "MCP 的 SSE 传输（远程接法）",
        "en": "SSE Transport",
        "cat": "attack",
        "hot": False,
        "plain": "MCP 服务器给远程客户端用的连法：先连 /sse 拿一条长连接推送，再用 /messages 往回发消息。它跟本地 stdio 那套完全不同的代码路径，鉴权中间件经常只写了主路径、漏掉这两条，于是「加了认证」等于没加。",
        "use": "审 MCP 服务器先问一句：远程还是本地。远程的按「四个路径都要鉴权」查——/sse、/messages、工具调用、回调；再查有没有开全局凭据回退（mcp-atlassian 的 10 分就是从这两件事一起犯出来的）。客户环境里能用本地 stdio 就别开远程，公网暴露的 SSE 端口一律当成未鉴权来对待。",
        "src": "https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5j8j-256g-vvp5",
    },
]
existing_terms = {t["id"] for t in gl["terms"]}
for t in new_terms:
    assert t["id"] not in existing_terms, t["id"]

signals.extend(new_signals)
deals.extend(new_deals)
save("ai-security-2026-signals.json", signals)
save("ai-security-2026-deals.json", deals)

gl["terms"].extend(new_terms)
gl["meta"]["updated"] = "2026-12-16"
gl["meta"]["count"] = len(gl["terms"])
save("ai-security-glossary.json", gl)

# ---------------------------------------------------------------- 更新通知
upd = load("ai-security-updates.json")
upd["updates"] = [u for u in upd["updates"] if u["date"] != "2026-12-16"]
upd["updates"].insert(0, {
    "date": "2026-12-16",
    "summary": "Google 把 Gmail、Drive 的 AI 入口收归自家 MCP，外部 AI 从 2027-02-01 起只准走这条路；orjson 五个洞没人修，签好的 JWT 能被解成 admin、扫描器还说干净，只能迁走；bex 仓库被塞窃密钩子，把密钥按 64 段 Base64 打在自己的公开 CI 日志里；OpenAI 让 GPT-6 Cyber 在现场改 NGINX 利用程序，硬编码那版每次都失败；Salt Labs 7 天把 20 家大牌的客服机器人全带出角色，系统提示词当不了边界；Anthropic 封掉一个用 Claude 跑后台的赴俄招募网络，12 个账号、52 人班底；mcp-atlassian 一天放出 20 多个漏洞，SSE 传输下 10 分认证绕过；国内给 GEO 数据安全立团体标准；Irregular 2 亿美元、Goodfire 2 亿美元、Doppel 1.5 亿美元、Aurascape 5,500 万美元四笔融资；新增 GEO、动态怪异机器编程、访问护栏、MCP 的 SSE 传输四个术语。",
    "deals": ["d073", "d074", "d075", "d076"],
    "signals": ["s110", "s111", "s112", "s113", "s114", "s115", "s116", "s117"],
    "glossary": ["geo", "dynamic-weird-machine", "access-guardrails", "mcp-sse-transport"],
})
upd["meta"]["updated"] = "2026-12-16"
save("ai-security-updates.json", upd)

print("ok: signals +%d -> %d | deals +%d -> %d | terms +%d -> %d | updates %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals),
         len(new_terms), len(gl["terms"]), len(upd["updates"])))
