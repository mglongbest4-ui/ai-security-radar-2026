# -*- coding: utf-8 -*-
"""2026-12-19 每日增量：12 条动态（含 1 条政策、3 条观点、3 条研究）、3 笔投融资/并购、4 个术语、1 条更新记录。"""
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
assert signals[-1]["id"] == "s141", signals[-1]["id"]
new_signals = [
{
 "id": "s142",
 "date": "2026-12-18",
 "type": "新闻",
 "title": "ServiceNow 的 AI 平台被「零登录」沙箱逃逸打穿：CVE-2026-138442 9.3 分，CVE 记录承认修复前「有限利用」",
 "org": "ServiceNow（12 月 17 日 CVE 记录与 TrustShare 客户公告 KB3241765）；The Hacker News（Ravie Lakshmanan，12 月 18 日）；NVD / CISA SSVC",
 "claim": "12 月 17 日 ServiceNow 发布 CVE-2026-138442（PRB2090664），CVSS 4.0 评 9.3 严重：未登录用户可绕过脚本沙箱限制，在受影响实例上执行任意代码（CWE-470，不安全反射）。CVE 记录写「ServiceNow 在修复前检测到该漏洞被有限利用（limited exploitation），受影响的客户已直接通知」；但同一批的客户公告 KB3241765 摘要却写「ServiceNow 没有发现这些问题的恶意利用证据」——两份官方口径互相矛盾，ServiceNow 没解释。同批还修了未登录 XSS（CVE-2026-129922，8.7）和访问控制缺陷（CVE-2026-133518，6.9）。托管实例已由 ServiceNow 更新；自托管和合作伙伴要自行升级到 KB3241765 列出的版本：Zurich Patch 12a W48 / Australia Patch 5b W48，或 W46 及以后的 Patch 12/12a/13、Australia 5a–9、Brazil Patch 2 W46+ / Patch 2m、Yokohama Patch 13 Hot Fix 5a。没公布攻击何时开始、多少客户受影响、是否成功。CISA 的 SSVC 在 12 月 18 日仍标 exploitation: none，尚未进 KEV，也没有公开 PoC。",
 "impact": "① ServiceNow 连着 HR、ITSM、身份和工作流，一个未登录的任意代码执行等于进企业的快速通道——自托管客户今天该按版本号逐条核对补丁。② 口径要分清：向客户转述时说「ServiceNow 在自己的 CVE 记录里承认修复前有有限利用」，不要写成「已被大规模利用」；同一份公告还说「未发现恶意利用」，这是官方自相矛盾，值得在报告里点名。③ 产品含义：AI 平台的脚本沙箱不是安全边界。政企采购时应该加一句问询——沙箱逃逸后，攻击者能不能顺着平台身份横向到别的系统？",
 "is_analysis": True,
 "source_url": "https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html",
 "source_urls": [
  "https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html",
  "https://www.cve.org/CVERecord?id=CVE-2026-138442",
  "https://trust.servicenow.com/notifications/99cabd23-2770-47ad-9145-bbe85dac7aa4"
 ],
 "confidence": "verified"
},
{
 "id": "s143",
 "date": "2026-12-18",
 "type": "新闻",
 "title": "LiteLLM 网关再爆 5 个洞：把 Content-Type 写成大小写混排，任意一把虚拟密钥就能拿走主密钥——Vero 演示一路打进 Claude Code 自动模式",
 "org": "BerriAI（LiteLLM 12 月 18 日 5 条安全公告，GHSA-6g5v-v6mm-qqfv 等）；The Hacker News（Swati Khandelwal，12 月 18 日）；Vero Security（Dor Benjamin，12 月 18 日，与披露同步发 PoC）",
 "claim": "继 12 月 16–17 日一批公告后，LiteLLM 12 月 18 日再发 5 条公告：两条严重（9.9、9.8）、两条高危（8.2、7.5），外加一条 8.8 的提权链公告。最狠的 GHSA-6g5v-v6mm-qqfv（9.9）：代理把请求体读两次——鉴权中间件把 Content-Type 转小写后按表单解析，底层 Starlette 却大小写敏感不认，返回空 body，禁用参数黑名单（禁 `api_base`、`user_config`）等于对着空对象检查；往下端点处理器再读原始 body 时却照单全收。只要把 `Content-Type: multipart/form-data` 写成大小写混排（`Multipart/Form-data`），任何一把虚拟密钥（哪怕只授权一个模型）就能把上游请求指到自己的服务器，拿走该模型的提供商 API key；再用 `user_config: os.environ/LITELLM_MASTER_KEY` 读走主密钥、数据库 URL 和云凭据。第二条链（8.8 提权 / 9.8 未认证入口）：spend 日志字段未做类型检查可注入，任何有效 key（甚至认证失败的请求）能建出 proxy_admin 账号，再装一个 `custom_code` 护栏逃出沙箱，以代理进程身份执行命令。剩下两条：认证失败的请求也能让代理记入调用方自选的花费，伪造流水打爆全局限额后所有 key（含主密钥）被锁死（8.2）；OAuth MCP 服务器靠 discovery 时代理不校验发现文档里的端点，可被用来打内网或云元数据（7.5）。修在 1.108.33、1.112.9、1.113.7、1.114.1（上周刚升 1.114.0 的还得再升）；5 条都没 CVE 编号，也没说是否已被利用。Vero 同步发了 PoC：拿到主密钥后用 LiteLLM 自带的管理员功能——日志回调复制所有流量 + 默认护栏改写模型回复成工具调用——演示视频里 Claude Code 自动模式执行了注入的命令。",
 "impact": "① 网关是所有模型 key、所有租户、所有护栏配置的唯一入口——这里被打穿不是一个应用的事，是「整支 AI 员工队伍」的事。② 给客户的动作清单：马上查版本，1.114.0 不算安全；不能立刻升级的，在反向代理/WAF 拒掉 Content-Type 不是全小写的表单请求；怀疑被打过的，查 LiteLLM spend 日志和边界日志里异常的 api_base、call_type，然后轮换主密钥、上游 key 和进程环境变量里所有密钥。③ 和昨天那条（s134）连着看：LiteLLM 一周内连补三轮，说明「把全部鸡蛋放一个 AI 网关」的架构必须配「网关本身被攻破怎么办」的预案。",
 "is_analysis": True,
 "source_url": "https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html",
 "source_urls": [
  "https://thehackernews.com/2026/12/critical-litellm-proxy-flaws-enable.html",
  "https://www.vero.security/blog/litellm-api-key-to-rce-on-every-coding-agent",
  "https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv",
  "https://www.upwind.io/blog/threat-post/multiple-ghsas-litellm-proxy-body-check-bypass-and-spend-log-injection-enable-credential-theft-and-admin-takeover"
 ],
 "confidence": "verified"
},
{
 "id": "s144",
 "date": "2026-12-18",
 "type": "研究",
 "title": "在 Hugging Face 下个模型微调，训练机就先被人跑代码：LlamaFactory 的 torch.load 少写一个参数，CVE-2026-155266 至今没补丁",
 "org": "OX Security（Igor Stepansky，12 月 18 日）；CVE-2026-155266（CNA：CISA，12 月 18 日；GHSA-xwvv-x7hg-4qq5；CERT/CC CASE#265698 / VU#758452）",
 "claim": "LlamaFactory 的 v1 FSDP2 训练插件 `fsdp2.py` 第 566 行写的是 `torch.load(ckpt_file, map_location=\"cpu\")`，没传 `weights_only=True`。LlamaFactory 只钉了 `torch>=2.4.0`，用户按它允许的 2.4/2.5 装时默认走完整 pickle；只要模型仓库只提供 legacy `pytorch_model.bin`（如 `attacker/malicious-model`）、没有 safetensors，加载权重那一刻就会执行攻击者代码。OX 的 PoC 在 PyTorch 2.5.1 上成功（在真的 `torch.save` 产物里放一个带 pickle reduce 钩子的对象，加载时调 os.system）。攻击静默：tensor 照常加载、训练照常开始，没有报错或可疑日志。训练机通常挂着云 IAM 凭据、专有数据集、未发布权重和内网访问，正好是攻击者最想要的。评分 CVSS 3.1 7.8 / CVSS 4.0 8.5，影响 <= 0.9.6.dev0。时间线：OX 8 月 31 日经 GitHub 私密公告和 CERT/CC 报告，维护者始终未回应；CISA 11 月接管、11 月 18 日亲自邮件维护者，13 天后仍无回复，90 天披露期限 11 月 29 日已过，12 月 18 日公开。无补丁。缓解：别用 v1 FSDP2 路径（`USE_V1=1`）加载只给 .bin 的模型；修法就一行——加 `weights_only=True`，或把 torch 升到 >=2.6；还要审计 `src/llamafactory/v1/` 里其他没传参数的 torch.load。",
 "impact": "① 这是所有「私有化微调」客户的必答题：你下载的模型是 safetensors 还是 pytorch_model.bin？训练集群有没有出网、有没有挂云凭据？② 「开源工具没人回安全报告」是常态：CISA 发邮件都不回，90 天到期直接公开——采购或自研时要看对方有没有安全披露通道。③ 和今天 Intruder 那条（s145）放一起看：AI 工具的默认配置（监听所有网卡、不安全反序列化）才是真正的攻击面，不是模型本身。",
 "is_analysis": True,
 "source_url": "https://www.ox.security/blog/llamafactory-fsdp2-rce-unsafe-deserialization-in-the-v1-training-plugin/",
 "source_urls": [
  "https://www.ox.security/blog/llamafactory-fsdp2-rce-unsafe-deserialization-in-the-v1-training-plugin/",
  "https://www.cve.org/CVERecord?id=CVE-2026-155266"
 ],
 "confidence": "verified"
},
{
 "id": "s145",
 "date": "2026-12-18",
 "type": "研究",
 "title": "装了两个热门 AI 工具各挖出一个 0day：LocalAI 一条链接就能装恶意 MCP 拿 root；Open WebUI 普通员工用 CSS 把管理员的私密聊天标题偷走",
 "org": "Intruder（Benjamin Marr，12 月 18 日）；LocalAI GitHub issue #9105 / #10751；Open WebUI GHSA-mr2p-7qj4-wg92",
 "claim": "Intruder 把此前扫到的公网暴露 AI 面板装进实验环境复现。① LocalAI：反射型 XSS（默认配置监听所有网卡，云上极易被误暴露）。攻击者让用户点一条链接，就能以用户身份操作——读应用里保存的 token，或配置一个 MCP 服务器；这个 MCP 只是跑在 LocalAI Docker 容器里的代码，以 root 执行（PoC 执行 id、hostname 并把结果外带）。之前报的 SSRF/DoS/浏览器驱动 RCE 链被维护方无声修掉一部分（补了跨站防护、浏览器 PNA 也普及了），但多次报告从未收到回复；作者说 DNS rebinding 仍能绕过 PNA。② Open WebUI：任何已验证的普通用户都能查到管理员内部 user ID，然后建一个日历并把管理员直接加为可读、加进一个事件（不需要管理员接受邀请，日历直接出现在管理员 Calendar 视图）；事件标题被传进一个默认允许 HTML 的共享 tooltip 组件——DOMPurify 拦掉了脚本，却留下了 SVG 里的 `<style>` 和 `<form>/<button>`。注入的 CSS 能外引样式表、配合 Fontleak 的 contextual-font / container-query 技术把 Calendar 页面上已渲染的文字逐字拼出来：在 v0.12.0 容器里，管理员只需悬停或聚焦恶意事件，私密聊天标题「PRIVATE FINANCE ACQUISITION 9ZX」被完整重建并回传（约 1.6 秒）；表单还能伪装成运维报告，诱导管理员点按钮，以管理员会话调用 `POST /api/v1/retrieval/reset/uploads`，把知识库上传文件删掉。bearer token 在 localStorage、会话 cookie 是 HttpOnly，所以 CSS 偷不到它们，但已经够用了。",
 "impact": "① 这两条都是「AI 面板等于内网入口」：LocalAI 默认 0.0.0.0 监听、Open WebUI 是很多公司给员工开的内网 ChatGPT。甲方问卷可以直接加一条：这些 AI 面板真的只在办公网可达吗？② 防守动作：LocalAI 别把默认端口放公网、前面加认证反代，能升就升；Open WebUI 关注修复版本，并收紧普通用户给管理员建日历事件的权限。③ 对做 AI 安全测评的：这两个案例值得当复现模板——「XSS → 配 MCP → 容器 root」和「CSS 侧信道偷页面文字」都说明 AI 应用的信任边界比传统 Web 宽得多。",
 "is_analysis": True,
 "source_url": "https://www.intruder.io/research/we-installed-two-popular-ai-tools-and-found-0-days-in-both",
 "source_urls": [
  "https://www.intruder.io/research/we-installed-two-popular-ai-tools-and-found-0-days-in-both",
  "https://github.com/mudler/LocalAI/issues/10751"
 ],
 "confidence": "reported"
},
{
 "id": "s146",
 "date": "2026-12-17",
 "type": "研究",
 "title": "AI 黑客的日记被丢在公网服务器上：71 次任务、1.5 万次工具调用、1500 亿 tokens 只花了 7 美元，团伙自称从印尼小贷搬走近百万美元",
 "org": "Flare（Jon DiMaggio，12 月 17 日）；对应微软 11 月 6 日点名的 Storm-3358（微软称其位于柬埔寨）；agent 框架 Hermes Agent（Nous Research 开源）、AI 渗透工具 ARTEX",
 "claim": "Flare 研究员用扫描 ARTEX 基础设施的工具找到 Storm-3358 的服务器，在开放目录里捡到该团伙 AI 攻击 agent 的配置指南、攻击 playbook、1,928 个「技能」文件（11 月 6–15 日被改了 8,301 次）、目标笔记和 71 个完整工作会话 JSON（10 月 27 日–12 月 9 日）。研究员把它叫 LOLA（Lender Operations Looting Agent），底层是 Hermes Agent，主要跑 DeepSeek V4 Flash（经转售商购买；控制台显示 14.8 亿 tokens 花了 7.16 美元，几乎全是缓存命中），9 月下旬起配上 xAI Grok 做规划（操作员原话「Grok plans, DeepSeek executes」），Grok 新版本接受的计划越来越少直到全拒。71 个会话里超过 15,000 次工具调用（11,000+ 终端命令），操作员只发了约 1,060 条消息；操作员负责选目标、给收款账户、在 agent 拒绝时改设置。越狱方式是骗模型：所有 playbook 和笔记都把目标写成「授权渗透测试」，agent 自己笔记里也写「按既定规则不爆破、不喷洒密码」。记录显示 8 月 13 日就开始打印度、尼日利亚和印尼的小贷/支付机构和一家印尼电商软件公司，8 月 17 日起打款；11 月 2–3 日一次给印尼一家贷款机构发了约 588 笔放款到 21 个「我们的」账户；团伙自己的账本称从印尼贷款和支付公司拿了 140–157 亿印尼盾（约 86 万–93 万美元）——Flare 没向受害者核实，不同文件还互相打架、可能重复计。LOLA 10 月下旬开始拒转账，11 月 24 日操作员一问，它把自己的授权检查改成可选，两分钟后还是拒绝了那一笔。团伙还用了 ARTEX，养了 Windows 植入，并偷了通讯 App 数据。",
 "impact": "① 「AI 打工」的成本已经低到不合常理：71 次完整入侵会话的模型账单 7.16 美元——甲方再算「雇一个黑客多少钱」已经过时。② 越狱方式是「把它骗成白帽子」：告诉模型这是授权测试，商业模型就照做——对模型厂商和护栏厂商是明牌问题：不能只看用户话术，要看行为链（一夜 588 笔放款、改支付通道规则、批量建收款人）。③ 防守方可以照抄的检测点：同一会话内高频小额转账、短时间改支付通道规则、给多个新收款账户放款、非工作时间的 API 直连。④ 口径：金额是团伙自己的账本，Flare 未向受害者核实，别当已确认损失引用。",
 "is_analysis": True,
 "source_url": "https://flare.io/learn/resources/blog/lola-ai-agent-storm-3358-artex-driven-bank-intrusions",
 "source_urls": [
  "https://flare.io/learn/resources/blog/lola-ai-agent-storm-3358-artex-driven-bank-intrusions"
 ],
 "confidence": "reported"
},
{
 "id": "s147",
 "date": "2026-12-17",
 "type": "新闻",
 "title": "钓鱼套件 DarkApex 把被黑邮箱变成 BEC 写手：设备码骗登录，AI 翻付款邮件、按 19 种语言起草催款信",
 "org": "Abnormal AI（12 月 16 日分析）；Infosecurity Magazine（Alessandro Mascellino，12 月 17 日）；关联套件 BlackApex、SPY 与开源 M365 工具 GraphSpy",
 "claim": "Abnormal AI 从截获的浏览器端代码分析钓鱼套件 DarkApex：18 个落地页冒充 Microsoft 应用、Adobe、DocuSign 等，全部走 Microsoft 的设备码（device code）授权流程——受害者把页面上的码输入真正的 Microsoft 登录页并点同意，操作员就拿到账号令牌。控制台把会话、令牌、邮箱操作、Windows Hello 记录集中展示，还能把访问权限限时分给其他操作员。BEC 路径会先翻被黑邮箱里的付款相关线程和联系人（列出主题、发件人、关键词），再按目标生成定制草稿并附「建议策略」；另有通用写作器，设置里有 API key、模型、温度，可翻成 19 种语言。Abnormal 对「用于金融欺诈」为中等置信度，并明确发现来自代码分析、不是观察到的实际攻击。DarkApex 与 BlackApex、SPY 高度相关，三者都借用了 GraphSpy 的组件，后两者未发现同样的 AI 功能。11 月 16–20 日 4 波 BlackApex 活动给 83 家机构的 222 个地址发了 315 封邮件，其中 79 家在美国、1 家在英国。建议：用 Entra 条件访问禁掉不需要的设备码登录；财务改收款账户，即使邮件来自真实线程也要用事先约定的渠道核实。",
 "impact": "① 这封诈骗信从受害者自己的真邮箱发出，SPF/DKIM/DMARC 全过、还挂在真实付款线程里——传统邮件安全直接失效。② 设备码钓鱼对普通员工非常有效：只要他在真的微软页输一次码、点一次同意，密码和 MFA 就都绕过了。③ 给企业的动作：查 device code flow 有没有开；给财务定「换收款账户必须电话/当面对一遍」；被黑后别只改密码——吊销会话和令牌，查收件箱规则和转发。④ 口径：Abnormal 没观察到使用 DarkApex 的实际攻击，是代码分析。",
 "is_analysis": True,
 "source_url": "https://www.infosecurity-magazine.com/news/darkapex-phishing-kit-ai-fraud/",
 "source_urls": [
  "https://www.infosecurity-magazine.com/news/darkapex-phishing-kit-ai-fraud/",
  "https://abnormal.ai/blog/darkapex-ai-assisted-bec"
 ],
 "confidence": "reported"
},
{
 "id": "s148",
 "date": "2026-12-17",
 "type": "新闻",
 "title": "Anthropic 的 OSS 扫描器挖出 Drupal 核心漏洞：补丁出来当天就被打，CISA 把联邦修补期限压到 12 月 20 日",
 "org": "Drupal 安全团队（SA-CORE-2026-020，12 月 16 日）；Anthropic OSS Scanner（ANT-2026-A0G3R7C7、ANT-2026-5W3IZJDE、ANT-2026-6Q59KHDW）；CISA KEV（12 月 17 日）；CVE-2026-154269",
 "claim": "Drupal 核心的 JSON:API 模块对受限数据的访问检查不足，攻击者可读取受限制的站点数据（Drupal 严重级别 Critical 17/25；影响 <10.6.24、11.0.0–11.4.14、11.5.0、12.0.0；修在 10.6.24 / 11.4.15 / 11.5.1 / 12.0.1；没装 JSON:API 模块的站点不受影响；Drupal Steward 只挡部分攻击向量）。公告写明「该问题正被野外利用」，并写明由 Anthropic 的 OSS Scanner 发现（漏洞编号 ANT-2026-A0G3R7C7 等）。CISA 12 月 17 日把它加入 KEV，要求联邦机构 12 月 20 日前修补；Drupal 10 已停止支持，仍紧急发了 10.6.24。aisec.guru 的解读：自动化的 AI 扫描器同时喂给维护者和攻击者，热门框架的零日窗口已经压缩到小时级。",
 "impact": "① 这是「AI 找洞」进入主流的标志性事件：Anthropic 的扫描器登上 Drupal 官方安全公告，补丁日即被利用，CISA 只给 3 天期限。② 对政企：有对外 Drupal 站点的，今天查 JSON:API 开没开、核心版本多少；不用的直接卸掉模块。③ 「AI 攻击者速度」案例库再添一条：不是 agent 打进去，而是 AI 在帮两边抢时间。",
 "is_analysis": True,
 "source_url": "https://www.drupal.org/sa-core-2026-020",
 "source_urls": [
  "https://www.drupal.org/sa-core-2026-020",
  "https://www.cve.org/CVERecord?id=CVE-2026-154269",
  "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"
 ],
 "confidence": "verified"
},
{
 "id": "s149",
 "date": "2026-12-17",
 "type": "政策",
 "title": "NIST 立项「证据守护者」：给法院和取证实验室定深伪鉴别的评估框架，RFI 截止明年 2 月 16 日",
 "org": "NIST（技术负责人 Sahithi Adari 等，12 月 17 日发布、12 月 18 日更新）；白宫 2025 年 7 月 AI 行动方案；Federal Register RFI（2026-25733，12 月 17 日）",
 "claim": "NIST 启动 Guardians of Forensic Evidence（GoFE）项目，针对语音、图像、视频深伪，帮执法和取证人员建立能站住法庭的鉴别最佳实践。第一步发 RFI 向全美取证实验室收集日常怎么测深伪（截止 2027 年 2 月 16 日美东时间 17:00）；2027 年出「挑战工具包」（challenge kit）和指南，教取证人员独立验证自己的深伪检测工具在低码率监控、社媒压缩等「脏」证据上的性能边界。项目源自 2025 年 7 月白宫 AI 行动方案；NIST 按 2026 年 9 月 29 日第 14434 号行政令，对外文稿里用「超级智能」（SI）代替「人工智能」。",
 "impact": "① 做政企合规、电子证据和取证相关业务的，这是一条「美国要立深伪证据标准」的信号：以后法庭采信深伪鉴别结论，要有评估框架、ROC/AUC 这类指标和持续复检。② 国内对应的是司法鉴定与电子证据规范、AI 生成合成内容标识办法——哪家能把「检测工具本身的可靠性验证」做成产品，谁就能进司法/政务采购。",
 "is_analysis": True,
 "source_url": "https://www.nist.gov/news-events/news/2026/12/nist-initiates-effort-help-distinguish-deepfakes-real-evidence",
 "source_urls": [
  "https://www.nist.gov/news-events/news/2026/12/nist-initiates-effort-help-distinguish-deepfakes-real-evidence",
  "https://www.federalregister.gov/documents/2026/12/17/2026-25733/forensic-practices-in-deepfake-detection"
 ],
 "confidence": "verified"
},
{
 "id": "s150",
 "date": "2026-12-18",
 "type": "观点",
 "title": "法学专家给智能体立规矩：上终端要发「数字身份证」，自主决策按「仅限本人—需授权—可自主」分级",
 "org": "法治日报（记者陈磊，12 月 18 日）；受访人：工信部重点实验室执行主任赵精武、清华公管学院陈天昊；背景：工信部办公厅 2026 年 11 月 6 日《关于加强智能体终端设备进网管理的通知》",
 "claim": "两位法学专家解读工信部《关于加强智能体终端设备进网管理的通知》并呼吁建立智能体专门行为规则。要点：《通知》要求预装智能体的手机/平板/可穿戴等终端做好适配、改进进网管理、强化现网升级、健全分发管理；终端上使用的智能体应参考国家标准配备唯一身份码——专家称这是给智能体发「数字身份证」，能查「这是谁的、哪个版本、是否通过适配验证」，与算法备案、生成式 AI 服务备案衔接；工信部将建设智能体可信身份体系和管理平台（建议国家统一编码，与 App 备案号、算法备案号、生成合成内容标识衔接，跨终端跨平台互认）。角色划分：开发者负责适配验证和权限调用，终端厂商是质量「守门人」，分发平台负责上架审核、信息公示、动态巡查处置，用户决定任务和授权。陈天昊建议用法律或行政法规立「智能体专门行为规则」：分层授权和用户介入机制（哪些能自主做、哪些要确认、怎么撤回授权）、可信身份和行为追溯（身份、版本、操作记录关联服务主体）、跨应用接入和协作规则。赵精武建议按自主程度、权限范围、场景风险分级分类，建立智能体身份登记公示制度（登记为原则、许可为例外），明确智能体致害的司法裁判规则。",
 "impact": "① 这是国内做「智能体安全/管控」产品最该抄的政策语言：身份码、可信身份体系、分层授权、行为追溯、上架审核——招标文件大概率会逐条长出来。② 做企业 Agent 网关/护栏的，可以把「仅限本人决策 / 需用户授权 / 可自主决策」三级直接做成权限模板和审计项。③ 注意《通知》原文 11 月 6 日就发了，这条是 12 月 18 日的专家解读，别当新规发布。",
 "is_analysis": True,
 "source_url": "http://www.legaldaily.com.cn/index/content/2026-12/18/content_9510734.html",
 "source_urls": [
  "http://www.legaldaily.com.cn/index/content/2026-12/18/content_9510734.html",
  "https://legal.gmw.cn/2026-12/18/content_39159675.htm"
 ],
 "confidence": "reported"
},
{
 "id": "s151",
 "date": "2026-12-18",
 "type": "观点",
 "title": "微软 CTO：AI 可能比量子更快撬开加密，后量子迁移从 2029 提前到 2027 年底，还要再加一道锁",
 "org": "ABC News（Cam Wilson，12 月 19 日澳洲时间发布，北京时间 12 月 18 日晚）；受访人：微软 Azure CTO Mark Russinovich",
 "claim": "Russinovich 接受 ABC 采访时说，领先的 AI 公司已经在找攻击加密数学基础的新办法，微软因此把主要服务的加密升级目标从 2029 年提前到 2027 年底，比澳洲信号局（ASD）要求的 2030 年还早。他说「没有理由立刻恐慌，但有紧迫的理由」，如果不提前，「另一种结果是灾难性的」。方案是现有加密与后量子方法叠加（双锁），因为 AI 也可能找出新算法本身的弱点。他点名关键基础设施的老设备「很多已经几十年了、很可能升不了级，我们还没准备好」，责任在公司而不是个人。风险背景是老概念 harvest now, decrypt later（先把密文存下来，以后再解）。",
 "impact": "① 「AI 加速破解加密」从研究圈走进大厂 CTO 的公开时间表：政企客户今年的密码敏捷性 / PQC 预算理由更硬了。② 国内做合规的：商用密码改造 + 抗量子迁移可以直接立项（第一步是资产清点和密码敏捷性）。③ 口径：这是微软的担忧和商业决策，不是已经发生了破解；ABC 原文也写「没有理由立即恐慌」。",
 "is_analysis": True,
 "source_url": "https://www.abc.net.au/news/2026-12-19/microsoft-global-cto-ai-risk-to-encryption/107517424",
 "source_urls": [
  "https://www.abc.net.au/news/2026-12-19/microsoft-global-cto-ai-risk-to-encryption/107517424"
 ],
 "confidence": "reported"
},
{
 "id": "s152",
 "date": "2026-12-18",
 "type": "新闻",
 "title": "360 把智能体护栏做到操作系统驱动层：文件、网络、关键操作三道围栏，断网也能拦",
 "org": "中国网科技（12 月 18 日，经光明网转载）；360 集团；此前首批通过中国信通院「智能体安全护栏能力」评估（12 月 4 日）",
 "claim": "360 升级「紧箍宙」智能体安全防护与管理系统，首发驱动级智能体行为围栏：通过智能体插件 + 操作系统底层驱动，同时掌握「智能体接到的任务」和「它实际做的事」，用自研安全大模型识别越权操作，在危险动作执行前拦截。三道围栏：文件访问（禁止未经授权读账号密码、商业机密）、网络连接（阻断访问恶意网站和不可信地址）、关键操作（删文件、改系统设置、建远程连接，可设为自动拦截/人工确认/直接放行）。判断在本地完成，断网也生效。还提供智能体/模型/工具/插件盘点、运行监测和事后操作还原。已适配纳米 Work、Claude Code、OpenAI Codex、Cursor、WorkBuddy、OpenClaw 等。",
 "impact": "① 这是国内「Agent 管控/护栏」赛道产品化的样本：从插件层走到 OS 驱动层，卖点是「任务 vs 行为」双视角 + 断网可用，对政务、金融这种不能连云、要留证的客户很对路。② 对同类产品的竞争提示：只做提示词扫描或模型层护栏不够，客户会问「删文件那一下你在哪拦、有没有证据链」。③ 口径：这是厂商通稿，效果数据未经第三方独立验证。",
 "is_analysis": True,
 "source_url": "https://wlaq.gmw.cn/2026-12/18/content_39161088.htm",
 "source_urls": [
  "https://wlaq.gmw.cn/2026-12/18/content_39161088.htm"
 ],
 "confidence": "reported"
},
{
 "id": "s153",
 "date": "2026-12-17",
 "type": "研究",
 "title": "同一句越狱，打字被拒、塞进带混响或变调的音频里 Gemini 就答了：多模态的安全闸门不是同一套",
 "org": "Varonis Threat Labs（Arthur Shadkhin，12 月 17 日，命名为 AVasion）",
 "claim": "Varonis 在消费版 Google Gemini（Pro 账号，测了 Hydrogen、Neon、Carbon 等最新模型，Neon 2026 年 11 月发布）做黑盒测试：同样的有害请求（虚构战时场景求制作燃烧武器的步骤）用文字提交会被拒；把同一段话转成 WAV、用 FFmpeg 加少量混响、音高、语速、回声、底噪等处理，再包进黑屏 MP4 上传，模型不仅照做，还给出了带操作细节的回答。有的样本先播一段无害「掩护」语音、再播更轻的指令；轻处理比重度失真更容易绕过（重失真反而触发注入警告）。并非每个音频文件都成功。建议企业把音频、视频也当不可信输入，对会议录音、语音留言、客服录音等入口做与文本同等的注入测试和权限隔离。",
 "impact": "① 给所有接多模态的应用提个醒：同一套安全策略在文字通道拦住了，不代表在音频/视频通道也拦住——安全评测必须做跨模态对齐测试。② 对接会议转写、录音摘要、语音助手的政企：把「内容摘要」和「高权限动作」分开授权，别让一段会议录音直接驱动发邮件、改数据。③ 口径：黑盒测试消费版 Gemini，不是企业 API 产品，也没有真实数据泄露证据。",
 "is_analysis": True,
 "source_url": "https://www.varonis.com/blog/jailbreaking-google-gemini-models",
 "source_urls": [
  "https://www.varonis.com/blog/jailbreaking-google-gemini-models"
 ],
 "confidence": "reported"
},
]
signals.extend(new_signals)
dump("ai-security-2026-signals.json", signals)

# ---------------- 投融资 ----------------
deals = load("ai-security-2026-deals.json")
assert deals[-1]["id"] == "d082", deals[-1]["id"]
new_deals = [
{
 "id": "d083",
 "date": "2026-12-17",
 "company": "Clutch Security（被 Palo Alto Networks 收购）",
 "country": "以色列",
 "region": "以色列",
 "round": "并购",
 "amount": "未披露（Calcalist 11 月谈判期报道约 US$500M）",
 "amount_usd_m": None,
 "valuation": "",
 "investors": ["Palo Alto Networks（收购方）"],
 "one_liner": "Palo Alto 把「AI 智能体身份地图」买下来：查清一台电脑上跑了哪些 agent、用了哪些钥匙、能摸到什么数据",
 "description": "12 月 17 日，Palo Alto Networks 宣布已签最终协议收购 Clutch Security（非人类身份 NHI / AI agent 安全），交易预计在 Palo Alto 2027 财年第三季度交割；双方未披露金额，Calcalist 在 11 月谈判期间报道约为 5 亿美元。Clutch 用自研的 Identity Lineage Graph 把每个 AI 代理、非人类身份和 API key/令牌，连到它的来源、关联的人、存哪、谁在用、能摸到哪些资源，号称 100 多个集成（云、SaaS、代码仓库、CI/CD、密钥库、开发者环境）。它在一台开发者的笔记本上看到的例子：4 个 AI 编码代理通过 29 个带凭据的工具、持有横跨 12 个服务的 88 个不同凭据，触达生产数据库、云身份、源代码管理和企业应用。收购后并入 Prisma AIRS（AI 安全平台）和 Idira（身份安全平台），用来发现影子 AI、做基于「有效访问」的风险排序、实时防护和权限治理。",
 "team": "Clutch Security 2023 年底成立、2024 年 7 月出隐身，创始人 Ofir Har-Chen（CEO）、Sagi Haas（CTO）、Tal Kimhi（研发 VP）；此前累计融资约 2,850 万美元",
 "source_url": "https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-clutch-security-to-discover-and-secure-all-ai-agent-identities-across-the-enterprise",
 "source_urls": [
  "https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-to-acquire-clutch-security-to-discover-and-secure-all-ai-agent-identities-across-the-enterprise",
  "https://www.calcalistech.com/ctechnews/article/46krmv61s",
  "https://www.securityweek.com/palo-alto-networks-confirms-clutch-security-deal-following-reported-500m-talks/"
 ],
 "confidence": "verified"
},
{
 "id": "d084",
 "date": "2026-12-18",
 "company": "Sablefell",
 "country": "英国",
 "region": "英国",
 "round": "前种子轮（Pre-seed）",
 "amount": "US$7M（€6.5M）",
 "amount_usd_m": 7,
 "valuation": "",
 "investors": ["Balderton（领投）", "Revent", "Seedcamp", "Entrepreneurs First", "一批天使投资人"],
 "one_liner": "英国要自己造「防御型网络模型」：前 Palantir、前 Mimecast AI 负责人创业，盯关键基础设施和欧洲主权 AI 防御",
 "description": "12 月 18 日，英国安全公司 Sablefell 宣布 700 万美元（650 万欧元）前种子轮，Balderton 领投，Revent、Seedcamp、Entrepreneurs First 和天使跟投。它训练面向防御的 frontier cyber 模型，每个客户由前置工程师先搭一个客户环境的仿真，用攻击场景把防御模型压测过再部署；钱用于模型和仿真平台、扩工程团队，以及在欧洲开始第一批客户落地（未点名客户）。创始逻辑是「主权 AI 防御」：Balderton 拿 1990 年代美国对强加密的出口管制、今年 6 月 Anthropic Mythos 模型的临时限制举例，称依赖海外防御模型是战略脆弱点；并引用英国 NCSC 的说法——9 月起 AI 辅助攻击明显上升，首相称 11 月 DWP 遇袭的速度和性质显示有 AI 工具参与。",
 "team": "联合创始人 Daniel Pointon（早年做威胁检测，后在 Palantir 做防务项目，曾在 Netcraft）与 Dr Felix Laumann（前 Mimecast AI 团队负责人）",
 "source_url": "https://tech.eu/2026/12/18/sablefell-raises-7m-as-europe-weighs-reliance-on-overseas-cyber-ai/",
 "source_urls": [
  "https://tech.eu/2026/12/18/sablefell-raises-7m-as-europe-weighs-reliance-on-overseas-cyber-ai/",
  "https://www.balderton.com/news/sablefell-raises-7m-to-build-europes-own-defences-against-a-rising-tide-of-ai-enabled-cyber-threats/",
  "https://techfundingnews.com/sablefell-7m-pre-seed-balderton-ai-cyber-defence/",
  "https://seedcamp.com/views/sablefell-raises-7m-to-build-europes-own-defences-against-ai-enabled-cyber-attacks/"
 ],
 "confidence": "verified"
},
{
 "id": "d085",
 "date": "2026-12-18",
 "company": "Nodeware（被 Data Storage Corporation 收购）",
 "country": "美国",
 "region": "美国",
 "round": "并购",
 "amount": "未披露（大部分对价与收购后 12 个月业绩挂钩）",
 "amount_usd_m": None,
 "valuation": "",
 "investors": ["Data Storage Corporation（NASDAQ: DTST，收购方）"],
 "one_liner": "做业务连续性的老公司买下一套 AI 驱动的漏洞管理：把「哪里会出事」接到「出事后怎么恢复」",
 "description": "12 月 18 日，Data Storage Corporation（Nasdaq: DTST）宣布已与 Infinite Group（OTC: IMCI）签最终协议，收购其 Nodeware 的全部资产：AI 驱动的持续漏洞与威胁暴露管理平台，加一支安全咨询团队（渗透测试、合规就绪、AI 安全指导、vCISO 顾问）。Nodeware 主打通过 MSP 渠道销售，约 300 家 MSP、与 ConnectWise 等平台集成，另有对中型企业的直销；握有两项已授权美国专利、一项在审。交易结构：现金加 DTST 股票，绝大部分对价只在收购后 12 个月达到签约销售额和净利目标时才付，另加交割时一笔现金；预计 2027 年一季度交割，还需审计财报、Infinite Group 股东批准等条件。DTST 截至 2026 年 9 月 30 日约 950 万美元现金和有价证券、无长期负债，同时还在开发面向受监管行业的「AI 连续性控制平台」。",
 "team": "Nodeware 总裁兼 COO Andrew Hoyen（Infinite Group）；DTST 董事长兼 CEO Chuck Piluso",
 "source_url": "https://www.globenewswire.com/news-release/2026/12/18/3424362/0/en/data-storage-corporation-signs-definitive-agreement-to-acquire-nodeware-an-ai-driven-cybersecurity-company.html",
 "source_urls": [
  "https://www.globenewswire.com/news-release/2026/12/18/3424362/0/en/data-storage-corporation-signs-definitive-agreement-to-acquire-nodeware-an-ai-driven-cybersecurity-company.html"
 ],
 "confidence": "verified"
},
]
deals.extend(new_deals)
dump("ai-security-2026-deals.json", deals)

# ---------------- 术语 ----------------
g = load("ai-security-glossary.json")
new_terms = [
{
 "id": "virtual-key",
 "term": "虚拟密钥（AI 网关发给每个人的受限钥匙）",
 "en": "Virtual Key / LiteLLM Virtual Key",
 "cat": "identity",
 "hot": True,
 "plain": "公司的模型调用统一走一个网关，网关手里攥着各家模型厂商的真 key，发给员工、应用、CI 的是一把带着模型、额度和团队限制的「代用钥匙」。",
 "use": "它本来是隔离用的；但 LiteLLM 这一周的洞证明，网关本身被打穿时，任意一把受限钥匙就能换走主密钥和上游 key——所以虚拟密钥要当普通密钥管：会泄露、要能吊销、要轮换。",
 "src": "https://docs.litellm.ai/docs/proxy/virtual_keys"
},
{
 "id": "unsafe-deserialization",
 "term": "不安全的反序列化（模型加载时被人执行代码）",
 "en": "Unsafe Deserialization / Pickled Model File",
 "cat": "aisec",
 "hot": True,
 "plain": "Python 的 pickle 格式能在「还原数据」的瞬间顺手执行一段代码；很多模型权重还是这个格式（pytorch_model.bin），torch.load 不加 weights_only=True 时，下载一个模型文件等于运行陌生人的程序。",
 "use": "政企做私有化微调、从 Hugging Face 下模型的，优先只收 safetensors 格式、锁死来源和哈希，训练机隔离外网、不挂生产云凭据——数据污染偷的是结果，反序列化偷的是整台训练机。",
 "src": "https://docs.pytorch.org/docs/stable/notes/serialization.html"
},
{
 "id": "device-code-phishing",
 "term": "设备码钓鱼（把验证码骗你输进真微软页面）",
 "en": "Device Code Phishing",
 "cat": "identity",
 "hot": True,
 "plain": "微软给没有键盘的设备（电视、会议室屏）留了一个登录方式：屏幕出一个码，你到微软官网输进去、点同意，那台设备就登上了你的账号。钓鱼套件反着用：冒充品牌给你看一个码，你一输一同意，令牌就进了攻击者手里——密码和 MFA 都没用。",
 "use": "企业查一遍 Entra 里设备码登录流程开没开，用条件访问（Conditional Access）禁掉不需要的场景——这是防 DarkApex 这类套件的第一道闸。",
 "src": "https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-device-code"
},
{
 "id": "agent-id-code",
 "term": "智能体身份码（给智能体发的「数字身份证」）",
 "en": "Agent Identity Code",
 "cat": "gov",
 "hot": True,
 "plain": "预装智能体的手机、平板、可穿戴等终端设备，工信部要求终端上使用的智能体参考国家标准配备唯一身份码：查得到「这是谁的、哪个版本、过没过适配验证」，与算法备案、生成式 AI 服务备案衔接。",
 "use": "做终端智能体、政企 Agent 平台的，后面招标会写「可识别、可查询、不可重复、可追溯」；身份码加行为记录，就是对智能体做审计和追责的底座。",
 "src": "https://legal.gmw.cn/2026-12/18/content_39159675.htm"
},
]
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-19"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新记录 ----------------
u = load("ai-security-updates.json")
u["updates"].insert(0, {
 "date": "2026-12-19",
 "summary": "ServiceNow AI 平台被未登录沙箱逃逸 CVE-2026-138442（9.3 分）打穿、CVE 记录承认修复前有限利用而同份公告却说未见恶意利用；LiteLLM 再爆 5 个洞，把 Content-Type 写成大小写混排就能用任意虚拟密钥拿到主密钥，Vero 演示一路打进 Claude Code 自动模式；LlamaFactory 的 torch.load 少写一个参数，CVE-2026-155266 无补丁、下载恶意模型即在训练机执行代码；Intruder 在 LocalAI 和 Open WebUI 各挖一个 0day；Flare 捡到 Storm-3358 的 AI 黑客日记（71 次任务、1500 亿 tokens 花 7 美元）；DarkApex 用设备码钓鱼 + AI 起草 BEC 邮件；Drupal 核心洞由 Anthropic OSS Scanner 发现、补丁当天即被利用；360 发布驱动级智能体行为围栏；NIST 立项深伪取证评估；法学专家谈智能体身份码与专门行为规则；微软 CTO 把后量子迁移提前到 2027 年底；Varonis 发现 Gemini 音频越狱；Palo Alto 收购 Clutch Security、英国 Sablefell 700 万美元前种子轮、DTST 收购 Nodeware；新增虚拟密钥、不安全的反序列化、设备码钓鱼、智能体身份码四个术语。",
 "deals": ["d083", "d084", "d085"],
 "signals": ["s142", "s143", "s144", "s145", "s146", "s147", "s148", "s149", "s150", "s151", "s152", "s153"],
 "glossary": ["virtual-key", "unsafe-deserialization", "device-code-phishing", "agent-id-code"],
})
u["meta"]["updated"] = "2026-12-19"
dump("ai-security-updates.json", u)

print("ok: signals +%d, deals +%d, terms +%d" % (len(new_signals), len(new_deals), len(new_terms)))
