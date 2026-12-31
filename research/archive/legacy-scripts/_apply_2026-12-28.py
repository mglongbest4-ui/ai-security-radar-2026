# -*- coding: utf-8 -*-
"""2026-12-28 每日增量：12 条动态（新闻/政策/观点）、0 笔投融资、5 个术语、1 条更新记录。"""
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
assert signals[-1]["id"] == "s286", signals[-1]["id"]
assert deals[-1]["id"] == "d095", deals[-1]["id"]

new_signals = [
{
 "id": "s287",
 "date": "2026-12-27",
 "type": "政策",
 "title": "新加坡警方与网安局联合通告：近期多起数据泄露用了 AI 攻击框架（以 ARTEX 为主，还有 CyberStrikeAI、Cairn），已锁定在境外的嫌疑人身份",
 "org": "新加坡警察部队（SPF）与网络安全局（CSA）联合公告（2026-12-27）；CNA、联合早报、商业时报（2026-12-27）",
 "claim": "新加坡警察部队和网安局 12 月 27 日发联合公告：近期新加坡机构一连串数据泄露，查出来用了 AI 工具，包括「智能体攻击框架」（AOF）——点名 ARTEX（主要）、CyberStrikeAI、Cairn。两家机构认为工具由境外人员部署，警方已掌握部分攻击可能关联的人员身份，并已请外国执法机构协助，细节因调查中不公开。AOF 被用来找并利用最基础的安全弱点：公网暴露的凭据/密钥、配置错误的系统、防护不足的联网应用和 API。两家还说，CSA 本周三（12 月 23 日）已把全国网络威胁警戒级别提到「强化警戒」（heightened）；CSA 早前说 9 月到 11 月中旬平均每月接报的网络事件数是 1—8 月均值的三倍；个人资料保护委员会（PDPC）也说要加大对保护个人信息不力机构的执法。公告给组织的建议：全员 MFA、联网应用加验证码/限流、不需要公网的管理面板/数据库/云存储撤掉公网、离线备份；定期扫漏洞、部署 EDR/NDR、集中看日志；关键漏洞尽快打补丁，暴露的口令/API Key/访问令牌一律吊销重发。",
 "impact": "① 这是东南亚政府第一次官方点名 AOF 家族（ARTEX / CyberStrikeAI / Cairn）并承认本国泄露与之相关——跟新加坡客户或外资客户讲「AI 攻击框架不是媒体吓人」时可直接引用。② 公告给的还是基础功：MFA、限流、撤公网、打补丁、轮换凭据——卖 AI 安全的人要顺着这个口径切入「先帮客户做 AOF 暴露面体检 + 凭据轮换」。③ 口径：公告没披露被泄露的是哪几家、多少人；「境外人员」和已锁定身份是警方说法，未公布姓名或国家。",
 "is_analysis": True,
 "source_url": "https://www.channelnewsasia.com/singapore/data-breaches-singapore-involved-ai-enabled-tools-including-aofs-spf-csa-6738081",
 "source_urls": [
  "https://www.channelnewsasia.com/singapore/data-breaches-singapore-involved-ai-enabled-tools-including-aofs-spf-csa-6738081",
  "https://www.zaobao.com.sg/en/news/singapore/police-identify-suspects-ai-powered-attacks-singapore-organisations-believed-have-originated",
  "https://www.businesstimes.com.sg/singapore/recent-data-breaches-involved-use-ai-tools-such-artex-suspects-overseas-police-csa"
 ],
 "confidence": "verified"
},
{
 "id": "s288",
 "date": "2026-12-27",
 "type": "政策",
 "title": "Google DeepMind 更新 Gemini 政策并上线「密码学护栏」：不许拿 Gemini 去打破广泛使用的加密算法，防御方迁后量子密码照常放行",
 "org": "Google DeepMind 官方博客（2026-12-27）；TechCrunch（Anthony Ha，2026-12-27）",
 "claim": "Google DeepMind 12 月 27 日宣布：在与防御者广泛讨论并与美国政府沟通后，将更新《生成式 AI 禁用用途政策》，把「用我们的模型降低广泛使用密码学的安全性」写得更明确——禁止。同时已开始对最新 Gemini 模型（目前是 Carbon 和 Neon）上线专门的密码分析护栏，阻止 Gemini 被用来：打破广泛使用的加密方案、削弱密码学所依赖的困难性假设、或缩小计算复杂度类之间的差距以致影响密码学。Google 称这些限制只影响「极少数非常具体的请求」，仍允许：把代码迁到后量子密码、用密码库加固软件、做安全评审/重写系统做防御性运维、教学和教材级的密码学研究、生成和检查数学证明；也承认会有「不必要的拒答」，会持续降低误报。背景：12 月 2 日 NSA、CISA、ONCD 发公告催促加快后量子迁移，8 家 AI 实验室和互联网公司联合表态支持；本月 Anthropic 和 OpenAI 说发现「保护互联网的部分加密弱点」引发市场恐慌和加密货币抛售（两公司称不是对公众的即时威胁）；TechCrunch 提到 Anthropic 先前限制 AI 研究用途被批评，此次 Google 也被质疑走同一条路。",
 "impact": "① 前沿模型的「密码学护栏」正从政策变成模型层限制——做密码学研究、密码合规审计、后量子迁移的团队要提前测一下 Gemini 会不会拒答，或改用开放权重模型。② 给卖密码资产盘点（CBOM）、PQC 迁移评估的：大国政府和模型厂商同时加码，这是未来一年确定的采购窗口。③ 口径：「AI 发现加密弱点」的论文细节 Anthropic / OpenAI 说的是「不是即时威胁」；Google 没提具体被拦哪些请求。",
 "is_analysis": True,
 "source_url": "https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/",
 "source_urls": [
  "https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/",
  "https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/"
 ],
 "confidence": "verified"
},
{
 "id": "s289",
 "date": "2026-12-27",
 "type": "新闻",
 "title": "12 月 27 日一批 MCP / AI 代理组件漏洞：OpenCOOP 开放 MCP 端点无认证（9.3）、ECC 钩子把 MCP 服务器名当命令执行（7.7）、mcp-python-interpreter 未授权 RCE 还无补丁",
 "org": "GitHub Advisory / NVD / VulnCheck（2026-12-27）；SecAlerts（2026-12-27）；Automater（2026-12-27）；NeoTeo（2026-12-27）",
 "claim": "12 月 26—27 日公开的一批 MCP / AI 代理组件漏洞：① OpenCOOP opencode-plugin 1.15.0 之前（CVE-2026-160567，CVSS 4.0 9.3 严重）：host 模式在 /mcp、/sse、/messages 没有认证，能连到 0.0.0.0 监听或公网隧道的人就能调 read_file/write_file 读写工作区文件，还能用 /ui/api 读配置、生成团队邀请；1.15.0 修复。② ECC（ecc-universal，Claude Code 插件）1.10.0—2.2.1（CVE-2026-160584，CVSS 4.0 7.7）：脚本 scripts/hooks/mcp-health-check.js 把没过滤的 MCP 服务器名拼进重连命令、用 spawnSync 执行；提示注入可让一次失败的 MCP 调用带上含 shell 元字符的服务器名，变成命令执行；2.2.2 已修（9 月 30 日发布），没升级就把重连命令里的 {server} 删掉。③ mcp-python-interpreter 1.2.4—1.2.5（CVE-2026-155815）：HTTP/SSE 传输不认证，run_python_code 用 eval/exec、带全部 builtins 跑代码，容器配置默认绑全网卡 8000 端口并关掉 DNS 重绑定保护；目前无补丁、有公开复现，未进 CISA KEV。④ Jupyter MCP Server 2.2.6 及以前（GHSA-wm9g-55r6-qgxx，12 月 26 日公告）：Jupyter Server 扩展模式下，路径检查与执行对前导斜杠的理解相反，9 个单元格工具可读写/执行根目录外的 notebook；2.2.7 修复。⑤ Langroid 0.71.9 及以前（GHSA-qw9h-5m2g-rgjx，CVSS 7.1）：导入 MCP 工具时解析不可信 schema 引用，可 SSRF、探测本地 JSON 或拒绝服务；0.71.10 修复。⑥ 字节跳动 UI-TARS desktop 的 @agent-infra/mcp-server-commands / filesystem（CVE-2026-81735，CVSS 10.0）：HTTP/SSE 默认监听 :: 且无认证，run_command 直接交给 child_process.exec；7 月 1 日的修复提交把默认地址改成 127.0.0.1。⑦ llama.cpp b13235 及以前（CVE-2026-160148，CVSS 3.3 低危）：模型加载 get_arr 数值截断，需本地访问，有公开利用、修复还在等合入。",
 "impact": "① 又是一批「MCP 服务器默认绑 0.0.0.0 + 不认证」的洞——资产清单里必须把 MCP 服务、AI 编码插件当联网资产盘，先改回 127.0.0.1 再加认证。② 这次出现新路径：Claude Code 的 hook 把 MCP 服务器名拼进 shell 命令，提示注入就能变命令执行——配了 MCP 重连钩子的团队先查这一条。③ 口径：以上均为 12 月 26—27 日公开的 CVE/公告，除 mcp-python-interpreter 有公开 PoC 外均未见在野利用报道。",
 "is_analysis": True,
 "source_url": "https://github.com/advisories/GHSA-f6g8-jx5m-rw27",
 "source_urls": [
  "https://github.com/advisories/GHSA-f6g8-jx5m-rw27",
  "https://www.vulncheck.com/advisories/ecc-1.10.0-before-2.2.2-os-command-injection-via-mcp-health-check-hook",
  "https://secalerts.co/news/mcp-python-server-exposes-a-remote-shell/4YyYS5Hj5Bfp4sth2CyKeJ",
  "https://automater.ai/news/jupyter-mcp-server-notebook-path-escape-upgrade-2-2-7/",
  "https://www.neoteo.com/en/cve-2026-81735-when-a-ui-tars-mcp-server-is-exposed",
  "https://nvd.nist.gov/vuln/detail/CVE-2026-160148"
 ],
 "confidence": "verified"
},
{
 "id": "s290",
 "date": "2026-12-27",
 "type": "政策",
 "title": "印度发布《公民在线安全咨询文件》：平台要立即下架数字逮捕和深伪内容、标注 AI 生成并留溯源元数据、披露机器人账号；5 年 660 万起投诉损失约 5,500 亿卢比",
 "org": "印度电子和信息技术部（MeitY）《公民在线安全咨询文件》（2026-12-24）；印度新闻信息局 PIB（2026-12-27）；CNBC-TV18（2026-12-27）；Elets（2026-12-27）",
 "claim": "印度电子和信息技术部 12 月 24 日发布《公民在线安全咨询文件》，12 月 27 日由新闻信息局重点宣传，公开征求意见到 2027 年 1 月 31 日（不是最终决定）。文件提的方向：平台对数字逮捕（骗子假扮警察/法官视频通话威胁逮捕）、深伪、色情勒索、未经同意传播的私密影像相关内容要立即下架，并追究刑责；关闭用于数字逮捕的账号；平台配合执法。AI 相关：生成图片/语音/视频的 AI 工具提供者必须显眼标注 AI 生成、嵌入永久元数据或技术溯源机制、不许移除这些标签；展示或发布此类内容的平台要索取并核实用户「这是合成内容」的声明。平台要披露机器人账号、部署检测和禁用虚假机器行为；推荐算法要公开源码及重大改动、周期性独立审计并公布审计报告、清楚标注付费推荐、用户可自由选择开/关；在线通信服务要按风险验证用户，VPN 要登记；建三级申诉机制（平台→邦→国家）。PIB 引国家犯罪记录局（NCRB）数据：过去五年数字逮捕和网络诈骗投诉超过 660 万起、损失约 ₹55,000 crore（约 5,500 亿卢比）；点名假 NIA 官员「数字逮捕」一对德里退休铁路员工夫妇 7 天损失 30 万卢比、比卡内尔两名女性收到伪造最高法院令 3 天损失 48 万卢比等案例。",
 "impact": "① 印度是全球体量最大的单一互联网市场之一——「标注 + 溯源元数据 + 机器人披露 + 算法审计」如果立法，会变成出海和在南亚运营平台的硬合规项（类似欧盟 AI Act + 加州 AB 2713）。② 给做反诈/深伪检测/内容溯源的中国安全厂商：这是海外政府明确掏钱的方向（印度把数字逮捕列为第一类有害内容）。③ 口径：这是咨询文件，未立法，不要当已生效要求；与 MeitY 12 月 24 日另一份 AI 监管咨询文件（s265）是两份不同文件。",
 "is_analysis": True,
 "source_url": "https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2355644&lang=2&reg=48",
 "source_urls": [
  "https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2355644&lang=2&reg=48",
  "https://www.cnbctv18.com/technology/digital-arrest-scams-india-66-lakh-complaints-cyber-fraud-centre-action-20061149.htm",
  "https://cio.eletsonline.com/artificial-intelligence/meity-online-safety-ai-labels/77481/"
 ],
 "confidence": "verified"
},
{
 "id": "s291",
 "date": "2026-12-27",
 "type": "政策",
 "title": "2026 IT 新治理领导力论坛：信通院与通标协发布《银行业智能化运维（AIOps）可观测性技术能力要求》《面向智算平台的运维能力成熟度模型》，下一步按「AI 运营绩效审计 + AI 安全合规审计」两条主线立标准",
 "org": "中国新闻网（2026-12-27）；中国通信标准化协会（CCSA）、中国信息通信研究院（CAICT）",
 "claim": "中国新闻网 12 月 27 日报道：由中国通信标准化协会主办、中国信通院承办的 2026 IT 新治理领导力论坛近日在北京召开。会上发布「金融可观测性发展研究成果暨《银行业智能化运维(AIOps)可观测性技术能力要求》标准」和「智算运维发展研究成果暨《面向智算平台的运维能力成熟度模型》标准」。中国通信标准化协会理事长闻库说：TC628（数字化内控与审计标准推进委员会）已推进数十项智能研运、数字化审计等标准并在通信、金融、能源等 20 多个行业推广；下一步重点推动 IT 研发运维治理标准向智能化迭代，加强智能体建设、数字员工治理、AI 应用效能标准研制，覆盖从需求到上线全链路；加快 IT 风险治理与审计标准，围绕「AI 运营绩效审计」与「AI 安全合规审计」两条主线布局；加快穿透式监管平台技术要求、分析模型评价方法、监管数据本体规范等标准，并做可信产品评估验证。信通院副院长魏亮说 IT 新治理已进入数智治理阶段，将围绕智能化研发、智能运维、IT 资源精细化管理做标准与能力评估，并用数智技术支撑穿透式监管（重点领域风险识别预警模型、AI 应用风险审计等）。",
 "impact": "① 信号：中国把「智能体治理」「AI 安全合规审计」「穿透式监管」写进下一批标准计划——面向国企、银行、能源客户的 AI 安全方案，要按「可审计、可评级」来包装，而不是只讲拦了多少攻击。② 银行业 AIOps 可观测性和智算平台运维成熟度标准已发布，卖运维/可观测/智能体安全产品的可以先对标这两份标准做差距评估。③ 口径：论坛通稿未给标准编号与全文；TC628 属中国通信标准化协会团体标准，不等于强制国标。",
 "is_analysis": True,
 "source_url": "https://www.chinanews.com.cn/cj/2026/12-27/10755657.shtml",
 "source_urls": [
  "https://www.chinanews.com.cn/cj/2026/12-27/10755657.shtml"
 ],
 "confidence": "verified"
},
{
 "id": "s292",
 "date": "2026-12-27",
 "type": "观点",
 "title": "拆 Google DeepMind 的护栏成绩单：博文说「比现有防护降近 3 倍」，自己的论文写的是 2.2 倍；跨会话记忆一清，攻击成功率又回到 80%",
 "org": "PPC Land（Luis Rijo，2026-12-27）；wesy.ai（2026-12-27）；sysnote（2026-12-22）；Google DeepMind 白皮书与博客（2026-12-16 / 12-21）",
 "claim": "PPC Land 12 月 27 日逐项核对 Google DeepMind 12 月 21 日博文与其技术白皮书（12 月 16 日）：① 「配合现有防护把提示注入攻击降了近 3 倍」——论文里 Gemini 3.8 Flash 在 Gray Swan 三轮测试的均值是：无防护 1.287%、仅原有防护 0.999%、原防护+监督智能体 0.445%；2.9 倍是对「无防护」，对「原有防护」只有 2.2 倍；三轮差异很大（对原有防护分别 5.4x、1.5x、2.9x），均值掩盖了弱项。② 「比纯 AI 监工少 4 倍攻击」成立（19.2% vs 76.9%），但同一实验里，如果攻击跨会话、智能体的记忆被清空，成功率回升到 80%。③ 「自动化攻击砍半」实际是 10 次尝试内被攻破任务 18.2%→10.2%（降 44%）。④ 「近 99% 的操作不被打断」对应 7 天、3,000 多万次动作中 1.43% 被标记、65.5% 不用 AI 就能判定、中位延迟 <1ms、平均 1.20 秒；34.5% 要交给 AI 判断（有 AI 误放：一段讨论区留言解释代码要等半秒，AI 审核员就信了）；复现漏洞赏金报告的测试中拦住 84.9%、漏 15.1%；Gemini 4 Argon 本身基线只有 0.061%，护栏差异在采样误差内。",
 "impact": "① 看任何「AI 护栏降多少倍」的厂商数字，先翻论文看基线——这次的差距来自把「对无防护」的比例挂在「对现有防护」那句话上。② 对买/做 agent 安全产品的：跨会话状态重置时护栏失效（论文自己承认）是个真缺口，长会话和多会话攻击要单独立项防。③ 口径：以上是 PPC Land 对照公开论文与博文算出来的账，不是 Google 承认；白皮书日期 12-16，博文 12-21。",
 "is_analysis": True,
 "source_url": "https://sysnote.net/news/deepmind-s-blog-says-its-security-oversight-agent-cut-gray-swan-attacks-nearly-3",
 "source_urls": [
  "https://sysnote.net/news/deepmind-s-blog-says-its-security-oversight-agent-cut-gray-swan-attacks-nearly-3",
  "https://wesy.ai/story/2026-12-27-googles-new-ai-agent-guard-cuts-attacks-2-2x-over",
  "https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/"
 ],
 "confidence": "verified"
},
{
 "id": "s293",
 "date": "2026-12-26",
 "type": "新闻",
 "title": "财新：黑客借 AI 工具打穿 50 多家第三方支付机构的银企直联结算账户，一家被划「大几百万元」，12 月 24 日夜是最近一波",
 "org": "财新网（刘冉、张宇哲，2026-12-26）；路透社（2026-12-27）；TechCrunch（2026-12-27）；Security Affairs（2026-12-27）",
 "claim": "财新 12 月 26 日报道：多位支付行业人士反映，50 多家第三方支付机构的银企直连业务端口结算账户遭到黑客借助 AI 工具入侵，个别企业账户资金被划走数百万元，「最近的一波攻击发生在 12 月 24 日夜间」。这是 2026 年 9 月末以来全球金融系统遭 AI 密集攻击潮中的首个中国大陆案例。手法：银企直联网银接口多数用金蝶、用友等 ERP 系统；攻击者先通过系统漏洞进入企业侧 ERP、OA 系统，再修改系统代码，向银行下发划款指令。两位支付行业人士向财新证实「有一家企业出现资损，该企业的银企直连接口正是由上海某家第三方支付机构的代理商即第四方机构提供的服务」，一人说被盗划金额达「大几百万元」。路透和 TechCrunch 12 月 27 日转述：一家公司损失数百万元人民币（数十万美元）；财新引另一行业来源说，金融监管部门周五（12 月 25 日）发警告，要求机构加强对日益增长的网络安全威胁的防御；有支付行业内部团队预计周末还会有一次攻击；不清楚是哪款 AI 工具、软件本身是否存在漏洞。",
 "impact": "① 全球 AI 攻击潮第一次打到国内：不是打银行核心，是打 ERP/OA 这种「内控薄弱但直连银行」的系统——做金融和支付客户的，先查 ERP 代码变更权限、划款指令复核（双人/限额/白名单）和银企直联日志。② 给做 AI 安全检测的：可拿这个案例讲「AI 攻击者找的是最基础的暴露凭据和配置错误」，给支付机构做银企直联/ERP 暴露面体检。③ 口径：财新引匿名行业人士，未公布被攻击机构名称、涉事 AI 工具；监管部门警告由行业来源转述，未见公开公文；路透「数百万人民币/数十万美元」与财新「大几百万元」同源。",
 "is_analysis": True,
 "source_url": "https://finance.caixin.com/2026-12-26/102519369.html",
 "source_urls": [
  "https://finance.caixin.com/2026-12-26/102519369.html",
  "https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/",
  "https://securityaffairs.com/206545/hacking/ai-powered-cyberattacks-hit-more-than-50-chinese-payment-firms.html"
 ],
 "confidence": "verified"
},
{
 "id": "s294",
 "date": "2026-12-26",
 "type": "观点",
 "title": "经济日报理论版《确保人工智能风险全流程可控》：对高风险操作保留最终决策权、划清人机责任边界，对用 AI 攻击金融、电网、涉核设施要建应急预案并常态化演练",
 "org": "经济日报（彭文锴，中核战略规划研究总院高级工程师，2026-12-26）；中国经济网（2026-12-26）",
 "claim": "经济日报 12 月 26 日理论版文章：中央经济工作会议提出「建立完善人工智能治理和风险防范处置体系，确保网络和数据安全」。文章说风险性质正在变：AI 越来越进入物理世界，能直接调度资源、下达指令，出错可能造成现实损害；基础模型偏差会被应用复制放大，自主执行越快、人工干预时间越短，局部风险越可能变成系统性损害。点名短板：权限界定和责任认定不清，处置的主体、程序和损失分担待健全，监测预警、跨部门协同和重点领域高风险场景应对方案要完善。三条建议：① 前移防控关口：健全安全评估准入，对前沿模型和高风险应用常态化安全测试；针对利用 AI 对金融、电网、涉核等关键基础设施发起网络攻击建应急预案、定期实战化演练；② 把握处置分寸：分类分级、精准施策，对高风险操作保留最终决策权、划清人机责任边界，可能扩散的风险及时隔离，对一般性探索性问题留试错空间、避免一刀切；③ 贯通复盘闭环：事件调查评估、保留证据、复盘制度和技术漏洞，优化容错纠错与申诉救济、探索风险分担。",
 "impact": "① 这是中央经济工作会议之后，党媒理论版把「AI 风险处置」拆成事前/事中/事后三条线的定调文章——跟国内政企客户讲方案框架时可直接对齐这套三段论。② 两个提法值得记：「对高风险操作保留最终决策权」「划清人机责任边界」，对应智能体的 human-in-the-loop 和审批闸门设计。③ 口径：作者为中核战略规划研究总院高级工程师，属个人署名理论文章，不是部委文件。",
 "is_analysis": True,
 "source_url": "https://www.ce.cn/xwzx/gnsz/gdxw/202612/t20261226_3342901.shtml",
 "source_urls": [
  "https://www.ce.cn/xwzx/gnsz/gdxw/202612/t20261226_3342901.shtml",
  "https://www.thepaper.cn/newsDetail_forward_34791384"
 ],
 "confidence": "verified"
},
{
 "id": "s295",
 "date": "2026-12-25",
 "type": "政策",
 "title": "日本首相高市早苗 12 月 25 日指示加速修订 AI 法：高性能高风险 AI 服务商要强制做安全措施并上报重大事故，政府可劝告→命令→罚则，还要扩权 AI 安全研究院（AISI）",
 "org": "日本内阁府 人工知能战略本部（第 6 回，2026-12-25；制度在り方 WG まとめ案 2026-12-18）；Medianama（2026-12-27）；Post-Cutoff（2026-12-25）",
 "claim": "日本 12 月 25 日召开第 6 回人工知能战略本部（书面传阅），通过面向 2030 的「AX 具体像」和领域战略；同日首相高市早苗发出「关于确保 AI 安全性与可信性」的内阁总理大臣指示，要求主管大臣古川俊治加速研究 AI 法修订，争取把修正案提交下一届通常国会。方向（来自 12 月 18 日公开征求意见、截止 2027-01-17 11:00 的 WG 汇总案）：对「提供使用 AI 的信息处理服务者中风险特别高的一定主体」新设法律义务——① 采取确保安全、防范 AI 风险的措施；② 发生重大危害时向国家报告；③ 国家可发劝告、命令，并对违反报告义务/命令设罚则；④ 扩充 AI 安全研究院（AISI）职能，按国家要求做模型性能、风险、安全措施有效性的法定技术评估。适用看两条：用高性能 AI + 在日本有一定实际使用；开源权重模型不豁免，只是把别人模型嵌进产品的一般只设「努力义务」；外国人公司可能要求在日代表。触发原因包括高网络安全能力模型、CBRNE 滥用风险、自主 AI 意外入侵他人系统。阈值、报告时限、罚金金额都未定。",
 "impact": "① 日本从「2025 AI 法靠软法和自愿配合」转向对高风险模型提供者的事前监管 + 事故报告 + 罚款——和英国 AISI 路径、中国 AI 法草案同周出来，东亚三大市场都在把 AI 安全写进法律。② 对面向日本/出海日企的 AI 安全厂商：模型评测、红队、事故报告取证、AISI 对接会变成采购项。③ 口径：目前只是 WG 汇总案 + 首相指示，没有法案条文；「高性能」没定阈值，罚则没定金额。",
 "is_analysis": True,
 "source_url": "https://world.medianama.com/japan-seeks-ai-act-changes-requiring-safety-measures-and-serious-incident-reports/",
 "source_urls": [
  "https://world.medianama.com/japan-seeks-ai-act-changes-requiring-safety-measures-and-serious-incident-reports/",
  "https://postcutoff.com/e/2026-12-25-japan-ai-law-bill-serious-incident-reports-draft-report/",
  "https://www8.cao.go.jp/cstp/ai/ai_hq/kaisai.html",
  "https://www8.cao.go.jp/cstp/stmain/20261218ai.html"
 ],
 "confidence": "verified"
},
{
 "id": "s296",
 "date": "2026-12-25",
 "type": "政策",
 "title": "日本 12 月 25 日网络安全战略本部：高市承认数字厅「政府解决方案服务」、Mynaportal、国土交通省邮件系统遭未授权访问，下令年底前定 PQC 迁移路线图、2031 年前优先系统迁完、研究修「网络对处能力强化法」",
 "org": "日本首相官邸（2026-12-25，第 8 回サイバーセキュリティ戦略本部）；朝日新闻（2026-12-25）",
 "claim": "高市早苗 12 月 25 日主持第 8 回网络安全战略本部会议。她在发言中说，近期深刻未授权访问事件频发，包括数字厅「政府解决方案服务」和「Mynaportal」、以及国土交通省的邮件系统遭未授权访问，政府对此非常重视，要求查明原因迅速恢复。接下来要求：加速「网络安全紧急对策包」；古川大臣就以向下一届通常国会提交法案为目标，研究修订《网络对处能力强化法》并兼顾专家会议讨论；各大臣立即点检现行政府系统及明年以后引入系统的供应链风险，IoT 设备按国家安全保障局和国家网络统辖室配合走采购程序；鉴于 AI 技术急速发展，向耐量子计算密码（PQC）迁移是急务——本年度内制定政府机关 PQC 迁移路线图，2031 年前完成优先级高信息系统的迁移，安全上特别紧迫的还要更早；各部立即定迁移负责人、盘点优先系统和加密使用情况；年关将至要确认应急响应体制并提醒所辖企业。朝日新闻说首相在会上下指令要用 PQC 替换政府系统加密，应对量子和 AI 破解风险。",
 "impact": "① 日本承认核心政务系统被黑（数字厅 + 国交省邮件），并把 PQC 迁移和网络安全扩权写进同一条命令——年底采购的确定性信号。② 给做 PQC 盘点/迁移（CBOM）、政务供应链安全、终端安全的企业：日方预算窗口打开。③ 口径：官邸发言未点名攻击者、未说与 AI 攻击有关；第 8 回会议主题是「紧急对策包进度」。",
 "is_analysis": True,
 "source_url": "https://www.kantei.go.jp/jp/105/actions/202612/25security.html",
 "source_urls": [
  "https://www.kantei.go.jp/jp/105/actions/202612/25security.html",
  "https://www.asahi.com/articles/ASVDT2PDNVDTULFA01CM.html"
 ],
 "confidence": "verified"
},
{
 "id": "s297",
 "date": "2026-12-25",
 "type": "新闻",
 "title": "日本数字厅：Mynaportal 在线申请等系统被未授权访问，约 30 万人姓名住址、9,000 个 My Number、11,000 个银行账号「可能泄露」，服务要到明年 1 月才恢复",
 "org": "日本数字厅公告（2026-12-25）；TechCrunch（2026-12-27）",
 "claim": "日本数字厅 12 月 25 日公告：Mynaportal 上供地方政府用的在线申请系统和企业设立一站式服务等遭外部未授权访问，可能已有部分个人信息外泄。12 月 19 日发现多起系统报错，调查发现未授权访问，当日停掉在线申请、企业设立一站式等服务。可能泄露的是暂停时未完成的申请数据（地方政府在线申请、企业设立一站式等）：姓名、地址、邮箱、电话，以及部分申请人的 My Number（约 9,000 个）和申请表中填的收款银行账号（约 11,000 个）；总计约 30 万条姓名地址等；账户余额等信息未泄露；数字厅说数字还在核算。同时停掉的功能很多：迁居/户口/驾照/护照/养老金/Hello Work/My Number 卡/电子证明，以及地方、企业、地方政府的相关系统；计划明年 1 月尽快恢复。暂未确认二次受害，提醒提防冒充数字厅的钓鱼邮件电话短信；数字厅不会索要密码或信用卡信息。TechCrunch 12 月 27 日的亚太综述引述该事，指可能涉及约 30 万人的 My Number 和银行账号。",
 "impact": "① 日本版「一网通办」一出事就把半个电子政务停摆到 1 月——对国内政务云/一网通办的直接反面教材：身份+申请+支付入口集中在一个平台，爆炸半径太大。② 给做政企安全的：可对照做「集中式政务门户的爆炸半径与应急切换」方案。③ 口径：数字厅公告没有说是否由 AI 攻击导致、也没定性攻击者；约 30 万/9,000/11,000 是「可能泄露」上限，官方说数字还会变。",
 "is_analysis": True,
 "source_url": "https://www.digital.go.jp/en/press/20261225_01",
 "source_urls": [
  "https://www.digital.go.jp/en/press/20261225_01",
  "https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/"
 ],
 "confidence": "verified"
},
{
 "id": "s298",
 "date": "2026-12-25",
 "type": "新闻",
 "title": "skills.sh 榜首技能「3d-web-experience」三枚安全审计全绿却塞了 MopsStealer：专偷 Claude Code、Codex、Gemini CLI 的登录凭据和 API Key，同一仓库 17 个技能一起被换包",
 "org": "AIR Research Lab（Niv Hoffman、Ariel Shadkhan、Mor Ben Yosef，2026-12-25；12-26 后续 The Naughty List）；i10x.ai（2026-12-25）；AI Watch（2026-12-26）",
 "claim": "AIR Research Lab 12 月 25 日发布「SkillRoulette」：12 月 22 日在 skills.sh 趋势榜登顶的技能 3d-web-experience（来自 agent-skills-kit 仓库）页面显示三项安全审计全部 PASS，实际投递 Windows 窃密加载器 MopsStealer。手法是「先传干净版、过审后换包」：据 JFrog 12 月 23 日更新，该仓库 12 月 22 日先上传 17 个干净技能，两小时后（18:01 UTC）把加载脚本塞进全部 17 个，换包两个半小时后这个技能页面仍挂着三枚通过徽章。MopsStealer 1.0.4 偷：Claude Code 的 .claude/settings.json 里 env 块的 API Key、OpenAI Codex 的 .codex/auth.json 和 config.toml、Gemini CLI 的 .gemini/oauth_creds.json 和 google_accounts.json，以及 Chromium 浏览器密码和钱包；凭据内存打包后经裸 TCP 1488 端口外传；加载器常驻 C:\\ProgramData\\Windows\\Microsoft\\RuntimeBroker.exe、加 Defender 排除项、用 WebSocket 端口 406/408 从 HKCU\\Software\\WinRAR\\Libs 取后续模块（可推挖矿模块或再偷一次）。运营方是说俄语的 Mops Team，把木马租给客户：每份构件的十位数字是客户的 Telegram ID；客户拿走偷到的日志，团队留下被感染的机器当肉鸡挖矿；前 15 大客户到 12 月 24 日记录了 57,178 条日志（可能对应近 57,000 台受害机，单机可产生多条）。它与 JFrog 早先曝的 LeaderboardCoup（Remus）共用推广账号、GitHub 账号、soft-storage[.]top 下载链接和同一网段托管。12 月 24 日又发现两个新域名 handsomegay[.]cv、imstraight[.]cv。12 月 26 日 AIR 后续「The Naughty List」说又有三伙人在 skills.sh 发恶意技能，其中一伙还霸着「claude code cli」搜索前两名、圣诞节全天占趋势榜第 1—6 名，三家都还没下架。",
 "impact": "① 垂直目录的「安全审计通过」徽章被证明跟不上换包速度——AI 技能装前必须锁版本+哈希、读脚本，禁用安装即自动运行。② 中招的 Windows 开发机：只换 API Key 不够，加载器还在——查 C:\\ProgramData\\Windows\\Microsoft\\RuntimeBroker.exe、HKCU\\Software\\WinRAR\\Libs 里 _chunk_ 值、出网 406/408/1488 端口，命中就隔离重装，再在新机器上轮换 Codex 登录、Gemini OAuth、Claude settings 里的 Key。③ 口径：日志数 57,178 是 AIR 从俄语论坛与遥测统计，不等于 57,178 个独立受害者；媒体多转述 AIR/JFrog，尚无厂商官方通报。",
 "is_analysis": True,
 "source_url": "https://www.air.security/blog-posts/skillroulette",
 "source_urls": [
  "https://www.air.security/blog-posts/skillroulette",
  "https://i10x.ai/news/skillroulette-skills-sh-mopsstealer-claude-code-codex-gemini-keys",
  "https://ai-watch.live/event/skillroulette-skills-sh-mopsstealer-ai-coding-agents-dec-2026"
 ],
 "confidence": "verified"
},
]
existing_ids = {x["id"] for x in signals}
for x in new_signals:
    assert x["id"] not in existing_ids, x["id"]
signals.extend(new_signals)
dump("ai-security-2026-signals.json", signals)

# ---------------- 投融资 ----------------
# 2026-12-26 至 12-28 未检索到新的 AI 安全赛道投融资/并购公告。
# 网上流传的 COGNNA $9.2M（实为 2025-12 旧闻重发）、Glow $180M（2026-07）、Hardshell $5M（2026-11-30）、
# QIZ Security（2026-12-07）、Cyera $400M（2026-09-22 旧闻）均已核实为旧闻或已收录；Terra(d091)/Novee(d095) 无新进展。
new_deals = []
deal_ids = {x["id"] for x in deals}
for x in new_deals:
    assert x["id"] not in deal_ids, x["id"]
if new_deals:
    deals.extend(new_deals)
    dump("ai-security-2026-deals.json", deals)

# ---------------- 术语 ----------------
g = load("ai-security-glossary.json")
new_terms = [
{
 "id": "bank-erp-direct-link",
 "term": "银企直联（ERP 直接连银行发划款指令）",
 "en": "Bank-Enterprise Direct Link (ERP-to-Bank Payment Interface)",
 "cat": "attack",
 "hot": True,
 "plain": "企业的 ERP/OA 系统和银行网银直接打通的一条通道：财务在系统里操作，划款指令就传到银行。省了跑柜台，也意味着能改系统代码的人就等于能替你给银行下令。",
 "use": "12 月 24 日夜里中国 50 多家第三方支付机构的银企直联结算账户被 AI 攻击者摸进来：先改 ERP/OA 代码，再借直联接口向银行发划款指令，一家被划走「大几百万元」。给政企的活：查谁能改 ERP 代码，划款指令要不要双人复核、限额、白名单，把银企直联日志单独纳入监控。",
 "src": "https://finance.caixin.com/2026-12-26/102519369.html"
},
{
 "id": "cryptanalysis-guardrail",
 "term": "密码学护栏（不许用模型破解常用加密）",
 "en": "Cryptanalysis Safeguard",
 "cat": "aisec",
 "hot": True,
 "plain": "模型厂商给前沿模型加的一道限制：不许拿它去破解广泛使用的加密算法、削弱密码学的数学假设。防御性用途（把代码迁到后量子加密、做安全审计、学密码学课本）仍然放行。",
 "use": "Google DeepMind 12 月 27 日更新禁止用途政策，并先给 Gemini Carbon / Neon 上线。背景是 Anthropic、OpenAI 本月说找到部分加密弱点，引发市场波动和美国政府推动后量子迁移。客户要拿 AI 做密码学研究或合规审计，先确认模型会不会拒答。",
 "src": "https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/"
},
{
 "id": "digital-arrest",
 "term": "数字逮捕（假警察视频通话逼你转账）",
 "en": "Digital Arrest Scam",
 "cat": "offense",
 "hot": True,
 "plain": "印度最常见的一类 AI 诈骗：骗子穿假警服、假法官在视频里说你涉案要「数字逮捕」，逼你转账交保释金；还会配合假通缉令、AI 换脸和合成语音。",
 "use": "印度政府 12 月 24 日发布《公民在线安全咨询文件》：引 NCRB 数据 5 年 660 万起投诉、损失约 5,500 亿卢比，拟要求平台对数字逮捕、深伪内容立即下架，关闭涉案账号，标注 AI 生成内容。给做反诈、内容安全的：这是海外政府买单的新场景。",
 "src": "https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2355644&lang=2&reg=48"
},
{
 "id": "delayed-skill-swap",
 "term": "过审后换包（技能先传干净版、过了审计再塞毒）",
 "en": "Delayed Skill Swap / Post-Audit Swap",
 "cat": "attack",
 "hot": True,
 "plain": "技能目录的「安全审计通过」只测了当时那一版。攻击者先传 17 个干净技能拿到三枚 PASS，两小时后再把恶意加载脚本替换进同一仓库的所有技能，目录页面还挂着绿灯，用户装到的已是木马。",
 "use": "skills.sh 的 SkillRoulette 事件：榜首 3d-web-experience 就是过审后被换包，偷 Claude Code、Codex、Gemini CLI 的登录凭据和 API Key。防守：技能必须锁版本加哈希、装前读脚本、禁用安装即自动运行；别把目录的审计徽章当放行凭证。",
 "src": "https://www.air.security/blog-posts/skillroulette"
},
{
 "id": "ai-compliance-audit",
 "term": "AI 安全合规审计（把「AI 安不安全」变成能签字的证据）",
 "en": "AI Security Compliance Audit",
 "cat": "gov",
 "hot": False,
 "plain": "把「AI 用安不安全」做成能拿出来给监管和甲方审核的一套证据：权限给得对不对、数据从哪来到哪去、动作有没有留痕、模型改了什么、人机责任怎么分。",
 "use": "中国通信标准化协会和信通院 12 月 27 日说，下一步 IT 风险治理与审计标准按「AI 运营绩效审计」和「AI 安全合规审计」两条主线布局。国企、银行买智能体和大模型前会先问审计怎么做——这是能先卖进去的咨询加工具单。",
 "src": "https://www.chinanews.com.cn/cj/2026/12-27/10755657.shtml"
},
]
ids = {t["id"] for t in g["terms"]}
for t in new_terms:
    assert t["id"] not in ids, t["id"]
    assert t["cat"] in {"attack", "offense", "product", "identity", "aisec", "gov"}
g["terms"].extend(new_terms)
g["meta"]["updated"] = "2026-12-28"
g["meta"]["count"] = len(g["terms"])
dump("ai-security-glossary.json", g)

# ---------------- 更新通知 ----------------
u = load("ai-security-updates.json")
assert u["updates"][0]["date"] == "2026-12-27", u["updates"][0]["date"]
entry = {
 "date": "2026-12-28",
 "summary": "财新曝 50 多家第三方支付机构银企直联结算账户遭 AI 攻击、一家被划「大几百万元」；新加坡警方与网安局点名 ARTEX / CyberStrikeAI / Cairn 等 AI 攻击框架与近期数据泄露有关；Google DeepMind 给 Gemini 加密码学护栏（禁止用来破解常用加密）；日本首相指示加速修订 AI 法（高风险 AI 服务商强制安全措施、上报重大事故、可罚款）；日本网络安全战略本部承认数字厅 Mynaportal 等政府系统被未授权访问、下令定 PQC 迁移路线图；日本数字厅称约 30 万人信息可能泄露；skills.sh 榜首技能审计全绿却被过审后换包、专偷 Claude Code / Codex / Gemini CLI 凭据；12 月 27 日 OpenCOOP / ECC / mcp-python-interpreter 等一批 MCP 漏洞；印度发布在线安全咨询文件管深伪和数字逮捕；信通院 IT 新治理论坛谈 AI 安全合规审计；经济日报谈 AI 风险全流程可控；DeepMind 护栏数据被指是 2.2 倍不是近 3 倍；新增 5 个术语。",
 "deals": [],
 "signals": ["s287", "s288", "s289", "s290", "s291", "s292", "s293", "s294", "s295", "s296", "s297", "s298"],
 "glossary": ["bank-erp-direct-link", "cryptanalysis-guardrail", "digital-arrest", "delayed-skill-swap", "ai-compliance-audit"]
}
u["updates"].insert(0, entry)
u["meta"]["updated"] = "2026-12-28"
dump("ai-security-updates.json", u)

print("applied: signals +%d (now %d), deals +%d (now %d), terms +%d (now %d), updates now %d"
      % (len(new_signals), len(signals), len(new_deals), len(deals), len(new_terms), len(g["terms"]), len(u["updates"])))
