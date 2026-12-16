# -*- coding: utf-8 -*-
"""Builds the single-file HTML page (v2 · 暗夜朱砂 液态玻璃 UI) from the JSON datasets.

输入：research/ai-security-2025|2026-deals.json、ai-security-2025|2026-signals.json、
      ai-security-glossary.json、ai-security-updates.json（首页「更新通知」推送日志）、
      research/modules/*.html
模板：research/template_v2.html（占位符替换，页面里的日期与数字全部由 JS 按数据现算）

这样每日 08:00 的自动任务只要往 JSON 里加数据、重跑本脚本，产出就是新版 UI，
不会回退到旧版；模块（我的情况 / AI 分析建议）加新版本也只需要在 MODULES 里加一行。

注意：下面三件事由 template_v2.html 的前端代码完成，本脚本和 JSON 都不要掺和：
  1. 金额：页面按常量 USD_TO_RMB（1 USD ≈ 7.25 RMB）把 amount 里的美元换成
     人民币为主显示，括号里保留原美元额；JSON 里的 amount 照原文写，不要预先换算。
  2. 版本列表：我的情况 / AI 分析进入时先显示按日期倒序的版本目录，点开某一期才进正文；
     MODULES 每加一条带 date 的版本，它会自动出现在列表最上并成为「最新版」。
  3. 手机端胶囊：筛选栏在手机宽度下换行铺满、不横滑，滑块隐藏，由模板 CSS 处理。
"""
import io
import json
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_PATH = os.path.join(BASE, "research", "template_v2.html")


def p(*parts):
    return os.path.join(BASE, *parts)


def load(path, default):
    if os.path.exists(path):
        with io.open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


# ---- 数据 ----------------------------------------------------------------
all_deals = load(p("research", "ai-security-2025-deals.json"), []) \
    + load(p("research", "ai-security-2026-deals.json"), [])
all_signals = load(p("research", "ai-security-2025-signals.json"), []) \
    + load(p("research", "ai-security-2026-signals.json"), [])
GLOSSARY_SRC = load(p("research", "ai-security-glossary.json"),
                    {"meta": {}, "categories": [], "terms": []})
UPDATES_SRC = load(p("research", "ai-security-updates.json"), {"updates": []})

deals = sorted(all_deals, key=lambda d: d["date"], reverse=True)
signals = sorted(all_signals, key=lambda s: s["date"], reverse=True)

_dates = sorted([x["date"] for x in deals + signals if x.get("date")])
COVER_FROM = _dates[0][:7] if _dates else ""
COVER_TO = _dates[-1][:7] if _dates else ""
YEARS = (_dates[0][:4] + "–" + _dates[-1][:4]) if _dates else ""


# ---- 行业术语：旧 JSON（扁平 terms + cat）→ 新 UI 的 categories[].terms 结构 ----
def glossary_for_page(g):
    meta = g.get("meta") or {}
    cats = g.get("categories") or []
    terms = g.get("terms") or []
    cat_ids = [c["id"] for c in cats] + sorted(
        {t.get("cat", "other") for t in terms} - {c["id"] for c in cats})
    name = {c["id"]: c.get("name", c["id"]) for c in cats}
    hint = {c["id"]: c.get("hint", "") for c in cats}
    out = []
    for cid in cat_ids:
        group = [t for t in terms if t.get("cat", "other") == cid]
        if not group:
            continue
        out.append({
            "name": name.get(cid, cid),
            "hint": hint.get(cid, ""),
            "terms": [{
                "id": t.get("id", ""),
                "term": t.get("term", ""),
                "en": t.get("en", ""),
                "hot": bool(t.get("hot")),
                "def": t.get("plain", ""),
                "use": t.get("use", ""),
                "url": t.get("src", ""),
            } for t in group],
        })
    return {"note": meta.get("note", ""), "categories": out}


GLOSSARY_JSON = glossary_for_page(GLOSSARY_SRC)
TOTAL_TERMS = sum(len(c["terms"]) for c in GLOSSARY_JSON["categories"])


# ---- 首页「更新通知」推送日志 -------------------------------------------------
# 只存日期、一句话摘要和新增条目的 id；正文由前端按 id 从上面三份数据里查。
# 引用的 id 不存在（条目被删或写错）时告警并过滤，绝不让页面因此空白或报错。
def clean_updates(src):
    deal_ids = {d["id"] for d in deals}
    sig_ids = {s["id"] for s in signals}
    term_ids = {t.get("id") for t in (GLOSSARY_SRC.get("terms") or [])}
    valid = {"deals": deal_ids, "signals": sig_ids, "glossary": term_ids}
    label = {"deals": "投融资", "signals": "行业动态", "glossary": "行业术语"}
    out = []
    for u in (src.get("updates") or []):
        date = (u.get("date") or "").strip()
        if not date:
            print("  ! 跳过没有 date 的更新记录: %r" % (u,))
            continue
        row = {"date": date, "summary": (u.get("summary") or "").strip()}
        for key in ("deals", "signals", "glossary"):
            kept = []
            for i in (u.get(key) or []):
                if i in valid[key]:
                    kept.append(i)
                else:
                    print("  ! 更新记录 %s 引用的%s id 不存在，已过滤: %s" % (date, label[key], i))
            row[key] = kept
        out.append(row)
    out.sort(key=lambda r: r["date"], reverse=True)
    return out


UPDATES_JSON = clean_updates(UPDATES_SRC)


# ---- 模块（我的情况 / AI 分析建议），一律按版本追加，不合并旧版 ----------------
MODULES = [
    {
        "id": "me-v1", "tab": "me", "date": "2026-12-05", "version": "",
        "title": "2026-12-05 现状", "kicker": "用户口述事实 · 只写事实，不掺推断",
        "summary": "公司、两地布局、融资、三阶段路线图、现状、客户与收费、市场口径",
        "file": "research/modules/me-2026-12-05-v1.html",
    },
    {
        "id": "ai-v2", "tab": "ai", "date": "2026-12-05", "version": "",
        "title": "2026-12-05 AI 分析", "kicker": "融资拆弹 / 业务打法 / 算账与报价纪律 / 16 家强对标全景与逐家可抄动作",
        "summary": "融资拆弹、硬政策与攻防实证、算账与报价纪律、16 家强对标全景与 6 大共同点、逐家可抄动作",
        "file": "research/modules/ai-analysis-2026-12-05.html",
    },
]

MODULE_LIST_JSON = json.dumps(
    [{k: m[k] for k in ("id", "tab", "date", "version", "title", "summary")} for m in MODULES],
    ensure_ascii=False, separators=(",", ":"),
)


def esc_attr(s):
    return (str(s if s is not None else "")
            .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def module_templates():
    chunks = []
    for m in MODULES:
        body = io.open(p(m["file"]), encoding="utf-8").read()
        chunks.append(
            '<template id="tpl-%s" data-title="%s" data-subtitle="%s">\n%s</template>'
            % (esc_attr(m["id"]), esc_attr(m["title"]), esc_attr(m["kicker"]), body))
    return "\n".join(chunks)


# 每个栏目默认打开的模块 = 该栏目日期最新的那一版
def default_module_ids():
    latest = {}
    for m in MODULES:
        cur = latest.get(m["tab"])
        if cur is None or (m["date"], m["version"]) > (cur["date"], cur["version"]):
            latest[m["tab"]] = m
    return json.dumps({tab: mm["id"] for tab, mm in latest.items()},
                      ensure_ascii=False, separators=(",", ":"))


# ---- 内联图标（红盾）：单文件离线打开也能显示，不请求外部图片 -----------------
def data_uri(path):
    if not os.path.exists(path):
        print("  ! 缺图标文件，页面会显示空白位: %s" % path)
        return ""
    with open(path, "rb") as f:
        import base64
        return "data:image/webp;base64," + base64.b64encode(f.read()).decode("ascii")


SHIELD_EMBLEM_URI = data_uri(p("research", "assets", "shield-emblem.webp"))
SHIELD_CREST_URI = data_uri(p("research", "assets", "shield-crest.webp"))


# ---- 渲染 ----------------------------------------------------------------
TEMPLATE = io.open(TEMPLATE_PATH, encoding="utf-8").read()

html = (TEMPLATE
        .replace("__DEALS_JSON__", json.dumps(deals, ensure_ascii=False, separators=(",", ":")))
        .replace("__SIGNALS_JSON__", json.dumps(signals, ensure_ascii=False, separators=(",", ":")))
        .replace("__MODULES_JSON__", MODULE_LIST_JSON)
        .replace("__GLOSSARY_JSON__", json.dumps(GLOSSARY_JSON, ensure_ascii=False, separators=(",", ":")))
        .replace("__UPDATES_JSON__", json.dumps({"updates": UPDATES_JSON}, ensure_ascii=False, separators=(",", ":")))
        .replace("__MODULE_TEMPLATES__", module_templates())
        .replace("__SHIELD_EMBLEM__", SHIELD_EMBLEM_URI)
        .replace("__SHIELD_CREST__", SHIELD_CREST_URI)
        .replace("__DEFAULT_MODULES__", default_module_ids())
        .replace("__YEARS__", YEARS))

left = [t for t in ("__DEALS_JSON__", "__SIGNALS_JSON__", "__MODULES_JSON__",
                    "__GLOSSARY_JSON__", "__UPDATES_JSON__", "__MODULE_TEMPLATES__",
                    "__SHIELD_EMBLEM__", "__SHIELD_CREST__",
                    "__DEFAULT_MODULES__", "__YEARS__") if t in html]
if left:
    raise SystemExit("未替换的占位符: %s" % ", ".join(left))

out_path = sys.argv[1] if len(sys.argv) > 1 else p("research", "ai-security-2026.html")
with io.open(out_path, "w", encoding="utf-8") as f:
    f.write(html)

print("written:", out_path, "| html bytes:", len(html.encode("utf-8")),
      "| deals:", len(deals), "| signals:", len(signals),
      "| terms:", TOTAL_TERMS, "| modules:", len(MODULES),
      "| updates:", len(UPDATES_JSON),
      "| cover:", COVER_FROM, "→", COVER_TO, "| years:", YEARS)
