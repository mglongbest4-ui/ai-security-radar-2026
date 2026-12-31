# -*- coding: utf-8 -*-
"""2026-12-30 每日增量：13 条动态（新闻/政策/观点）、3 笔投融资、5 个术语、1 条更新记录。"""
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
assert signals[-1]["id"] == "s317", signals[-1]["id"]
assert deals[-1]["id"] == "d097", deals[-1]["id"]

new_signals = [
{
 "id": "s318",
 "date": "2026-12-29",
 "type": "政策",
 "title": "公安部刑侦局 12 月 29 日发预警：银企直联遭 AI 攻击，请企事业单位立即排查——断网、拔 U 盾、联系银行停用证书并打 110 报警",
 "org": "公安部刑侦局微信公众号（2026-12-29）；央视网（2026-12-29）；澎湃新闻（2026-12-29）；第一财经（2026-12-29）；德国之声中文网（2026-12-29）",
 "claim": "12 月 29 日公安部刑侦局微信公众号发文：近日网络黑客借助 AI 攻击全球金融系统，多家支付机构银企直联业务端口遭入侵，已有企业账户资金被盗。手法是用 AI 工具批量扫描企业 OA、ERP 系统找漏洞拿控制权、伪造付款指令；常在周末、节假日、夜间作案，受害单位报案不及时导致资金拦截追缴难；不管大企业还是小公司，只要用了银企直联自动转账都可能中招。公安部刑侦局要求企事业单位立即排查，一旦发现异常划款或怀疑被入侵：① 立即断开相关网络通道、拔下认证工具（U 盾），阻止新的付款指令继续发送；② 马上联系银行停用相关证书和直联通道、核查在途交易并申请止付；③ 第一时间拨打 110 报警；④ 切勿关机断电、重启重装，保留完整操作日志配合取证。德国之声称声明给出修复在线系统漏洞、设支付限额、转账白名单、管控交易时段、双重验证等 7 项措施；广东、深圳、乌鲁木齐等地公安和深圳市地方金融管理局同日也发了风险提示。",
 "impact": "① 继 12-28 上海警方披露「一家被转走 1800 多万元」之后，公安部层面首次全国性通报和处置指引——银企直联 AI 攻击从媒体爆料变成全国企事业单位必查项。② 对做政企安全的：客户眼下的官方动作很明确——排查 OA/ERP/前置机暴露面、管好 U 盾和证书、在银行端开人工复核/白名单/限额。③ 口径：官方没点名具体支付机构或 ERP 厂商，引用按通告原文。",
 "is_analysis": True,
 "source_url": "https://news.cctv.com/2026/12/29/ARTIw4jp012Z3DdBIIY7lrNg261229.shtml",
 "source_urls": [
  "https://news.cctv.com/2026/12/29/ARTIw4jp012Z3DdBIIY7lrNg261229.shtml",
  "https://www.thepaper.cn/newsDetail_forward_34808992",
  "https://www.yicai.com/news/103511789.html"
 ],
 "confidence": "verified"
},
{
 "id": "s319",
 "date": "2026-12-29",
 "type": "新闻",
 "title": "360 溯源银企直联 AI 攻击：用 AI 蜜罐「仪天阵」锁定攻击者后台平台——内置 22 万余条漏洞记录、近 1.2 万条利用样本，100 多个任务盯 700 多个企业域名，最快约 12 小时从侦察到验证出款通道",
 "org": "新华网（2026-12-29）；360 安全团队；长安街知事/北京日报（2026-12-29）",
 "claim": "新华网 12 月 29 日报道 360 对银企直联 AI 攻击的溯源：360 用「仪天阵」AI 蜜罐模拟真实业务环境捕获攻击活动，锁定攻击者用的 AI 自动化渗透平台——平台登录页自我定位为「LLM 驱动的自主渗透测试平台」，支持内网横向与 C2 后台；内置 22 万余条漏洞记录和近 1.2 万条漏洞利用样本，输入目标即可自动扫描、尝试漏洞、验证权限、生成报告；任务列表显示 100 多个攻击任务、目标涉及 700 多个企业域名，多起任务从开始侦察到完成出款通道验证只用了约 12 小时。360 发现该平台读取网页内容时存在可利用漏洞，设特定内容诱导对方暴露真实网络地址，随后用「破阵子」红队智能体检查服务器确认是攻击者后台并留存程序、配置和任务记录。360 称这类「打金」攻击是入侵 ERP、OA 或银企直联等企业侧系统，篡改付款指令，借企业已有数字证书向银行发起交易；同日发布面向金融机构的专项 AI 安全方案（图龙锋检测、仪天阵诱捕、破阵子溯源）。周鸿祎受访称攻击智能体相当于「蒸馏」了高水平黑客的经验，攻击一个单位可能只要几百到几千元，从攻破到资金转移已按小时甚至分钟算；还提醒警惕员工私自接外部大模型/中转站的「影子 AI」。",
 "impact": "① 攻击侧工业化程度有了国内一手数字：22 万条漏洞库 + 700 多个目标域名 + 12 小时完成出款验证——给政企做风险汇报比转述财新更有冲击力。② 「用 AI 蜜罐反制、用平台自身漏洞反追踪 C2」是 AI 对抗 AI 的可复制战术，做蜜罐和威胁狩猎的可以对照。③ 口径：100 多个任务、700 多个域名均为 360 单方披露。",
 "is_analysis": True,
 "source_url": "https://www.news.cn/tech/20261229/a4777b2350094132a22c453f7d0e0217/c.html",
 "source_urls": [
  "https://www.news.cn/tech/20261229/a4777b2350094132a22c453f7d0e0217/c.html",
  "https://pc.bjd.com.cn/detail?id=s6b33ea08e4b039a8e2f56931"
 ],
 "confidence": "verified"
},
{
 "id": "s320",
 "date": "2026-12-29",
 "type": "新闻",
 "title": "Google 12 月 29 日披露：Gemini 4 Hydrogen 和 Carbon 的代码在圣诞期间被窃——攻击者利用「涉及员工凭证的漏洞」进入独立云测试环境，Alphabet 向 SEC 提交重大网络安全事件 8-K，未说明是否含模型权重",
 "org": "Google 官方博客（2026-12-29）；Alphabet 向 SEC 提交的 8-K（2026-12-29，Item 1.05）；The Hacker News（2026-12-29）；CyberScoop（2026-12-29）；BleepingComputer（2026-12-29）；SecurityWeek（2026-12-29）",
 "claim": "Google 安全工程 VP Heather Adkins 与 Google Cloud CISO Chris Betz 12 月 29 日发博客：12 月 24 日和 25 日，公司一个托管 Gemini 模型的独立云测试环境遭网络入侵；攻击者利用「涉及员工凭证的漏洞」拿到两款已广泛发布模型 Gemini 4 Hydrogen 和 Gemini 4 Carbon 部分版本的代码副本。安全团队已阻断攻击者对测试环境的访问；没有迹象显示模型被篡改、有内部人员参与，或客户、用户、训练数据被未授权访问；也没迹象表明攻击者碰到其他模型（包括未发布的下一代）。产品运营正常，正配合执法部门追查。Google 称持续看到针对 Google 和其他 AI 公司模型代码的访问、蒸馏、外泄尝试，用自动检测、反蒸馏采样、快速封号和 SAIF 分层控制应对。同日 Alphabet 向 SEC 提交 8-K（Item 1.05 重大网络安全事件），内容与博客几乎一致，未给财务影响和被窃数量，也没说是否包含模型权重；媒体称联邦调查局已介入，Alphabet 股价一度跌近 2%。这是继 12 月 24 日 Mistral 披露 Vibe 沙箱被访问后，一周内第二家头部 AI 公司承认测试环境被侵入。",
 "impact": "① AI 模型代码/权重成了国家级和黑产共同目标：Google 用 SEC 重大事件申报，等于把「AI 公司被偷模型资产」按上市公司重大安全事件对待。② 给政企客户做 AI 资产保护的提醒：测试环境、员工凭证、模型仓库要和生产同级隔离；「有没有反蒸馏/出网监控」可以写进采购清单。③ 口径：Google 只说 code、没说权重——别替它下结论。",
 "is_analysis": True,
 "source_url": "https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/",
 "source_urls": [
  "https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/",
  "https://cyberscoop.com/google-sec-disclosure-gemini-4-carbon-hydrogen-code-theft-breach/",
  "https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html",
  "https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/"
 ],
 "confidence": "verified"
},
{
 "id": "s321",
 "date": "2026-12-28",
 "type": "新闻",
 "title": "路透独家：工行、农行、建行计划 2027 年网络安全预算增加约 10%–15%，部分从云安全转向保护与外部软件的连接、扩大后量子密码试验；某股份行 AI 安全预算拟增超 50%",
 "org": "路透社（2026-12-28，独家）；Indian Express（2026-12-29 转载）；联合早报（2026-12-29）",
 "claim": "路透 12 月 28 日援引三名知情人士：工行、农行、建行计划将 2027 年网络安全支出提高约 10%–15%，用于升级计算机系统、加强安全管控、扩大抗量子加密（PQC）试验；三家之一今年网安预算增幅不到 5%、明年约 15%。另一家未具名大型股份行计划在低基数上把 AI 相关安全预算提高 50% 以上，升级密码系统并加强自家 AI 模型防护。大部分新增预算用于防外部入侵，包括更严格身份验证；部分支出从云安全转向保护银行系统与外部供应商商业软件之间的连接（此前关注较少的领域）；一家大型国有银行因本月涉及第三方软件的攻击，很可能至少花 1000 万元人民币（约 150 万美元）做补救。两名消息人士称大行员工被要求不使用 OpenAI、Anthropic 等外国模型，改用月之暗面、智谱、DeepSeek 等国产模型并部署在自有服务器。PQC 方面：一家大行每年迁移成本可能超 5000 万元人民币；至少四家银行（民生、苏州、昆山农商、四川天府银行）10 月以来发过 PQC 采购公告；中国银联上周邀供应商开发支持抗量子加密的支付终端原型；12 月 17 日宇信科技称一家国有大行已做 PQC 初步试点；中国自己的 PQC 算法标准尚未定稿，行业预计 2027 年头部几家先行、2028 年其余跟进。工行、农行、建行、央行、金融监管总局未置评。",
 "impact": "① 国内大行真金白银的预算方向和数字：网安 +10%–15%、AI 安全 +50%、单个整改 1000 万元、PQC 年成本 5000 万元——切 B 端客户最直接的抓手。② 三个可卖的切口：外部供应商/商业软件连接防护（银企直联的教训）、国产模型私有化、PQC 迁移和密码敏捷。③ 口径：预算数字来自匿名消息人士，不是银行公告。",
 "is_analysis": True,
 "source_url": "https://indianexpress.com/article/technology/tech-news-technology/chinese-banks-to-raise-cybersecurity-spending-in-2027-as-ai-hacking-fears-mount-11025022/",
 "source_urls": [
  "https://indianexpress.com/article/technology/tech-news-technology/chinese-banks-to-raise-cybersecurity-spending-in-2027-as-ai-hacking-fears-mount-11025022/",
  "https://www.investing.com/news/stock-market-news/exclusivechinese-banks-to-raise-cybersecurity-spending-in-2027-as-ai-hacking-fears-mount-sources-say-5104289",
  "https://www.zaobao.com.sg/en/news/china/three-major-chinese-state-owned-banks-reportedly-plan-raise-cybersecurity-spending-counter-ai"
 ],
 "confidence": "verified"
},
{
 "id": "s322",
 "date": "2026-12-29",
 "type": "政策",
 "title": "上海《模塑申城 2.0》方案 12 月 29 日公布：探索智能体分级治理、建智能体能力评测体系和实景测试环境、支持智能体测训一体攻防演练场，加强「开发—部署—应用」全链路防护",
 "org": "上海市人民政府办公厅（沪府办发〔2026〕31 号，12-08 印发、12-29 发布）；上海市政府《方案》解读（2026-12-29）；新浪财经（2026-12-29）",
 "claim": "上海市人民政府办公厅 12 月 29 日公布《上海市关于深入推进「模塑申城」加快智能经济发展的实施方案》（沪府办发〔2026〕31 号，12 月 8 日印发）：到 2028 年重点领域智能体应用普及率达 85%、培育 100 个以上标志性智能原生产品和服务、孵化 AI 创新企业 3000 家以上、带动 AI 产业规模超 8500 亿元。第（十五）条「完善安全治理保障体系」：加快 AI 新兴业态、重点行业应用的安全治理研究，坚持包容审慎监管；建设智能体能力评测体系，构建实景测试验证环境；支持建设智能化测训一体攻防演练场，打造对抗样本检测、行为异常检测等安全评测工具，加强智能体「开发—部署—应用」全链路防护；探索开展智能体分级治理，持续完善智能体安全监管与合规服务体系；支持开展 AI 科技伦理审查与服务。第（十）条还提出推动 AI 与网络安全产业深度融合，构建人工智能驱动的网络安全攻防能力。",
 "impact": "① 继国家《人工智能法（草案）》提出分级分类后，上海把「智能体分级治理」写进地方产业方案——做智能体安全评测、红队演练场、对抗样本/行为异常检测的厂商有了明确场景和买单方（评测体系、实景验证环境、攻防演练场）。② 「测训一体攻防演练场」和「全链路防护」是投标文件可直接引用的原话。③ 口径：仍是探索性表述（「探索开展」），具体分级标准未出。",
 "is_analysis": True,
 "source_url": "https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html",
 "source_urls": [
  "https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html",
  "https://www.shanghai.gov.cn/wzjd/20261229/64ffb7e418e64ab888e4de1234fb1db2.html",
  "https://finance.sina.com.cn/7x24/2026-12-29/doc-inkfuexq5734353.shtml"
 ],
 "confidence": "verified"
},
{
 "id": "s323",
 "date": "2026-12-29",
 "type": "政策",
 "title": "韩国总统府 12 月 29 日宣布年底特别网安应对：自主开发的「安全专用 AI 模型」提前到 1 月投用，已检查金融/通信/公共部门约 3,000 个核心系统，PQC 迁移时间从 2035 提前到 2031",
 "org": "韩国总统府国家安保室简报（2026-12-29，第 3 次长宋基浩）；首尔经济日报英文版（2026-12-29）；韩联社（2026-12-29）",
 "claim": "韩国国家安保室第 3 次长宋基浩 12 月 29 日在青瓦台简报：近期利用 AI 的网络攻击剧增、产业和金融领域黑客事件接连发生，政府启动岁末年初特别网安应对——已检查金融、通信、公共部门约 3,000 个核心系统的网络安全体系并提前修补漏洞；用 AI 预检电力、自来水、交通等主要设施和国家战略技术相关设施的防御网；自主开发的「安全专用 AI 模型」提前到 2027 年 1 月投入，建立实时响应攻击模式的 AI 网安体系；主要信息通信基础设施系统转向抗量子密码（PQC）的时间表从 2035 年提前到 2031 年并研究进一步提前。12 月 21 日成立以国家安保室为中心、侦查/调查/国际合作机构参与的「黑客瓦解协议体」；12 月 25 日从格鲁吉亚抓获并遣返一名对韩国大学和企业系统传播勒索软件、勒索虚拟资产的外国嫌疑人。另启动个人信息泄露二次损害防护：用 AI 检测恶意 App 安装和钓鱼诱导，金融业 11 月起试点 AI 分析交易涉电诈概率的「钓鱼指数」。总统府官员称还在内部和跨部门讨论设「网络安全沙皇」统筹，将另行公布。",
 "impact": "① 继日本之后，韩国把「国产安全专用 AI + PQC 提前」升格到总统府级别的年底行动——AI 安全从企业采购变成国家级基建，安全大模型和 PQC 迁移服务在韩国有市场。② 对做政企网的：韩国 3,000 个核心系统同一天体检的节奏，就是国内客户明年要抄的作业。③ 口径：模型名称、承建方未公开，只说 1 月投入。",
 "is_analysis": True,
 "source_url": "https://en.sedaily.com/politics/2026/12/29/presidential-office-launches-special-cyber-response-for",
 "source_urls": [
  "https://en.sedaily.com/politics/2026/12/29/presidential-office-launches-special-cyber-response-for",
  "https://www.yna.co.kr/view/AKR20261229140000001"
 ],
 "confidence": "verified"
},
{
 "id": "s324",
 "date": "2026-12-29",
 "type": "新闻",
 "title": "12 月 29 日 VulnCheck 一天报 6 个 AI 智能体/MCP 漏洞：Multica Desktop 工作区访客一条评论就能偷访问令牌（9.4 分）、OpenClaw 沙箱绕过可改宿主 .git；另有 Pulumi MCP 服务器未授权远程代码执行（9.3 分）",
 "org": "VulnCheck（2026-12-29）；HOL 安全博客（2026-12-29）；CVE.org（2026-12-29）",
 "claim": "12 月 29 日 VulnCheck 报告 6 个 AI 智能体与 MCP 服务器 CVE，均未发现已利用、未进 CISA KEV，只有 Langroid 在包仓库有修复版：① CVE-2026-161556 Multica Desktop ≤0.19.0（CVSS 4.0 9.4）：file:// 窗口 webSecurity 为 false，工作区访客发一条带 HTML 代码块的评论，受害者预览即读本地 config.json 明文拿走个人访问令牌；② CVE-2026-161557 Multica（8.7）：成员可把他人 issue 指派给自己智能体重跑，拿 run token 调对方私有智能体；③ CVE-2026-161555 OpenClaw ≤2026.12.23（8.6）：OpenShell 沙箱文件桥可绕过镜像排除，读写宿主 .git 和 hooks（可加 hook 在用户下次 git 时执行），修复已合并但 npm 最新版仍中招；④ CVE-2026-161558 Gmail-MCP-Server 1.1.10/1.1.11（8.7）：附件文件名 path traversal，知道受害者邮箱即可触发，下载附件可覆盖 shell 启动脚本；⑤ CVE-2026-161559 godot-mcp ≤0.1.1（7.3）：nodeType/rootNodeType 传给 instantiate_class 加载 GDScript，可配提示注入执行；⑥ CVE-2026-161362 Langroid 0.65.7–0.70.6 之前（8.6）：TaskTool 会在子智能体启用父级设 use=False/handle=False 的工具，0.70.6 已修。同日另报 Pulumi MCP Server（@pulumi/mcp-server 0.1.6–0.3.0 之前）：HTTP 传输默认监听所有网卡且建会话不需认证，registry 工具把调用方给的 provider 名传给 pulumi package get-schema 会下载并运行该 provider——任何人可无密码让服务器运行代码（CVE-2026-82515，CVSS 4.0 9.3 / 3.1 9.8），另 CVE-2026-82516（6.9）参数注入；两者已在 0.3.0 修复。",
 "impact": "① 和昨天字节 UI-TARS、12-28 一批 MCP 漏洞连着来：MCP/智能体工具的「默认监听所有网卡 + 不要认证 + 把外部输入当代码」仍是重灾区，政企做 MCP 上架前审查有现成清单了。② 这条里最该讲的是 OpenClaw 沙箱逃逸（写 Git hook 持久化）和 Gmail MCP 附件路径穿越——个人开发者装了就中，企业资产清单里多半没有。③ 口径：均未发现在野利用，别当已爆发事件说。",
 "is_analysis": True,
 "source_url": "https://hol.org/blog/multica-openclaw-agent-mcp-cves",
 "source_urls": [
  "https://hol.org/blog/multica-openclaw-agent-mcp-cves",
  "https://hol.org/blog/pulumi-mcp-server-unauthenticated-rce"
 ],
 "confidence": "verified"
},
{
 "id": "s325",
 "date": "2026-12-29",
 "type": "新闻",
 "title": "Anthropic 12 月 29 日正式回应 Umber Finch：测试 12 月 15—27 日覆盖不到 10% 的个人付费账号、不读聊天和文档，已停止并删除数据，iOS/Android 同类代码也已关闭、下次更新移除；工程师公开道歉",
 "org": "Anthropic 帮助中心（2026-12-29 更新）；BleepingComputer（2026-12-29）；The Hacker News（2026-12-29）；The Guardian（2026-12-29）；CNBC（2026-12-29）",
 "claim": "Anthropic 12 月 29 日在帮助中心发文《Removing a fraud prevention test from Claude》：该测试是 12 月 15 日至 27 日在 Claude Desktop 上跑的反欺诈实验，覆盖 Free、Pro、Max、Ultra 账号中不到 10% 的用户，未在 Team、Enterprise、API、Claude for Government、第三方安装和终端版 Claude Code 上运行；测试已对所有用户关闭，正在删除收集的数据（依法需保留的除外），升级到 20.3155.2（stable）/ 20.9373.0+（latest）/ 19.39161.8+（staggered）可移除残留代码。官方承认代码「比测试所需更宽」、可能访问到未实际收集的数据，称没有读取聊天、文档或用户输入，也不能控制设备；iOS 和 Android 应用里也有类似测试代码，已关闭并停收数据、将随更新移除。收集项包括设备标识（机器 ID、硬件序列号、TPM 公钥，本地哈希后上报）、CPU/内存/GPU/硬盘型号、系统版本/磁盘加密/杀毒状态、网络类型及是否用 VPN/代理、时区语言国家、是否远程访问或被雇主/学校管理、是否存在伪装设备的工具。Anthropic 工程师 Addy Osmani 为透明度不足公开道歉。此前 12 月 27 日中国开发者 WildVariable01 曝光加密文件 umber-finch.bin，安全研究员 Patrick Wardle 确认 macOS 版也在采集 37 项数据。",
 "impact": "① 昨天 s305 是「被曝光后移除」，今天这条是公司正式说明与补救：影响面（<10%、仅个人套餐）、数据删除、移动端同类代码——用 Claude 的企业要确认员工用个人账号登公司设备的情况，Team/Enterprise 用户不受影响。② 给做 AI 安全和合规的：客户端「反滥用遥测」的告知、选择权、最小化是红线，欧盟 GDPR 的问号还在。③ 口径：官方只承认「代码比需要的宽」，没说是否提前告知用户或做过隐私影响评估。",
 "is_analysis": True,
 "source_url": "https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude",
 "source_urls": [
  "https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude",
  "https://www.bleepingcomputer.com/news/security/anthropic-says-hidden-claude-code-data-collector-impacts-10-percent-of-users/",
  "https://thehackernews.com/2026/12/anthropic-removes-hidden-claude-desktop.html"
 ],
 "confidence": "verified"
},
{
 "id": "s326",
 "date": "2026-12-29",
 "type": "政策",
 "title": "市场监管总局 12 月 29 日就《人工智能眼镜音视频数据收集要求》等 16 项拟立项强制性国家标准公开征求意见，截止 2027 年 1 月 28 日",
 "org": "国家市场监督管理总局标准技术司（2026-12-29）；工信部强制性国家标准制修订计划（征求意见稿）",
 "claim": "12 月 29 日，市场监管总局标准技术司发通知：经研究，对《人工智能眼镜音视频数据收集要求》等 16 项拟立项强制性国家标准项目公开征求意见，截止 2027 年 1 月 28 日，可在市场监管总局标准技术司网站征求意见公示页（std.samr.gov.cn，bId=10003819）查项目信息和反馈意见。此次以该 AI 眼镜标准领衔；工信部 2026 年强制性国家标准制修订计划（征求意见稿）显示，该项由全国音频、视频及多媒体系统与设备标准化技术委员会归口，主要起草单位包括中国信通院、中国电子技术标准化研究院、上海千问智联、小度、小米、灵伴科技（Rokid）、亮亮视野、雷鸟创新、华为终端等，周期 18 个月。通知本身未附标准具体条文。",
 "impact": "① AI 眼镜/带摄像头可穿戴开始走向强制性国标，管的是「音视频数据收集」——做智能眼镜、AI 硬件和端侧数据合规的厂商要提前想：什么时候开录、提示标识、数据本地处理/不出域、保存与传输。② 对做 AI 隐私合规服务的：可围绕「AI 眼镜音视频采集」做合规咨询和检测。③ 口径：只是拟立项征求意见，条文尚未公开，别报成「新国标已经发布」。",
 "is_analysis": True,
 "source_url": "https://www.samr.gov.cn/bzjss/zqyj/art/2026/art_8bbdcbe955ef4d6d827cf7967eb8ff45.html",
 "source_urls": [
  "https://www.samr.gov.cn/bzjss/zqyj/art/2026/art_8bbdcbe955ef4d6d827cf7967eb8ff45.html"
 ],
 "confidence": "verified"
},
{
 "id": "s327",
 "date": "2026-12-29",
 "type": "政策",
 "title": "印度储备银行（RBI）12 月 29 日年度报告点名智能体 AI：出错时责任归谁、怎么防智能体被操纵、怎么以机器速度监管、客户要分得清人还是机器；RAAI 指引要求划定自治边界、动作可重构、可独立叫停",
 "org": "印度储备银行《Report on Trend and Progress of Banking in India 2025-26》（2026-12-29 报道）；Mint/ANI（2026-12-29）；RBI《负责任采用 AI 指引》（RAAI Guidance，2026-12-10）",
 "claim": "印度储备银行（RBI）在《2025-26 银行业趋势与进展报告》（12 月 29 日 Mint/ANI 报道）里说：AI 使用正走向更高自治，智能体能跨系统交互、权衡方案、在有限人工参与下行动；报告提出四个问题——智能体出错时责任怎么定、如何防止智能体被操纵、如何监督以机器速度运行的系统、如何确保客户知道对面是人还是机器。RBI 说「技术正从银行业的赋能者变成塑造其架构的力量」，认为应把 AI 视作要负责任地善用的能力而非单纯风险，但速度、依赖集中、缺乏透明度会放大风险。其 12 月 10 日《负责任采用 AI 指引》要求银行评估任务是否适合自主运行、明确划清智能体的自治边界（可访问的动作、系统、数据和工具，权限限于必要并定期复核）、界定哪些动作必须人工批准、对高后果动作加强人工控制、让重要动作可被识别和重构，并有独立于智能体的干预/覆盖/暂停/终止手段；智能体与其他 AI/数据库/API/外部工具交互要考虑复合错误和偏离预期。RBI 自己在监管中也用机器学习查 KYC、治理和社媒，用 AI 找监管数据的漏报和错分类。",
 "impact": "① 继韩国个保委智能体指南（12-28）后，又一个亚洲央行把「智能体问责」写进年度报告——银行采购智能体时给了现成的验收问题：自治边界、人工介入点、动作可重构、独立叫停。② 对做金融 AI 安全/合规的：「以机器速度监督」「客户可辨识人机」是两条新卖点的官方引用。③ 口径：指引是自愿、原则性的；这里是年度报告转述，没有具体罚则。",
 "is_analysis": True,
 "source_url": "https://www.livemint.com/technology/rbi-flags-accountability-risks-as-autonomous-ai-agents-gain-ground-in-banking-11798530098304.html",
 "source_urls": [
  "https://www.livemint.com/technology/rbi-flags-accountability-risks-as-autonomous-ai-agents-gain-ground-in-banking-11798530098304.html",
  "https://www.rbi.org.in/SCRIPTs/BS_PressReleaseDisplay.aspx?prid=64170"
 ],
 "confidence": "verified"
},
{
 "id": "s328",
 "date": "2026-12-29",
 "type": "政策",
 "title": "自治区网信办 12 月 29 日通报 2 起擅自提供生成式 AI 服务案：未做安全评估、未履行算法备案、未落实实名制，均被责令改正并警告、通报批评",
 "org": "自治区互联网信息办公室（2026-12-29 通报）；新浪财经/港口区资讯（2026-12-29）",
 "claim": "自治区互联网信息办公室 12 月 29 日通报 2 起生成式 AI 服务违法违规案件：① 某文化传媒公司运营的网站在未按规定开展安全评估、未履行算法备案及变更/注销备案手续的情况下，擅自上线向用户提供具有舆论属性或社会动员能力的生成式 AI 服务，违反《互联网信息服务算法推荐管理规定》《生成式人工智能服务管理暂行办法》《具有舆论属性或社会动员能力的互联网信息服务安全评估规定》，被责令限期改正、给予警告和通报批评，已自行关停网站整改并启动算法备案；② 某科技公司主办网站未落实实名制要求、未按规定开展安全评估，擅自上线提供具有舆论属性或社会动员能力的生成式 AI 服务，存在内容安全和网络安全风险，被责令立即改正、警告、通报批评并依法完成备案和安全评估，已关停涉事网站全面整改。网信办称将持续加大网络执法力度、常态化开展专项检查。",
 "impact": "① 12 月 26 日江苏（s263）之后又一次地方网信办拿「上线生成式 AI 不备案、不做安全评估」开刀——中小网站自查三件套：算法备案、安全评估、实名制。② 对做 AI 合规服务的：省市级「代办备案 + 安全评估」是刚需。③ 口径：通报未点名公司名和网站，也没说具体是自研模型还是接第三方 API。",
 "is_analysis": True,
 "source_url": "https://finance.sina.com.cn/wm/2026-12-29/doc-inkfvhme1234206.shtml",
 "source_urls": [
  "https://finance.sina.com.cn/wm/2026-12-29/doc-inkfvhme1234206.shtml"
 ],
 "confidence": "verified"
},
{
 "id": "s329",
 "date": "2026-12-29",
 "type": "新闻",
 "title": "澎湃 12 月 29 日：多家银行强化银企直联防線——有上市银行拟在科技部下新设二级部门研究 AI 形势下网络安全，多家客户被要求逐笔拔插 U 盾/人工复核、上可信收款人白名单",
 "org": "澎湃新闻·金改实验室（2026-12-29）；21 世纪经济报道（2026-12-29）",
 "claim": "澎湃新闻 12 月 29 日采访多家银行：某华东城商行已开展排查，组织交易银行部、信息科技部等开会把 AI 攻击列为单独议题，预计明年网安投入增加；某上市银行表示尚未讨论增加明年网安预算，但已确定在科技部下新设二级部门研究 AI 形势下的网络安全问题；某股份行东南沿海分行在打印机输出上默认加水印；另一家银行第一时间升级系统、组建专班，从可信名单管控、支付白名单、直联通道开关、资金变动通知、支付金额及笔数限制五方面加固——企业开通可信名单后向陌生收款人首笔转账自动拦截、人工二次复核才能转出，12 月 30 日起可直接在网银复核；兴业银行客服称可在企业网银设可信收款人和交易时间限制，不用银企直联的客户可关闭转账接口。某银行科技人士称 AI 让黑灰产话术、仿冒音视频、伪造证件绕过活体核验大增，传统静态规则和阈值拦截效果打折；银行正转向关注访问行为和流量异常、收窄互联网暴露面、核心系统间网络隔离，并用 AI 做交易反欺诈（比对转账习惯、操作停顿节奏、收款账户关联资金流）。另有银行要求企业每笔业务重新拔插 U 盾生成新验证码；收款账户白名单因需到网点核验遭企业客户抵触。",
 "impact": "① 银行侧真在落地：新设 AI 安全部门、把自动放行改回人工复核、可信名单/限额/时段管控——做金融 AI 安全的可以按这四件事对接。② 对政企客户财务部：年底前必查 U 盾是否常插、银企直联是否关、银行端二次复核是否开。③ 口径：多为匿名银行人士，预算幅度转引路透。",
 "is_analysis": True,
 "source_url": "https://www.thepaper.cn/newsDetail_forward_34810879",
 "source_urls": [
  "https://www.thepaper.cn/newsDetail_forward_34810879"
 ],
 "confidence": "verified"
},
{
 "id": "s330",
 "date": "2026-12-29",
 "type": "观点",
 "title": "36氪/全天候科技深度：AI 正在引爆网络安全需求——Group-IB 统计遭 AI 驱动入侵的金融机构从上半年 1 家增至 8 月—12 月初 54 家，腾讯云推 AI 自主渗透测试「无境」并限时免费体检，国内企业云上安全投入不足 3%（海外约 8%）",
 "org": "全天候科技（微信公众号，2026-12-29）；36氪（2026-12-29 授权转载）；腾讯云、360、阿里云、Group-IB 引述",
 "claim": "全天候科技 12 月 29 日长文《AI 正在引爆网络安全需求》要点：① Group-IB 12 月数据——今年上半年只发现 1 家金融机构遭 AI 驱动入侵，8 月至 12 月初增至 54 家；② 9 月底以来韩国至少 9 家银行被黑；12 月香港多家券商客户账户出现未经授权证券交易；12 月 27 日马来亚银行新加坡确认 138 名客户被未授权资金转账 22.7 万新元（12 月 24 日发现，次日起限制网银、下调转账限额）；③ 腾讯云 AI 渗透测试产品负责人梁国锋 12 月 28 日对媒体称近几个月腾讯接到的网安应急需求达此前数十倍；腾讯云 12 月 28 日推企业网络安全免费体检计划、限时向内地企业开放「无境」（9 月推出的 AI 自主渗透测试产品），预计元旦后在中国香港上线；360 12 月 28 日推面向金融机构专项 AI 安全方案；④ 腾讯安全专家董文辉称国内企业安全支出占云上投入不足 3%、海外约 8%；腾讯金融云首席安全专家胡宏伟称其接触的金融机构安全预算已占 IT 总预算 10%–15%；⑤ 银企直联成焦点：一些大行要求客户每笔业务重新拔插 U 盾生成验证码；银行推收款账户白名单但因需线下核验遭企业抵触；⑥ 量子威胁：香港金管局 12 月 21 日成立量子金融专家小组推动后量子密码过渡；国内 4 月发布金融业首个团标《银行业抗量子计算密码迁移管理指南》；金融机构亟需「密码敏捷性」。",
 "impact": "① 国内安全市场的一手温度计：应急需求「数十倍」、云上安全占比不到 3% 对海外 8%、安全预算占 IT 10%–15%——做预算讨论和客户拜访可引用。② 「AI 自主渗透测试」成了大厂（腾讯云无境、360、阿里云体检）的公开产品线，在售产品要想清楚差异。③ 口径：厂商受访口径为主，Group-IB 54 家是「AI 驱动入侵」统计，不是全部事件。",
 "is_analysis": True,
 "source_url": "https://eu.36kr.com/zh/p/4132600211744257",
 "source_urls": [
  "https://eu.36kr.com/zh/p/4132600211744257"
 ],
 "confidence": "verified"
},
]
sids = {s["id"] for s in signals}
for s in new_signals:
    assert s["id"] not in sids, s["id"]
signals.extend(new_signals)
dump("ai-security-2026-signals.json", signals)

# ---------------- 投融资 ----------------
new_deals = [
{
 "id": "d098",
 "date": "2026-12-29",
 "company": "PlainID（被 Entrust 收购）",
 "country": "以色列",
 "region": "以色列（2014 年成立；团队在以、美、英）",
 "round": "并购（金额未披露，Calcalist 估算约 US$250M）",
 "amount": "约 US$250M（Calcalist 估算，双方未披露）",
 "amount_usd_m": 250,
 "valuation": "",
 "investors": ["Entrust（收购方）", "Viola Ventures、Insight Partners、Capri Ventures、iAngels、INCapital、SAP（PlainID 原投资方）"],
 "one_liner": "身份安全公司 Entrust 收购以色列授权管理公司 PlainID（Calcalist 估算约 2.5 亿美元）：约 100 人并入并牵头新业务部门，专做自主 AI 智能体的安全基础设施",
 "description": "12 月 29 日 Calcalist 独家：身份安全公司 Entrust 收购以色列企业授权管理公司 PlainID，交易金额未披露，Calcalist 估算约 2.5 亿美元。PlainID 2014 年由 Oren Ohayon Harel 和 Gal Helemski 创立，累计融资约 1 亿美元（最近一轮是 2021 年 12 月 Insight Partners 领投的 7500 万美元），投资方包括 Viola Ventures、Insight Partners、Capri Ventures、iAngels、INCapital 和 SAP。约 100 名员工（以色列、美国、英国）加入 Entrust，并牵头新业务部门专门提供自主 AI 智能体安全基础设施；Entrust 将追加投资扩大 PlainID 在以色列的研发和全球开发、产品、销售团队。PlainID 的平台是基于 PBAC 的实时授权引擎，在动作执行当下按具体上下文和意图决定员工、客户和 AI 智能体能访问什么、能执行什么动作、能暴露什么数据，按「零常驻权限」原则执行，可叠加在现有技术上。Entrust CEO Tony Ball 称身份验证只解决「智能体是谁」，授权才决定它此刻能做什么；PlainID CEO 称有行动能力的智能体也可能越权。",
 "team": "PlainID 联合创始人、CEO Oren Ohayon Harel；联合创始人 Gal Helemski；Entrust CEO Tony Ball",
 "source_url": "https://www.calcalistech.com/ctechnews/article/rk00igvbmxl",
 "source_urls": [
  "https://www.calcalistech.com/ctechnews/article/rk00igvbmxl",
  "https://cybersecuritycrunch.com/acquisitions/2026-12-29-entrust-plainid"
 ],
 "confidence": "verified"
},
{
 "id": "d099",
 "date": "2026-12-29",
 "company": "NoxBastion",
 "country": "加拿大",
 "region": "安大略省多伦多（Toronto）",
 "round": "种子轮（Seed）",
 "amount": "US$3.5M",
 "amount_usd_m": 3.5,
 "valuation": "",
 "investors": ["Frontier Lab（唯一披露投资方）"],
 "one_liner": "多伦多 AI 安全智能体公司拿到 350 万美元种子轮：给没有专职安全团队的中小企业配 7×24 AI 防守，默认从「只监测、审过再动」起步",
 "description": "12 月 29 日发布（新闻稿口径称 12 月 26 日宣布）：NoxBastion 获 Frontier Lab 350 万美元种子轮。Frontier Lab 是做数字资产做市和流动性服务的机构，是本轮唯一具名投资方。NoxBastion 的 AI 智能体把网站和 API 活动与身份系统、服务器、云服务的告警串起来查：例如连续登录失败后突然成功、紧接着账号被授予新权限；客户可先选 monitor-only 模式审阅智能体的判断，再逐项授权它限流、临时封某来源流量等响应。资金用于市场推广和下一代智能体研发；估值、客户数未披露。Dealroom 评论：这是 AI 安全热下的早期小额下注，尚无估值或客户数据披露。",
 "team": "未披露（新闻稿未列创始团队；媒体联系 Tony）",
 "source_url": "https://www.issuewire.com/noxbastion-raises-us35-million-in-seed-funding-from-frontier-lab-1885825467983904",
 "source_urls": [
  "https://www.issuewire.com/noxbastion-raises-us35-million-in-seed-funding-from-frontier-lab-1885825467983904",
  "https://dealroom.co/news/185341-noxbastion-raises-3-5m-seed-to-build-ai-security-agents/"
 ],
 "confidence": "verified"
},
{
 "id": "d100",
 "date": "2026-12-29",
 "company": "Thedex Inc.（TheDex）",
 "country": "美国",
 "region": "加州弗里蒙特（Fremont, CA）",
 "round": "成长轮（Growth investment；金额未披露）",
 "amount": "未披露（Dealroom：SEC Form D 显示 200 万美元 SAFE 中已售 30 万美元）",
 "amount_usd_m": None,
 "valuation": "",
 "investors": ["Cresivus Investment LLC（投资方）"],
 "one_liner": "Cresivus 投资硅谷 AI 原生安全平台 TheDex：把安全、合规、运营合到一个平台，替用 AI 智能体的企业找风险、修问题、并证明修好了",
 "description": "12 月 29 日 PRNewswire：北卡 Cary 的投资机构 Cresivus Investment LLC 宣布对 Thedex Inc. 做成长投资，其创始人兼管理合伙人 Sayam Bagade 加入 TheDex 董事会。TheDex 称平台面向「智能体企业」，用一个 AI 原生平台把安全、合规和运营合在一起：在组织的人员、系统和 AI 智能体里找风险、修复并验证修复；称已有生产客户。金额未披露；Dealroom 报道 SEC Form D 显示公司在 200 万美元 SAFE 中已售出 30 万美元、来自单一投资人。TheDex 2026 年成立于加州 Fremont，联合创始人 Ravi Korlimarla（CEO）和 Tamilselvan Tamilmani。Cresivus 称企业在做后量子准备并把更多工作交给 AI 智能体的当下，安全不能再一块块买。",
 "team": "联合创始人、CEO Ravi Korlimarla；联合创始人 Tamilselvan Tamilmani（Dealroom）；Cresivus 创始人兼管理合伙人 Sayam Bagade（加入董事会）",
 "source_url": "https://dealroom.co/news/185443-cresivus-backs-ai-security-startup-thedex-in-early-growth-bet/",
 "source_urls": [
  "https://dealroom.co/news/185443-cresivus-backs-ai-security-startup-thedex-in-early-growth-bet/",
  "https://www.prnewswire.com/news-releases/cresivus-investment-llc-invests-in-thedex-inc-a-silicon-valley-based-ai-native-security-platform-302975620.html"
 ],
 "confidence": "verified"
},
]
dids = {d["id"] for d in deals}
for d in new_deals:
    assert d["id"] not in dids, d["id"]
deals.extend(new_deals)
dump("ai-security-2026-deals.json", deals)

# ---------------- 术语 ----------------
g = load("ai-security-glossary.json")
new_terms = [
{
 "id": "zsp",
 "term": "ZSP（零常驻权限，要用时才临时给、用完收回）",
 "en": "Zero Standing Privileges",
 "cat": "identity",
 "hot": True,
 "plain": "平时不给账号任何固定权限，人或者 AI 智能体每次要读数据、办交易时才按当下场景临时授权一次，事情做完就收回，而不是给账号挂一堆永久管理员权限。",
 "use": "12 月 29 日 Entrust 收购的 PlainID 就主打这条，专治 AI 智能体拿着长期令牌越权。给政企做智能体身份/授权：把权限从「账号级」改成「动作级」是能卖进去的切口。",
 "src": "https://www.calcalistech.com/ctechnews/article/rk00igvbmxl"
},
{
 "id": "pbac",
 "term": "PBAC（基于策略的访问控制）",
 "en": "Policy-Based Access Control",
 "cat": "identity",
 "hot": True,
 "plain": "把「谁在什么情况下能做什么」写成一套集中策略，每个访问请求来时按当下上下文（身份、意图、数据、时间）实时判一次放不放行。",
 "use": "人和 AI 智能体混在一个系统里，靠它实时决定这个 agent 此刻能不能读这条数据、发这笔钱；比只看角色/属性的 RBAC、ABAC 更贴近智能体场景。",
 "src": "https://www.calcalistech.com/ctechnews/article/rk00igvbmxl"
},
{
 "id": "agent-tiered-governance",
 "term": "智能体分级治理（按风险高低分开管，不一刀切）",
 "en": "Tiered Agent Governance",
 "cat": "gov",
 "hot": True,
 "plain": "不按一套规矩管所有 AI 智能体，而是按用途、能力和风险高低分级，配上不同的评测、备案和监管要求；风险越高，管得越严。",
 "use": "12 月 29 日上海「模塑申城 2.0」方案明确要「探索开展智能体分级治理」，还要建智能体能力评测体系和测训一体攻防演练场——做评测、合规、安全围栏的厂商可以直接对标这几句话。",
 "src": "https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html"
},
{
 "id": "anti-distillation",
 "term": "反蒸馏采样（防别人拿输出训走你的模型）",
 "en": "Anti-Distillation Sampling",
 "cat": "aisec",
 "hot": True,
 "plain": "模型服务方在 API 返回里加采样扰动、噪声或水印，让对手拿提问和回答去训练「仿制模型」时学不准、学不像，抬高蒸馏成本。",
 "use": "12 月 29 日 Google 披露 Gemini 4 两个模型代码在测试环境被偷时，说靠自动检测、反蒸馏采样和快速封号对付模型窃取。做模型商要把它列标配；给政企采购模型服务时可以问一句「怎么防蒸馏」。",
 "src": "https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/"
},
{
 "id": "dajin-attack",
 "term": "「打金」攻击（钻进财务系统改付款指令偷企业钱）",
 "en": "Payment-Instruction Hijacking (\"Dajin\")",
 "cat": "attack",
 "hot": True,
 "plain": "黑产行话：不打银行核心，而是摸进企业 OA、ERP 或银企直联前置机，篡改付款指令，借企业自己的数字证书和自动化通道把钱转走。",
 "use": "12 月 29 日 360 在银企直联 AI 攻击溯源里用它：攻击者平台内置 22 万余条漏洞记录，100 多个任务盯 700 多个企业域名，有的从侦察到验证出款通道只用约 12 小时。给企业排查就抓三点：公网暴露、证书/U 盾管理、自动放行改人工复核。",
 "src": "https://www.news.cn/tech/20261229/a4777b2350094132a22c453f7d0e0217/c.html"
},
]
ids = {t["id"] for t in g["terms"]}
for t in new_terms:
    assert t["id"] not in ids, t["id"]
    assert t["cat"] in {"attack", "offense", "product", "identity", "aisec", "gov"}
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-30"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新通知 ----------------
u = load("ai-security-updates.json")
assert u["updates"][0]["date"] == "2026-12-29", u["updates"][0]["date"]
entry = {
 "date": "2026-12-30",
 "summary": "公安部刑侦局 12 月 29 日发全国预警：银企直联遭 AI 攻击，要求企事业单位立即排查（断网、拔 U 盾、联系银行停用证书、打 110），360 溯源锁定攻击者 AI 平台（22 万条漏洞记录、100 多个任务盯 700 多个企业域名）；Google 承认 Gemini 4 Hydrogen/Carbon 代码在圣诞期间从独立云测试环境被窃、Alphabet 向 SEC 提交 8-K；路透独家称工行、农行、建行 2027 年网安预算增加 10%–15%、某股份行 AI 安全预算拟增超 50%；上海《模塑申城 2.0》公布，探索智能体分级治理与智能体评测/攻防演练场；韩国总统府宣布 1 月投用国产安全专用 AI 模型、PQC 迁移提前到 2031；VulnCheck 一天报 6 个智能体/MCP 漏洞（Multica Desktop 9.4、OpenClaw 沙箱逃逸、Gmail MCP 等）和 Pulumi MCP 未授权 RCE；Anthropic 正式回应 Umber Finch 并删除数据；市场监管总局就《人工智能眼镜音视频数据收集要求》等 16 项强标拟立项征求意见；印度 RBI 年度报告点名智能体 AI 问责；新增 3 笔投融资（Entrust 收购 PlainID、NoxBastion、TheDex）+ 5 个术语。",
 "deals": ["d098", "d099", "d100"],
 "signals": ["s318", "s319", "s320", "s321", "s322", "s323", "s324", "s325", "s326", "s327", "s328", "s329", "s330"],
 "glossary": ["zsp", "pbac", "agent-tiered-governance", "anti-distillation", "dajin-attack"]
}
u["updates"].insert(0, entry)
u["meta"]["updated"] = "2026-12-30"
dump("ai-security-updates.json", u)

print("applied: signals +%d (now %d), deals +%d (now %d), terms +%d (now %d), updates now %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals), len(new_terms), len(g["terms"]), len(u["updates"])))
