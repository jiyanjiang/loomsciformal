#!/usr/bin/env python3
"""Build the public LoomSci Formal preview and agent data mirror.

This script is intentionally self-contained:

* it reads the generated English data in ``data/en``;
* it writes a static site suitable for ``www.loomsci.com/formal/``;
* it copies ``data/en`` and ``llms.txt`` byte-for-byte for agents;
* it does not copy Lean build caches or Python sources.

The preview uses English canonical chapter bodies with Chinese navigation,
status labels, and reading guidance. It is **not** the C1 Chinese edition.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import tarfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "en"
CSS_SOURCE = ROOT / "site" / "formal.css"

SITE_VERSION = "v0.2c"
MAIN_CSS = "https://www.loomsci.com/assets/css/main.css?v=20261211-formal-1"
AXIOMS = ("propext", "Classical.choice", "Quot.sound")

NAV = """
<nav class="nav">
  <div class="nav-inner">
    <a class="nav-brand" href="/">
      <img class="nav-logo" src="/nav-logo.png" alt="" width="24" height="24">
      <span class="nav-name">LoomSci</span>
    </a>
    <div class="nav-links-desktop">
      <a class="nav-link" href="/cats/quantum_physics/">Quantum</a>
      <a class="nav-link" href="/cats/artificial_intelligence/">AI</a>
      <a class="nav-link" href="/cats/bioscience/">Bioscience</a>
      <a class="nav-link" href="/cats/cosmos/">Cosmos</a>
      <a class="nav-link" href="/cats/mathematics/">Math</a>
      <a class="nav-link" href="/cats/matter_science/">Matter</a>
      <a class="nav-link" href="/cats/people/">People</a>
      <a class="nav-link" href="/cats/other_sciences/">Other</a>
      <a class="nav-link nav-product" href="https://bob.loomsci.com/?lang=en&utm_source=loomsci&utm_medium=home_nav">LoomReport</a>
      <div class="nav-dropdown">
        <button class="nav-dropdown-toggle">About</button>
        <div class="nav-dropdown-menu">
          <a class="nav-dropdown-item" href="/about.html">About</a>
          <a class="nav-dropdown-item" href="/policy.html">Policy</a>
          <a class="nav-dropdown-item" href="https://forms.gle/xaSQNF54MnnNSsvq8" target="_blank" rel="noopener">FeedBack</a>
        </div>
      </div>
      <a class="nav-rss" href="/latest.rss" title="RSS Feed">📡</a>
    </div>
    <button class="nav-hamburger" aria-label="Menu"><span></span><span></span><span></span></button>
  </div>
  <div class="nav-drawer">
    <div class="nav-drawer-overlay"></div>
    <div class="nav-drawer-content">
      <div class="nav-drawer-header">
        <a class="nav-brand" href="/"><img class="nav-logo" src="/nav-logo.png" alt="" width="24" height="24"><span class="nav-name">LoomSci</span></a>
        <button class="nav-drawer-close" aria-label="Close">✕</button>
      </div>
      <div class="nav-drawer-links">
        <a class="nav-drawer-link" href="/cats/quantum_physics/">Quantum</a>
        <a class="nav-drawer-link" href="/cats/artificial_intelligence/">AI</a>
        <a class="nav-drawer-link" href="/cats/bioscience/">Bioscience</a>
        <a class="nav-drawer-link" href="/cats/cosmos/">Cosmos</a>
        <a class="nav-drawer-link" href="/cats/mathematics/">Math</a>
        <a class="nav-drawer-link" href="/cats/matter_science/">Matter</a>
        <a class="nav-drawer-link" href="/cats/people/">People</a>
        <a class="nav-drawer-link" href="/cats/other_sciences/">Other</a>
        <a class="nav-drawer-link nav-drawer-product" href="https://bob.loomsci.com/?lang=en&utm_source=loomsci&utm_medium=home_drawer">LoomReport →</a>
        <div class="nav-drawer-collapsible">
          <button class="nav-drawer-collapsible-toggle">About <span>›</span></button>
          <div class="nav-drawer-collapsible-content">
            <a class="nav-drawer-link nav-drawer-sublink" href="/about.html">About</a>
            <a class="nav-drawer-link nav-drawer-sublink" href="/policy.html">Policy</a>
            <a class="nav-drawer-link nav-drawer-sublink" href="https://forms.gle/xaSQNF54MnnNSsvq8" target="_blank" rel="noopener">FeedBack</a>
          </div>
        </div>
        <a class="nav-drawer-link" href="/latest.rss">📡 RSS Feed</a>
      </div>
    </div>
  </div>
</nav>
"""

FOOTER = """
<footer class="footer">
  <div class="footer-inner">
    <div class="footer-left">
      <span class="footer-copy">© 2026 LoomSci</span>
      <span class="footer-sep">·</span>
      <span class="footer-tagline">Understanding science in the age of AI</span>
    </div>
    <div class="footer-right">
      <a class="footer-link" href="https://bob.loomsci.com/?lang=en&utm_source=loomsci&utm_medium=home_footer">LoomReport</a>
      <a class="footer-link" href="/about.html">About</a>
      <a class="footer-link" href="/policy.html">Policy</a>
      <a class="footer-link" href="https://forms.gle/xaSQNF54MnnNSsvq8" target="_blank" rel="noopener">FeedBack</a>
      <a class="footer-link" href="/latest.rss">RSS</a>
    </div>
  </div>
</footer>
"""

DRAWER_SCRIPT = """
<script>
(function(){
  var h=document.querySelector('.nav-hamburger'),d=document.querySelector('.nav-drawer');
  if(!h||!d)return;
  var o=d.querySelector('.nav-drawer-overlay'),c=d.querySelector('.nav-drawer-close'),
      ct=d.querySelector('.nav-drawer-collapsible-toggle'),
      cc=d.querySelector('.nav-drawer-collapsible');
  function open(){d.classList.add('open');h.classList.add('active');document.body.classList.add('drawer-open');}
  function close(){d.classList.remove('open');h.classList.remove('active');document.body.classList.remove('drawer-open');}
  h.onclick=function(){d.classList.contains('open')?close():open();};
  if(o)o.onclick=close;
  if(c)c.onclick=close;
  d.querySelector('.nav-drawer-links').onclick=function(e){if(e.target.tagName==='A')close();};
  if(ct&&cc)ct.onclick=function(){cc.classList.toggle('open');};
  document.onkeydown=function(e){if(e.key==='Escape')close();};
  window.matchMedia('(min-width:769px)').onchange=function(e){if(e.matches)close();};
})();
</script>
"""

CHAPTER_INTROS = {
    "cm-spin": (
        "本章从二维复希尔伯特空间出发，写出自旋-1/2 的矩阵表示、"
        "对易关系、S² 与 Sz 的谱，以及两自旋的单态/三重态。"
        "所有定义和定理都有对应的 Lean 声明。"
    ),
    "cm-heisenberg-dimer": (
        "本章把两自旋扇区接上 Heisenberg 交换项 H = J S₁·S₂，"
        "得到单态与三重态能量和自旋能隙。它也是当前第一条 typed 组合边。"
    ),
}

STATUS_LABELS = {
    "proved": "已证明",
    "statement_review": "陈述审阅中",
    "proof_open": "证明开放",
    "unstated": "未陈述",
    "passed": "已通过",
    "pending": "待完成",
    "flagged": "已标记",
    "reviewed": "已审阅",
    "not_run": "未运行",
    "not_applicable": "不适用",
    "open": "开放",
    "partial": "部分支持",
    "supported": "有支持",
    "confirmed": "已确认",
    "none": "无",
    "candidate": "候选",
    "typed": "已定型",
    "verified": "已验证",
    "active": "活跃",
    "source": "源内容",
}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_data() -> dict[str, Any]:
    index = load_json(DATA / "index.json")
    theorems = load_json(DATA / "theorems.json")
    mechanisms = load_json(DATA / "mechanisms.json")
    chapters: dict[str, dict[str, Any]] = {}
    for path in sorted((DATA / "condensed-matter").glob("*.json")):
        chapter = load_json(path)
        chapters[chapter["chapter_id"]] = chapter
    mechanism_by_id = {m["mechanism_id"]: m for m in mechanisms["mechanisms"]}
    law_by_id = {
        law["id"]: (mechanism, law)
        for mechanism in mechanisms["mechanisms"]
        for law in mechanism.get("laws", [])
    }
    return {
        "index": index,
        "theorems": theorems,
        "mechanisms": mechanisms,
        "chapters": chapters,
        "mechanism_by_id": mechanism_by_id,
        "law_by_id": law_by_id,
    }


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)]+)\)",
        r'<a href="\2" target="_blank" rel="noopener">\1</a>',
        text,
    )
    return text


def render_markdown(text: str) -> str:
    if not text:
        return ""
    lines = text.splitlines()
    out: list[str] = []
    paragraph: list[str] = []
    list_type: str | None = None
    list_items: list[str] = []

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph = []

    def flush_list() -> None:
        nonlocal list_type, list_items
        if list_type and list_items:
            tag = list_type
            out.append(f"<{tag}>")
            out.extend(f"<li>{inline(item)}</li>" for item in list_items)
            out.append(f"</{tag}>")
        list_type = None
        list_items = []

    in_code = False
    code_lines: list[str] = []
    for raw in lines:
        stripped = raw.strip()
        if stripped.startswith("```"):
            flush_paragraph()
            flush_list()
            if not in_code:
                in_code = True
                code_lines = []
            else:
                out.append(
                    "<pre><code>"
                    + html.escape("\n".join(code_lines))
                    + "</code></pre>"
                )
                in_code = False
            continue
        if in_code:
            code_lines.append(raw)
            continue
        if not stripped:
            flush_paragraph()
            flush_list()
            continue
        if stripped.startswith("### "):
            flush_paragraph()
            flush_list()
            out.append(f"<h3>{inline(stripped[4:])}</h3>")
            continue
        if stripped.startswith("## "):
            flush_paragraph()
            flush_list()
            out.append(f"<h2>{inline(stripped[3:])}</h2>")
            continue
        if stripped.startswith("- "):
            flush_paragraph()
            if list_type != "ul":
                flush_list()
                list_type = "ul"
            list_items.append(stripped[2:])
            continue
        numbered = re.match(r"^\d+\.\s+(.*)$", stripped)
        if numbered:
            flush_paragraph()
            if list_type != "ol":
                flush_list()
                list_type = "ol"
            list_items.append(numbered.group(1))
            continue
        if stripped.startswith("> "):
            flush_paragraph()
            flush_list()
            out.append(f"<blockquote>{inline(stripped[2:])}</blockquote>")
            continue
        if stripped == "---":
            flush_paragraph()
            flush_list()
            out.append("<hr>")
            continue
        flush_list()
        paragraph.append(stripped)
    flush_paragraph()
    flush_list()
    return "\n".join(out)


def pill(value: str | None, kind: str | None = None) -> str:
    if not value:
        return ""
    cls = kind or {
        "proved": "good",
        "passed": "good",
        "reviewed": "good",
        "typed": "good",
        "verified": "good",
        "supported": "good",
        "confirmed": "good",
        "pending": "warn",
        "statement_review": "warn",
        "open": "warn",
        "partial": "warn",
        "candidate": "warn",
        "not_run": "neutral",
        "proof_open": "bad",
        "flagged": "bad",
    }.get(value, "neutral")
    label = STATUS_LABELS.get(value, value)
    return f'<span class="formal-pill {cls}">{html.escape(label)}</span>'


def page_shell(title: str, description: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)} · LoomSci Formal</title>
<meta name="description" content="{html.escape(description)}">
<link rel="stylesheet" href="{MAIN_CSS}">
<link rel="stylesheet" href="/formal/formal.css">
</head>
<body class="formal-site">
{NAV}
{body}
{FOOTER}
{DRAWER_SCRIPT}
</body>
</html>
"""


def page_header(kicker: str, title: str, lead: str, meta: list[str] | None = None) -> str:
    meta_html = "".join(f"<span>{html.escape(item)}</span>" for item in (meta or []))
    return f"""
<header class="formal-header">
  <div class="formal-kicker">{html.escape(kicker)}</div>
  <h1>{html.escape(title)}</h1>
  <p class="formal-lead">{html.escape(lead)}</p>
  <div class="formal-meta">{meta_html}</div>
</header>
"""


def stats_html(data: dict[str, Any]) -> str:
    chapters = data["chapters"]
    theorems = data["theorems"]["theorems"]
    laws = [law for m in data["mechanisms"]["mechanisms"] for law in m.get("laws", [])]
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    proved = sum(1 for theorem in theorems if theorem.get("formal_status") == "proved")
    edges = sum(len(m.get("composition_edges", [])) for m in data["mechanisms"]["mechanisms"])
    review_pending = sum(
        1 for m in data["mechanisms"]["mechanisms"] if m.get("source_review_status") == "pending"
    )
    return f"""
<section class="formal-stats" aria-label="当前规模">
  <div><b>{len(chapters)}</b><span>chapters</span></div>
  <div><b>{len(theorems)}</b><span>theorem IDs</span></div>
  <div><b>{len(declarations)}</b><span>Lean declarations</span></div>
  <div><b>{proved}</b><span>proved</span></div>
  <div><b>{len(AXIOMS)}</b><span>allowed axioms</span></div>
  <div><b>{edges}</b><span>typed edges</span></div>
</section>
<div class="formal-note">
  <strong>预览版。</strong> 中文用于导航、状态和阅读提示；章节正文暂时保留英文 canonical。
  这不是完整的 C1 中文版，也不是 E1 英文人类版。
  <span class="formal-inline-status">{review_pending} 个机制仍待 source review。</span>
</div>
"""


def chapter_card(chapter: dict[str, Any], data: dict[str, Any]) -> str:
    mechanism = data["mechanism_by_id"].get(chapter["chapter_id"], {})
    laws = mechanism.get("laws", [])
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    return f"""
<a class="formal-chapter-card" href="/formal/condensed-matter/{chapter['slug']}/">
  <div class="formal-card-top"><span>CHAPTER {int(chapter.get('order', 0)):02d}</span><span>{html.escape(chapter.get('part_title', ''))}</span></div>
  <h3>{html.escape(chapter['title'])}</h3>
  <p>{html.escape(chapter.get('subtitle', ''))}</p>
  <div class="formal-card-stats">
    <span>{len(chapter.get('theorems', []))} theorem IDs</span>
    <span>{len(declarations)} Lean declarations</span>
    <span>{chapter.get('reading_minutes', '—')} min</span>
  </div>
</a>
"""


def render_home(data: dict[str, Any]) -> str:
    index = data["index"]
    chapters = [data["chapters"][c["chapter_id"]] for c in index["chapters"]]
    cards = "".join(chapter_card(chapter, data) for chapter in chapters)
    body = f"""
{page_header(
    "LOOMSCI · FORMAL",
    "凝聚态与磁学形式化讲义",
    "从自旋代数开始，一本可以运行、可以检查的凝聚态讲义。这里展示当前已经形式化的定义、定理、机制卡和 Lean 对应关系。",
    ["E0 human preview", f"content {index['updated_at']}", f"site {SITE_VERSION}"],
)}
<main class="formal-main">
  {stats_html(data)}
  <section class="formal-section">
    <div class="formal-section-head"><h2>阅读路径</h2><span>Spin → Heisenberg dimer</span></div>
    <div class="formal-chapter-grid">{cards}</div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>当前证明了什么</h2>
      <p>9 个 theorem ID 全部为 <code>proved</code>，陈述映射审计为 <code>passed</code>；Lean 声明只依赖三条标准公理。</p>
      <p class="formal-small">这不等于物理陈述已经被文献确认，也不等于数值/实验证据已经成立。</p>
      <p><a class="formal-button" href="/formal/status/">查看形式化状态总览 →</a></p>
    </div>
    <div class="formal-edge-card">
      <div class="formal-kicker">TYPED COMPOSITION</div>
      <div class="formal-edge-line"><a href="/formal/mechanisms/cm-spin/">cm-spin</a><span>→</span><a href="/formal/mechanisms/cm-heisenberg-dimer/">cm-heisenberg-dimer</a></div>
      <p>两自旋状态空间和 singlet/triplet 基是 dimer 交换项的输入接口。</p>
    </div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Agent 入口</h2><span>machine-readable</span></div>
    <div class="formal-agent-grid">
      <a href="/formal/llms.txt"><b>llms.txt</b><span>导航与入口</span></a>
      <a href="/formal/data/en/index.json"><b>index.json</b><span>章节索引</span></a>
      <a href="/formal/data/en/theorems.json"><b>theorems.json</b><span>9 个 theorem</span></a>
      <a href="/formal/data/en/mechanisms.json"><b>mechanisms.json</b><span>定律与 Lean 映射</span></a>
    </div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>这一版还包括</h2>
      <ul class="formal-list">
        <li>章节页：定义、定理、证明思路、习题与形式化说明；</li>
        <li>状态页：逐条查看 theorem → Lean declaration 映射；</li>
        <li>机制页：对象、参数、定律、组合边；</li>
        <li>参考页：状态语义与阅读边界。</li>
      </ul>
    </div>
    <div class="formal-callout">
      <b>下一阶段</b>
      <p>当前是 E0 agent 数据 + 人类预览。下一步是 C1 中文人类版，或继续形式化 <code>cm-three-spin-heisenberg</code>。</p>
      <p><a href="/formal/reference/">先看状态语义 →</a></p>
    </div>
  </section>
</main>
"""
    return page_shell(
        "凝聚态与磁学形式化讲义",
        "LoomSci Formal 的人类预览与 agent 数据入口。",
        body,
    )


def render_definition(definition: dict[str, Any]) -> str:
    lean_target = definition.get("lean_target") or ""
    return f"""
<article class="formal-def" id="{html.escape(definition['id'])}">
  <div class="formal-card-top"><span>DEFINITION</span><code>{html.escape(definition['id'])}</code></div>
  <div class="formal-prose">{render_markdown(definition.get('body_markdown', ''))}</div>
  <div class="formal-card-foot">Lean file: <code>{html.escape(lean_target)}</code></div>
</article>
"""


def render_theorem(theorem: dict[str, Any], data: dict[str, Any]) -> str:
    mechanism, law = data["law_by_id"].get(theorem["id"], ({}, {}))
    declarations = law.get("lean_declarations", []) if law else []
    decl_html = "".join(
        f"<code>LoomSciPhys.{html.escape(name.split('.')[-1])}</code>" for name in declarations
    )
    assumptions = theorem.get("assumptions") or []
    assumption_html = "".join(f"<li>{inline(item)}</li>" for item in assumptions)
    source_review = mechanism.get("source_review_status", "pending")
    return f"""
<article class="formal-theorem" id="{html.escape(theorem['id'])}">
  <div class="formal-card-top">
    <span>THEOREM</span>
    <code>{html.escape(theorem['id'])}</code>
  </div>
  <div class="formal-pills">
    {pill(theorem.get('formal_status'))}
    {pill(theorem.get('statement_audit'))}
    {pill(source_review)}
  </div>
  <div class="formal-prose">{render_markdown(theorem.get('statement_markdown', ''))}</div>
  <div class="formal-card-foot">
    <div><b>Lean</b> {decl_html or '<span class="formal-muted">未映射</span>'}</div>
    <div><b>File</b> <code>{html.escape(theorem.get('lean_file', ''))}</code></div>
  </div>
  <details class="formal-details"><summary>假设与边界</summary><ul>{assumption_html}</ul></details>
</article>
"""


def render_exercises(chapter: dict[str, Any]) -> str:
    answers = {a["for"]: a for a in chapter.get("answers", [])}
    cards = []
    for exercise in chapter.get("exercises", []):
        answer = answers.get(exercise["id"])
        answer_html = (
            f'<details class="formal-details"><summary>参考答案</summary>'
            f'<div class="formal-prose">{render_markdown(answer.get("body_markdown", ""))}</div></details>'
            if answer
            else ""
        )
        cards.append(
            f'<article class="formal-exercise" id="{html.escape(exercise["id"])}">'
            f'<div class="formal-card-top"><span>EXERCISE</span><code>{html.escape(exercise["id"])}</code></div>'
            f'<div class="formal-prose">{render_markdown(exercise.get("body_markdown", ""))}</div>'
            f"{answer_html}</article>"
        )
    return "".join(cards)


def render_chapter(chapter: dict[str, Any], data: dict[str, Any]) -> str:
    mechanism = data["mechanism_by_id"].get(chapter["chapter_id"], {})
    parts: list[str] = []
    for section in chapter.get("sections", []):
        heading = section.get("heading") or section["id"]
        body = section.get("body_markdown") or ""
        if heading == "Definitions":
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                + "".join(render_definition(d) for d in chapter.get("definitions", []))
                + "</section>"
            )
        elif heading == "Theorems":
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                + "".join(render_theorem(t, data) for t in chapter.get("theorems", []))
                + "</section>"
            )
        elif heading == "Exercises":
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                + render_exercises(chapter)
                + "</section>"
            )
        elif heading == "Answers":
            continue
        elif body:
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                f'<div class="formal-prose">{render_markdown(body)}</div>'
                "</section>"
            )

    laws = mechanism.get("laws", [])
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    intro = CHAPTER_INTROS.get(chapter["chapter_id"], chapter.get("subtitle", ""))
    body = f"""
{page_header(
    f"CHAPTER {int(chapter.get('order', 0)):02d} · {chapter.get('part_title', '')}",
    chapter["title"],
    intro,
    [chapter.get("subtitle", ""), f"{len(chapter.get('theorems', []))} theorem IDs", f"{len(declarations)} Lean declarations"],
)}
<main class="formal-main formal-article">
  <div class="formal-article-actions">
    <a href="/formal/condensed-matter/">← 章节列表</a>
    <a href="/formal/status/">形式化状态 →</a>
    <a href="/formal/data/en/condensed-matter/{html.escape(chapter['slug'])}.json">agent JSON</a>
  </div>
  <div class="formal-callout formal-callout-top">
    <b>阅读提示</b>
    <p>本章正文为英文 canonical；中文用于页面导航、状态和教学提示。形式化状态以 Lean 声明为准。</p>
  </div>
  {''.join(parts)}
  <section class="formal-section">
    <div class="formal-section-head"><h2>继续</h2><span>composition</span></div>
    <p><a href="/formal/mechanisms/{html.escape(chapter['chapter_id'])}/">查看本章机制卡：对象、定律、Lean 映射与组合边 →</a></p>
  </section>
</main>
"""
    return page_shell(chapter["title"], chapter.get("subtitle", ""), body)


def render_chapter_index(data: dict[str, Any]) -> str:
    index = data["index"]
    cards = "".join(
        chapter_card(data["chapters"][item["chapter_id"]], data) for item in index["chapters"]
    )
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · CHAPTERS",
    "章节目录",
    "当前只包含自旋代数与 Heisenberg dimer 两章。后续章节先完成形式化状态审计，再进入公开预览。",
    ["2 chapters", "finite-dimensional", "Lean 4.12.0"],
)}
<main class="formal-main">
  <div class="formal-chapter-grid">{cards}</div>
  <section class="formal-section">
    <a class="formal-button" href="/formal/">← 返回 Formal 首页</a>
  </section>
</main>
"""
    return page_shell("章节目录", "LoomSci Formal 章节目录。", body)


def render_mech_index(data: dict[str, Any]) -> str:
    cards = []
    for mechanism in data["mechanisms"]["mechanisms"]:
        laws = mechanism.get("laws", [])
        declarations = {name for law in laws for name in law.get("lean_declarations", [])}
        cards.append(
            f'<a class="formal-chapter-card" href="/formal/mechanisms/{html.escape(mechanism["mechanism_id"])}/">'
            f'<div class="formal-card-top"><span>MECHANISM</span><span>{pill(mechanism.get("composition_status"))}</span></div>'
            f'<h3>{html.escape(mechanism["mechanism_id"])}</h3>'
            f'<p>{html.escape(mechanism.get("title", ""))}</p>'
            f'<div class="formal-card-stats"><span>{len(laws)} laws</span><span>{len(declarations)} Lean declarations</span></div>'
            f"</a>"
        )
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · MECHANISMS",
    "机制卡",
    "机制卡把对象、参数、条件、定律和 Lean 声明连在一起。它们不是新闻摘要，而是可审计的形式化接口。",
    [f"{len(data['mechanisms']['mechanisms'])} mechanisms", "typed objects", "Lean mapping"],
)}
<main class="formal-main">
  <div class="formal-chapter-grid">{''.join(cards)}</div>
</main>
"""
    return page_shell("机制卡", "LoomSci Formal 机制卡。", body)


def render_mechanism(mechanism: dict[str, Any], data: dict[str, Any]) -> str:
    chapter = data["chapters"].get(mechanism["mechanism_id"], {})
    chapter_slug = chapter.get("slug", mechanism["mechanism_id"])
    objects = mechanism.get("objects", [])
    laws = mechanism.get("laws", [])
    edges = mechanism.get("composition_edges", [])
    object_rows = "".join(
        f"<tr><td><code>{html.escape(obj['id'])}</code></td>"
        f"<td>{html.escape(obj.get('domain', ''))}</td>"
        f"<td>{'<br>'.join(f'<code>{html.escape(k)}</code>: {html.escape(str(v))}' for k, v in (obj.get('fields') or {}).items())}</td></tr>"
        for obj in objects
    )
    condition_html = "".join(f"<li>{inline(str(item))}</li>" for item in mechanism.get("conditions", []))
    law_cards = "".join(
        f'<article class="formal-theorem" id="{html.escape(law["id"])}">'
        f'<div class="formal-card-top"><span>LAW</span><code>{html.escape(law["id"])}</code></div>'
        f'<div class="formal-pills">{pill(law.get("formal_status"))}{pill(law.get("statement_audit"))}</div>'
        f'<div class="formal-prose">{render_markdown(law.get("statement_markdown", ""))}</div>'
        f'<div class="formal-card-foot"><div><b>Lean</b> '
        + " ".join(f"<code>LoomSciPhys.{html.escape(name.split('.')[-1])}</code>" for name in law.get("lean_declarations", []))
        + f'</div><div><b>File</b> <code>{html.escape(law.get("lean_file", ""))}</code></div></div>'
        f'<details class="formal-details"><summary>假设与依赖</summary><ul>'
        + "".join(f"<li>{inline(item)}</li>" for item in law.get("assumptions", []))
        + "</ul></details></article>"
        for law in laws
    )
    edge_html = ""
    if edges:
        edge_html = "".join(
            f'<div class="formal-edge-card"><div class="formal-kicker">COMPOSITION EDGE</div>'
            f'<div class="formal-edge-line"><span>{html.escape(mechanism["mechanism_id"])}</span><span>→</span>'
            f'<a href="/formal/mechanisms/{html.escape(edge["to"])}/">{html.escape(edge["to"])}</a></div>'
            f'<p>{html.escape(edge.get("note", ""))}</p><div>{pill(edge.get("status"))}</div></div>'
            for edge in edges
        )
    else:
        edge_html = '<p class="formal-muted">本机制卡没有 outgoing composition edge。</p>'
    body = f"""
{page_header(
    f"MECHANISM · {mechanism['mechanism_id']}",
    mechanism.get("title", mechanism["mechanism_id"]),
    "对象、参数、条件、定律和 Lean 声明共同构成一个可检查的机制接口。",
    [mechanism.get("representation", ""), f"{len(laws)} laws", f"{len(objects)} objects"],
)}
<main class="formal-main formal-article">
  <div class="formal-article-actions">
    <a href="/formal/mechanisms/">← 机制卡列表</a>
    <a href="/formal/condensed-matter/{html.escape(chapter_slug)}/">章节页 →</a>
    <a href="/formal/data/en/mechanisms/{html.escape(mechanism['mechanism_id'])}.json">agent JSON</a>
  </div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>状态</h2><span>separate axes</span></div>
    <div class="formal-pills">
      {pill(mechanism.get('source_review_status'))}
      {pill(mechanism.get('numerical_status'))}
      {pill(mechanism.get('composition_status'))}
      {pill(mechanism.get('evidence_status'))}
    </div>
  </section>
  <section class="formal-section">
    <h2>Objects</h2>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>id</th><th>domain</th><th>fields</th></tr></thead><tbody>{object_rows}</tbody></table></div>
  </section>
  <section class="formal-section"><h2>Conditions</h2><ul class="formal-list">{condition_html}</ul></section>
  <section class="formal-section"><h2>Laws</h2>{law_cards}</section>
  <section class="formal-section"><h2>Composition</h2>{edge_html}</section>
  <section class="formal-section">
    <h2>Parameters</h2>
    <pre class="formal-json">{html.escape(json.dumps(mechanism.get('params', {}), ensure_ascii=False, indent=2))}</pre>
  </section>
</main>
"""
    return page_shell(mechanism["mechanism_id"], "LoomSci Formal mechanism card.", body)


def render_status(data: dict[str, Any]) -> str:
    rows = []
    for theorem in data["theorems"]["theorems"]:
        mechanism, law = data["law_by_id"].get(theorem["id"], ({}, {}))
        declarations = law.get("lean_declarations", []) if law else []
        decl_html = "<br>".join(
            f"<code>LoomSciPhys.{html.escape(name.split('.')[-1])}</code>" for name in declarations
        )
        rows.append(
            f"<tr><td><code>{html.escape(theorem['id'])}</code></td>"
            f"<td>{html.escape(theorem['chapter_id'])}</td>"
            f"<td>{pill(theorem.get('formal_status'))}</td>"
            f"<td>{pill(theorem.get('statement_audit'))}</td>"
            f"<td>{pill(mechanism.get('source_review_status'))}</td>"
            f"<td>{decl_html}</td></tr>"
        )
    mechanism_rows = "".join(
        f"<tr><td><code>{html.escape(m['mechanism_id'])}</code></td>"
        f"<td>{pill(m.get('source_review_status'))}</td>"
        f"<td>{pill(m.get('numerical_status'))}</td>"
        f"<td>{pill(m.get('composition_status'))}</td>"
        f"<td>{pill(m.get('evidence_status'))}</td></tr>"
        for m in data["mechanisms"]["mechanisms"]
    )
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · STATUS",
    "形式化状态总览",
    "把形式证明、陈述审计、来源审阅、数值状态和物理证据分开看。Lean 通过只改变 formal_status。",
    [f"built {data['index']['updated_at']}", "9 theorem IDs", "22 Lean declarations"],
)}
<main class="formal-main">
  <div class="formal-callout formal-callout-top">
    <b>关键区别</b>
    <p><code>proved</code> 表示 Lean kernel 接受了形式陈述；<code>statement_audit: passed</code> 表示形式陈述与英文陈述的映射已审计；<code>source_review_status: pending</code> 表示文献来源审阅尚未完成；<code>evidence_status: open</code> 表示物理证据仍未确认。</p>
  </div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Theorem → Lean</h2><span>axiom audit passed</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>theorem</th><th>chapter</th><th>formal</th><th>audit</th><th>source review</th><th>Lean declaration</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>机制状态</h2><span>separate axes</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>mechanism</th><th>source review</th><th>numerical</th><th>composition</th><th>evidence</th></tr></thead><tbody>{mechanism_rows}</tbody></table></div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>公理审计</h2>
      <p>所有映射声明只依赖：</p>
      <pre class="formal-json">{html.escape('\n'.join(AXIOMS))}</pre>
      <p>未发现 <code>sorryAx</code>、<code>admit</code> 或 <code>native_decide</code>。</p>
    </div>
    <div class="formal-callout">
      <b>下一步</b>
      <p>来源审阅仍是 release blocker。下一章的形式化可以继续，但公开人类版 C1 之前必须完成来源审阅和人工签字。</p>
    </div>
  </section>
</main>
"""
    return page_shell("形式化状态总览", "LoomSci Formal 形式化状态和审计结果。", body)


def render_reference(data: dict[str, Any]) -> str:
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · REFERENCE",
    "状态与阅读说明",
    "这些标签是分开的，不能互相替代。形式化证明、物理确认和文献审阅是三件事。",
    ["status semantics", "reading boundary", "agent data"],
)}
<main class="formal-main formal-article">
  <section class="formal-section">
    <h2>formal_status</h2>
    <div class="formal-table-wrap"><table class="formal-table"><tbody>
      <tr><td><code>unstated</code></td><td>还没有形式陈述。</td></tr>
      <tr><td><code>statement_review</code></td><td>陈述已写，正在审计。</td></tr>
      <tr><td><code>proof_open</code></td><td>陈述已写，证明仍未完成。</td></tr>
      <tr><td><code>proved</code></td><td>Lean kernel 接受了当前形式陈述。</td></tr>
    </tbody></table></div>
    <h2>statement_audit</h2>
    <p><code>passed</code> 只表示英文陈述与 Lean 声明的映射审计通过，不表示来源审阅或物理确认。</p>
    <h2>source_review_status</h2>
    <p><code>pending</code> / <code>reviewed</code> / <code>flagged</code> 是文献来源审阅，当前两个机制仍为 pending。</p>
    <h2>evidence_status</h2>
    <p><code>open</code> / <code>partial</code> / <code>supported</code> / <code>confirmed</code> 表示物理证据状态；当前全部为 open。</p>
    <h2>一句话</h2>
    <div class="formal-callout"><b>proved ≠ confirmed.</b> 形式化通过只说明模型内陈述成立；它不自动说明模型适用于世界。</div>
  </section>
</main>
"""
    return page_shell("状态与阅读说明", "LoomSci Formal 状态语义。", body)


def write_page(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def copy_agent_data(out: Path) -> None:
    target = out / "data" / "en"
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(DATA, target)
    shutil.copy2(ROOT / "llms.txt", out / "llms.txt")


def build_artifact(out: Path) -> Path:
    artifacts = out / "artifacts"
    artifacts.mkdir(parents=True, exist_ok=True)
    archive = artifacts / f"loomsciformal-lean-{SITE_VERSION}.tar.gz"
    files = [
        "lean/lean-toolchain",
        "lean/lakefile.lean",
        "lean/lake-manifest.json",
        "lean/LoomSciPhys.lean",
        "lean/LoomSciPhys/Spin.lean",
        "lean/LoomSciPhys/HeisenbergDimer.lean",
        "README.md",
        "docs/STATEMENT_AUDIT_2026-12-10.md",
    ]
    with tarfile.open(archive, "w:gz") as tar:
        for rel in files:
            path = ROOT / rel
            if path.exists():
                tar.add(path, arcname=rel)
    (artifacts / "README.md").write_text(
        f"""# LoomSci Formal Lean artifact

Version: `{SITE_VERSION}`

This archive contains the Lean source needed to inspect the current formal
statements and proofs. It does not contain the Mathlib cache or `.lake`
artifacts.

Build from the archive root:

```bash
cd lean
lake build
```

Axiom audit target:

```text
propext
Classical.choice
Quot.sound
```
""",
        encoding="utf-8",
    )
    return archive


def build_info(data: dict[str, Any], artifact: Path | None) -> dict[str, Any]:
    laws = [law for m in data["mechanisms"]["mechanisms"] for law in m.get("laws", [])]
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    return {
        "site": "LoomSci Formal",
        "stage": "E0 human preview",
        "version": SITE_VERSION,
        "content_updated_at": data["index"]["updated_at"],
        "chapters": len(data["chapters"]),
        "theorems": len(data["theorems"]["theorems"]),
        "lean_declarations": len(declarations),
        "axioms": list(AXIOMS),
        "source_review_status": "pending",
        "artifact": artifact.name if artifact else None,
    }


def build(out: Path) -> None:
    data = load_data()
    out.mkdir(parents=True, exist_ok=True)
    css = CSS_SOURCE.read_text(encoding="utf-8")
    (out / "formal.css").write_text(css, encoding="utf-8")

    write_page(out / "index.html", render_home(data))
    write_page(out / "condensed-matter" / "index.html", render_chapter_index(data))
    for chapter in data["chapters"].values():
        write_page(
            out / "condensed-matter" / chapter["slug"] / "index.html",
            render_chapter(chapter, data),
        )
    write_page(out / "mechanisms" / "index.html", render_mech_index(data))
    for mechanism in data["mechanisms"]["mechanisms"]:
        write_page(
            out / "mechanisms" / mechanism["mechanism_id"] / "index.html",
            render_mechanism(mechanism, data),
        )
    write_page(out / "status" / "index.html", render_status(data))
    write_page(out / "reference" / "index.html", render_reference(data))

    copy_agent_data(out)
    artifact = build_artifact(out)
    (out / "build-info.json").write_text(
        json.dumps(build_info(data, artifact), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"built {out}")
    print(f"chapters: {len(data['chapters'])}")
    print(f"theorems: {len(data['theorems']['theorems'])}")
    print(f"artifact: {artifact}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "dist" / "formal",
        help="output directory (default: dist/formal)",
    )
    args = parser.parse_args()
    build(args.out.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
