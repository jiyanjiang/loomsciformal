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
from urllib.parse import urlencode
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "en"
LIBRARY = DATA / "library"
ZH = ROOT / "content" / "zh"
ZH_NUMERICS = ZH / "numerics"
ZH_PART = ZH / "part-1"
BOOK = ROOT / "content" / "en" / "book"
CSS_SOURCE = ROOT / "site" / "formal.css"

SITE_VERSION = "v0.49.0"
KNOWLEDGE_CARDS_PER_PAGE = 30
HOME_KNOWLEDGE_FEED_LIMIT = 6
RELEASE_BASE = f"https://github.com/jiyanjiang/loomsciformal/releases/download/{SITE_VERSION}"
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

READING_PARTS = {
    "part-1": {
        "label": "第一部分",
        "title": "第一部分 — 自旋与有限系统",
        "chapter_ids": ["cm-spin", "cm-heisenberg-dimer", "cm-three-spin-heisenberg"],
        "resources": [("problem-set-1", "习题集 1"), ("lab-1", "实验 1")],
    },
    "part-2": {
        "label": "第二部分",
        "title": "第二部分 — 费米子与 Fock 空间",
        "chapter_ids": ["cm-fock-car", "cm-fock-n", "cm-ssh-second-quantized"],
        "resources": [("problem-set-2", "习题集 2"), ("lab-2", "实验 2")],
    },
    "part-3": {
        "label": "第三部分",
        "title": "第三部分 — SSH 链：对称性、零模与二聚体分解",
        "chapter_ids": [
            "cm-ssh",
            "cm-ssh-many-body",
            "cm-ssh-chiral",
            "cm-ssh-spectrum",
            "cm-ssh-six",
            "cm-ssh-chain",
            "cm-ssh-chain-chiral",
            "cm-ssh-chain-spectrum",
            "cm-ssh-chain-zero-modes",
            "cm-ssh-chain-dimer-spectrum",
            "cm-ssh-chain-fock-dimer",
            "cm-ssh-chain-fock-dimer-block",
            "cm-ssh-chain-global-zero",
            "cm-ssh-chain-local-block",
            "cm-ssh-chain-decomposition",
        ],
        "sections": [
            (
                "ssh-foundations",
                "SSH 开链与多体结构",
                ["cm-ssh", "cm-ssh-many-body", "cm-ssh-chiral", "cm-ssh-spectrum"],
            ),
            (
                "ssh-unified",
                "统一偶数长度链：对称性、谱与零模",
                [
                    "cm-ssh-six",
                    "cm-ssh-chain",
                    "cm-ssh-chain-chiral",
                    "cm-ssh-chain-spectrum",
                    "cm-ssh-chain-zero-modes",
                ],
            ),
            (
                "ssh-dimer",
                "二聚体分解、Fock 块与可加性",
                [
                    "cm-ssh-chain-dimer-spectrum",
                    "cm-ssh-chain-fock-dimer",
                    "cm-ssh-chain-fock-dimer-block",
                    "cm-ssh-chain-global-zero",
                    "cm-ssh-chain-local-block",
                    "cm-ssh-chain-decomposition",
                ],
            ),
        ],
        "resources": [("problem-set-3", "习题集 3"), ("lab-3", "实验 3")],
    },
}


def reading_part_for_chapter(chapter_id: str) -> str | None:
    for part_key, part in READING_PARTS.items():
        if chapter_id in part["chapter_ids"]:
            return part_key
    return None


STATUS_LABELS_ZH = {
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

STATUS_LABELS_EN = {
    "proved": "proved",
    "statement_review": "statement review",
    "proof_open": "proof open",
    "unstated": "unstated",
    "passed": "passed",
    "pending": "pending",
    "flagged": "flagged",
    "reviewed": "reviewed",
    "not_run": "not run",
    "not_applicable": "n/a",
    "open": "open",
    "partial": "partial",
    "supported": "supported",
    "confirmed": "confirmed",
    "none": "none",
    "candidate": "candidate",
    "typed": "typed",
    "verified": "verified",
    "active": "active",
    "source": "source",
}

PILL_LANG = "en"


def with_pill_lang(lang: str):
    """Localize status pills inside one render tree without threading a flag."""
    def decorator(func):
        def wrapper(*args: Any, **kwargs: Any):
            global PILL_LANG
            previous = PILL_LANG
            PILL_LANG = lang
            try:
                return func(*args, **kwargs)
            finally:
                PILL_LANG = previous
        return wrapper
    return decorator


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


def data_counts(data: dict[str, Any]) -> tuple[int, int, int]:
    laws = [law for m in data["mechanisms"]["mechanisms"] for law in m.get("laws", [])]
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    return len(data["chapters"]), len(data["theorems"]["theorems"]), len(declarations)


def load_zh_overlays(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    overlays: dict[str, dict[str, Any]] = {}
    for chapter in data["chapters"].values():
        path = ZH / "condensed-matter" / f"{chapter['slug']}.zh.json"
        if path.exists():
            overlays[chapter["chapter_id"]] = load_json(path)
    return overlays


def zh_overlay(overlays: dict[str, dict[str, Any]], chapter_id: str) -> dict[str, Any]:
    return overlays.get(chapter_id, {})


def load_library() -> dict[str, Any] | None:
    index_path = LIBRARY / "index.json"
    if not index_path.exists():
        return None
    index = load_json(index_path)
    models = load_json(LIBRARY / "models.json")["models"]
    claims = load_json(LIBRARY / "claims.json")["claims"]
    runs = load_json(LIBRARY / "runs.json")["runs"]
    reproductions = load_json(LIBRARY / "reproductions.json")["reproductions"]
    sources_path = LIBRARY / "sources.json"
    sources = load_json(sources_path)["sources"] if sources_path.exists() else []
    return {
        "index": index,
        "models": models,
        "claims": claims,
        "runs": runs,
        "reproductions": reproductions,
        "sources": sources,
        "model_by_id": {item["model_id"]: item for item in models},
        "claim_by_id": {item["claim_id"]: item for item in claims},
        "run_by_id": {item["run_id"]: item for item in runs},
        "reproduction_by_id": {item["reproduction_id"]: item for item in reproductions},
        "source_by_id": {item["source_id"]: item for item in sources},
    }


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)

    def link(match: re.Match[str]) -> str:
        label = match.group(1)
        url = match.group(2)
        if url.startswith("http"):
            return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
        return f'<a href="{url}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(((?:https?://|/)[^)]+)\)", link, text)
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
        if list_type and list_items and raw.startswith(("  ", "\t")):
            list_items[-1] += " " + stripped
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
    labels = STATUS_LABELS_ZH if PILL_LANG == "zh" else STATUS_LABELS_EN
    label = labels.get(value, value)
    return f'<span class="formal-pill {cls}">{html.escape(label)}</span>'


def render_declarations(
    declarations: list[str], hint: str | None = None
) -> str:
    """Render Lean names as a horizontally scrollable chip strip.

    Long theorem statements can map to many declarations. Rendering them as
    adjacent inline <code> nodes without whitespace makes the card overflow the
    viewport, so keep each name as a non-wrapping chip inside a bounded scroller.
    """
    if not declarations:
        return '<span class="formal-muted">未映射</span>' if PILL_LANG == "zh" else '<span class="formal-muted">unmapped</span>'
    if hint is None:
        hint = "左右滑动查看全部" if PILL_LANG == "zh" else "Scroll horizontally to see all"
    chips = "".join(
        f'<code>LoomSciPhys.{html.escape(name.split(".")[-1])}</code>'
        for name in declarations
    )
    hint_html = (
        f'<span class="formal-scroll-hint">{html.escape(hint)}</span>'
        if len(declarations) > 3
        else ""
    )
    return (
        '<div class="formal-decl-wrap">'
        '<div class="formal-decl-scroll" tabindex="0" '
        'aria-label="Lean declarations, horizontally scrollable" '
        'title="可横向滚动查看全部 Lean 声明">'
        f"{chips}</div>{hint_html}</div>"
    )


def page_shell(
    title: str,
    description: str,
    body: str,
    body_class: str = "",
    lang: str = "zh-CN",
) -> str:
    extra_class = f" {body_class}" if body_class else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)} · LoomSci Formal</title>
<meta name="description" content="{html.escape(description)}">
<meta name="loomsci-agent-entry" content="/formal/llms.txt">
<link rel="alternate" type="text/plain" href="/formal/llms.txt">
<link rel="alternate" type="application/json" href="/formal/data/en/index.json">
<link rel="stylesheet" href="{MAIN_CSS}">
<link rel="stylesheet" href="/formal/formal.css?v={SITE_VERSION}">
<script>
window.MathJax = {{
  tex: {{
    inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
    displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
    processEscapes: true
  }},
  options: {{
    skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
  }},
  svg: {{ fontCache: 'global' }}
}};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"></script>
</head>
<body class="formal-site{extra_class}">
{NAV}
<div class="formal-agent-strip" data-agent-entry="/formal/llms.txt">
  <span class="formal-agent-label">Agent</span>
  <span>read <a href="/formal/llms.txt">llms.txt</a> first</span>
  <span class="formal-agent-sep">·</span>
  <span>data <a href="/formal/data/en/index.json">index</a> / <a href="/formal/data/en/theorems.json">theorems</a> / <a href="/formal/data/en/mechanisms.json">mechanisms</a></span>
  <span class="formal-agent-sep">·</span>
  <span>HTML is for human narrative context</span>
</div>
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


def numerical_axis_pills(claim: dict[str, Any]) -> str:
    axes = claim.get("status_axes", {})
    labels = [
        ("formal", axes.get("formal_status")),
        ("numerical", axes.get("numerical_status")),
        ("reproduction", axes.get("reproduction_status")),
        ("source review", axes.get("source_review_status")),
        ("evidence", axes.get("evidence_status")),
    ]
    good = {"proved", "passed", "quantitative", "cross_checked", "reviewed", "supported", "confirmed"}
    warn = {"pending", "partial", "open", "not_run"}
    bad = {"failed", "flagged"}
    def pill_class(value: Any) -> str:
        if value in good:
            return "good"
        if value in bad:
            return "bad"
        if value in warn:
            return "warn"
        return "neutral"
    return '<div class="formal-pills">' + "".join(
        f'<span class="formal-pill {pill_class(value)}">{html.escape(label)}: {html.escape(str(value or "unknown"))}</span>'
        for label, value in labels
    ) + "</div>"


def render_numerics_index(library: dict[str, Any]) -> str:
    index = library["index"]
    cards = []
    for claim in sorted(library["claims"], key=lambda item: item["claim_id"]):
        axes = claim.get("status_axes", {})
        cards.append(
            f'<a class="formal-chapter-card" href="/formal/numerics/{html.escape(claim["page_slug"])}/">'
            f'<div class="formal-card-top"><span>NUMERICAL MODULE</span><span>{pill(axes.get("numerical_status"))}</span></div>'
            f'<h3>{html.escape(claim["title"])}</h3>'
            f'<p>{html.escape(claim.get("model_title", claim["model_id"]))}</p>'
            f'<div class="formal-card-stats"><span>{len(claim.get("run_refs", []))} run(s)</span>'
            f'<span>{html.escape(axes.get("reproduction_status", "not_attempted"))}</span></div></a>'
        )
    body = f"""
{page_header(
    "NUMERICAL COMPANION · EVIDENCE LAYER",
    "Numerical modules",
    "Executable evidence for selected formal claims. Numerical results are not proofs and not physical confirmation.",
    [f"{index['claim_count']} claims", f"{index['run_count']} runs", f"{index['model_count']} models"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>Evidence boundary.</strong>
    This layer records runs, validation, and reproduction status. The formal status
    of each linked theorem remains separate, and source review remains pending.
  </div>
  <div class="formal-chapter-grid">{''.join(cards)}</div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Artifacts</h2><span>reproducible bundle</span></div>
    <p><a class="formal-button" href="{RELEASE_BASE}/loomsciformal-numerics-{SITE_VERSION}.tar.gz">numerical artifact →</a> schemas, library records, numerical code, run outputs, and the numerical specification.</p>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Agent data</h2><span>machine-readable</span></div>
    <div class="formal-agent-grid">
      <a href="/formal/data/en/library/index.json"><b>library/index.json</b><span>numerical index</span></a>
      <a href="/formal/data/en/library/claims.json"><b>claims.json</b><span>claims and status axes</span></a>
      <a href="/formal/data/en/library/runs.json"><b>runs.json</b><span>run manifests</span></a>
      <a href="/formal/data/en/library/reproductions.json"><b>reproductions.json</b><span>paper comparisons</span></a>
    </div>
  </section>
</main>
"""
    return page_shell("Numerical modules", "LoomSci Formal numerical evidence modules.", body, lang="en")


def format_result_value(value: Any, fmt: str | None) -> str:
    if fmt == "status":
        return pill(str(value) if value is not None else None)
    if value is None:
        return "n/a"
    if fmt == "scientific" and isinstance(value, (int, float)):
        return f"{float(value):.3e}"
    if fmt == "number" and isinstance(value, (int, float)):
        return f"{float(value):g}"
    return html.escape(str(value))


def numerical_result_table(claim: dict[str, Any], runs: list[dict[str, Any]]) -> tuple[str, str]:
    columns = claim.get("result_columns")
    if not columns:
        first = next((case for run in runs for case in run.get("results", [])), {})
        columns = [
            {"key": key, "label": key, "format": "text"}
            for key in first.keys()
            if key != "validations"
        ]
    head = "".join(f"<th>{html.escape(str(column.get('label', column['key'])))}</th>" for column in columns)
    rows = []
    for run in runs:
        for case in run.get("results", []):
            cells = "".join(
                f"<td>{format_result_value(case.get(column['key']), column.get('format'))}</td>"
                for column in columns
            )
            rows.append(f"<tr>{cells}</tr>")
    return head, "".join(rows)


def numerical_narrative(claim: dict[str, Any], lang: str = "en") -> str:
    if lang == "zh":
        path = ZH / "numerics" / f"{claim['page_slug']}-narrative.md"
    else:
        path = ROOT / "content" / "en" / "numerics" / f"{claim['page_slug']}.md"
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


def ssh_spectrum_svg(claim: dict[str, Any], runs: list[dict[str, Any]]) -> str:
    if claim.get("claim_id") != "claim-ssh-chain-spectrum":
        return ""
    cases = [
        case
        for run in runs
        for case in run.get("results", [])
        if abs(float(case.get("v", 0.0))) <= 1e-12
    ]
    cases.sort(key=lambda case: int(case["M"]))
    if not cases:
        return ""
    width, height = 680, 300
    left, right, top, bottom = 64, 24, 28, 54
    plot_w, plot_h = width - left - right, height - top - bottom
    energies = [float(value) for case in cases for value in case.get("eigenvalues", [])]
    y_min = min(energies + [-0.2])
    y_max = max(energies + [0.2])
    span = max(y_max - y_min, 1.0)

    def x_at(index: int) -> float:
        if len(cases) == 1:
            return left + plot_w / 2
        return left + plot_w * index / (len(cases) - 1)

    def y_at(value: float) -> float:
        return top + (y_max - value) / span * plot_h

    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-labelledby="ssh-spectrum-title ssh-spectrum-desc">',
        '<title id="ssh-spectrum-title">SSH chain v=0 spectrum</title>',
        '<desc id="ssh-spectrum-desc">Sorted single-particle eigenvalues for M=1 to 4 at v=0; zero modes and dimer modes are shown.</desc>',
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#8a96a3"/>',
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#8a96a3"/>',
        f'<line x1="{left}" y1="{y_at(0):.2f}" x2="{left + plot_w}" y2="{y_at(0):.2f}" stroke="#c8d2dc" stroke-dasharray="4 4"/>',
    ]
    for tick in (-1.0, 0.0, 1.0):
        if y_min <= tick <= y_max:
            y = y_at(tick)
            parts.append(f'<text x="{left - 12}" y="{y + 5:.2f}" text-anchor="end" font-size="12" fill="#5b6b78">{tick:g}</text>')
    for index, case in enumerate(cases):
        x = x_at(index)
        parts.append(f'<text x="{x:.2f}" y="{height - 22}" text-anchor="middle" font-size="12" fill="#5b6b78">M={case["M"]}</text>')
        for value in case.get("eigenvalues", []):
            energy = float(value)
            fill = "#155eef" if abs(energy) > 1e-12 else "#a51d2d"
            parts.append(f'<circle cx="{x:.2f}" cy="{y_at(energy):.2f}" r="5" fill="{fill}"/>')
    parts.extend([
        f'<text x="{left}" y="18" font-size="12" fill="#17212b">SSH chain: v = 0 spectrum</text>',
        f'<circle cx="{width - 160}" cy="16" r="4" fill="#a51d2d"/><text x="{width - 150}" y="20" font-size="11" fill="#5b6b78">zero mode</text>',
        f'<circle cx="{width - 80}" cy="16" r="4" fill="#155eef"/><text x="{width - 70}" y="20" font-size="11" fill="#5b6b78">dimer</text>',
        '</svg>',
    ])
    return "".join(parts)


def heisenberg_dmrg_svg(claim: dict[str, Any], runs: list[dict[str, Any]]) -> str:
    if claim.get("claim_id") != "claim-heisenberg-chain-ground-energy":
        return ""
    cases = [case for run in runs for case in run.get("results", [])]
    if not cases:
        return ""
    by_n = {}
    for case in cases:
        by_n.setdefault(int(case["n_sites"]), []).append(case)
    ns = sorted(by_n)
    width, height = 760, 330
    panel_a = (64, 350)
    panel_b = (450, 736)
    top, bottom = 48, 270
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-labelledby="dmrg-title dmrg-desc">',
        '<title id="dmrg-title">Heisenberg DMRG benchmark</title>',
        '<desc id="dmrg-desc">Left: DMRG and exact ground-state energy versus N. Right: absolute energy error versus bond dimension at N=10.</desc>',
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>',
    ]
    # Panel A: energy vs N
    x0, x1 = panel_a
    energies = [float(case["energy"]) for case in cases]
    ymin = min(energies) - 0.5
    ymax = max(energies) + 0.5
    if abs(ymax - ymin) < 1e-9:
        ymax = ymin + 1.0
    def ax(n: int, index: int) -> float:
        return x0 + (x1 - x0) * index / max(len(ns) - 1, 1)
    def ay(value: float) -> float:
        return top + (ymax - value) / (ymax - ymin) * (bottom - top)
    parts.extend([
        f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<line x1="{x0}" y1="{bottom}" x2="{x1}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<text x="{x0}" y="24" font-size="12" fill="#17212b">Ground-state energy vs N</text>',
    ])
    for index, n in enumerate(ns):
        x = ax(n, index)
        case = max(by_n[n], key=lambda item: int(item["chi_max"]))
        ed = float(case["ed_energy"])
        dmrg = float(case["energy"])
        parts.append(f'<text x="{x:.2f}" y="{bottom + 22}" text-anchor="middle" font-size="12" fill="#5b6b78">N={n}</text>')
        parts.append(f'<circle cx="{x:.2f}" cy="{ay(dmrg):.2f}" r="5" fill="#155eef"/>')
        parts.append(f'<line x1="{x-5:.2f}" y1="{ay(ed)-5:.2f}" x2="{x+5:.2f}" y2="{ay(ed)+5:.2f}" stroke="#a51d2d" stroke-width="2"/>')
        parts.append(f'<line x1="{x+5:.2f}" y1="{ay(ed)-5:.2f}" x2="{x-5:.2f}" y2="{ay(ed)+5:.2f}" stroke="#a51d2d" stroke-width="2"/>')
    # Panel B: error vs chi at N=10
    b0, b1 = panel_b
    n10 = by_n.get(10, [])
    n10.sort(key=lambda item: int(item["chi_max"]))
    errors = [max(float(case["abs_energy_error"]), 1e-16) for case in n10]
    logs = [__import__("math").log10(value) for value in errors]
    log_min = min(logs + [-16.0]) - 1
    log_max = max(logs + [-2.0]) + 1
    def bx(index: int) -> float:
        return b0 + (b1 - b0) * index / max(len(n10) - 1, 1)
    def by(value: float) -> float:
        return top + (log_max - value) / (log_max - log_min) * (bottom - top)
    parts.extend([
        f'<line x1="{b0}" y1="{top}" x2="{b0}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<line x1="{b0}" y1="{bottom}" x2="{b1}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<text x="{b0}" y="24" font-size="12" fill="#17212b">|E_DMRG - E_ED| at N=10</text>',
    ])
    for index, case in enumerate(n10):
        x = bx(index)
        value = max(float(case["abs_energy_error"]), 1e-16)
        y = by(__import__("math").log10(value))
        parts.append(f'<text x="{x:.2f}" y="{bottom + 22}" text-anchor="middle" font-size="12" fill="#5b6b78">chi={case["chi_max"]}</text>')
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="#155eef"/>')
        parts.append(f'<text x="{x:.2f}" y="{y-12:.2f}" text-anchor="middle" font-size="10" fill="#5b6b78">{value:.1e}</text>')
    for log_tick in (-15, -10, -5, 0):
        if log_min <= log_tick <= log_max:
            y = by(log_tick)
            parts.append(f'<text x="{b0-10}" y="{y+4:.2f}" text-anchor="end" font-size="11" fill="#5b6b78">1e{log_tick}</text>')
    parts.append(f'<circle cx="{x0}" cy="316" r="4" fill="#155eef"/><text x="{x0+10}" y="320" font-size="11" fill="#5b6b78">DMRG</text>')
    parts.append(f'<line x1="{x0+70}" y1="312" x2="{x0+80}" y2="322" stroke="#a51d2d" stroke-width="2"/><line x1="{x0+80}" y1="312" x2="{x0+70}" y2="322" stroke="#a51d2d" stroke-width="2"/><text x="{x0+86}" y="320" font-size="11" fill="#5b6b78">exact</text>')
    parts.append('</svg>')
    return "".join(parts)


def llg_domain_wall_svg(claim: dict[str, Any], runs: list[dict[str, Any]]) -> str:
    if claim.get("claim_id") != "claim-llg-domain-wall":
        return ""
    cases = [case for run in runs for case in run.get("results", [])]
    profile = next(
        (case for case in cases if int(case.get("n_cells", 0)) == 128 and abs(float(case.get("dt", 0.0)) - 0.005) < 1e-12),
        next((case for case in cases if int(case.get("n_cells", 0)) == 128), cases[0] if cases else None),
    )
    if not profile:
        return ""
    width, height = 760, 330
    left, right, top, bottom = 58, 360, 46, 270
    xs = [float(value) for value in profile["x"]]
    mz = [float(value) for value in profile["mz"]]
    analytic = [float(value) for value in profile["analytic_mz"]]
    xmin, xmax = min(xs), max(xs)
    def lx(value: float) -> float:
        return left + (value - xmin) / (xmax - xmin) * (right - left)
    def ly(value: float) -> float:
        return top + (1.0 - (value + 1.0) / 2.0) * (bottom - top)
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-labelledby="llg-title llg-desc">',
        '<title id="llg-title">LLG domain-wall profile and convergence</title>',
        '<desc id="llg-desc">Left: relaxed m_z profile at N=128 compared with the analytic tanh wall. Right: width and energy error versus N.</desc>',
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<line x1="{left}" y1="{ly(0):.2f}" x2="{right}" y2="{ly(0):.2f}" stroke="#c8d2dc" stroke-dasharray="4 4"/>',
        f'<text x="{left}" y="24" font-size="12" fill="#17212b">m_z(x), N=128</text>',
    ]
    for tick in (-1, 0, 1):
        parts.append(f'<text x="{left-10}" y="{ly(tick)+4:.2f}" text-anchor="end" font-size="11" fill="#5b6b78">{tick}</text>')
    for index in range(0, len(xs), max(1, len(xs)//80)):
        parts.append(f'<circle cx="{lx(xs[index]):.2f}" cy="{ly(mz[index]):.2f}" r="1.6" fill="#155eef"/>')
    path_points = " ".join(f"{lx(xs[i]):.2f},{ly(analytic[i]):.2f}" for i in range(len(xs)))
    parts.append(f'<polyline points="{path_points}" fill="none" stroke="#a51d2d" stroke-width="1.5" stroke-dasharray="5 4"/>')
    # right panel: errors vs N
    bx0, bx1 = 470, 736
    ns = sorted({int(case["n_cells"]) for case in cases})
    errors = {int(case["n_cells"]): max(float(case["delta_error"]), float(case["energy_error"])) for case in cases}
    max_error = max(errors.values()) if errors else 1.0
    def bx(index: int) -> float:
        return bx0 + (bx1 - bx0) * index / max(len(ns) - 1, 1)
    def by(value: float) -> float:
        return bottom - (value / max(max_error, 1e-12)) * (bottom - top)
    parts.extend([
        f'<line x1="{bx0}" y1="{top}" x2="{bx0}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<line x1="{bx0}" y1="{bottom}" x2="{bx1}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<text x="{bx0}" y="24" font-size="12" fill="#17212b">max(width, energy) error</text>',
    ])
    for index, n_sites in enumerate(ns):
        x = bx(index)
        parts.append(f'<text x="{x:.2f}" y="{bottom+22}" text-anchor="middle" font-size="12" fill="#5b6b78">N={n_sites}</text>')
        parts.append(f'<circle cx="{x:.2f}" cy="{by(errors[n_sites]):.2f}" r="5" fill="#155eef"/>')
        parts.append(f'<text x="{x:.2f}" y="{by(errors[n_sites])-10:.2f}" text-anchor="middle" font-size="10" fill="#5b6b78">{errors[n_sites]:.1e}</text>')
    parts.append(f'<circle cx="{left}" cy="316" r="3" fill="#155eef"/><text x="{left+8}" y="320" font-size="11" fill="#5b6b78">LLG</text>')
    parts.append(f'<line x1="{left+48}" y1="312" x2="{left+58}" y2="320" stroke="#a51d2d" stroke-width="1.5" stroke-dasharray="5 4"/><text x="{left+64}" y="320" font-size="11" fill="#5b6b78">analytic</text>')
    parts.append('</svg>')
    return "".join(parts)


def co_domain_wall_svg(claim: dict[str, Any], runs: list[dict[str, Any]]) -> str:
    if claim.get("claim_id") != "claim-co-domain-wall":
        return ""
    cases = [
        case
        for run in runs
        for case in run.get("results", [])
        if case.get("role") == "paper"
    ]
    if not cases:
        return ""
    order = {
        ("Turek et al.", "xy"): 0,
        ("Turek et al.", "z"): 1,
        ("Kvashnin et al.", "xy"): 2,
        ("Kvashnin et al.", "z"): 3,
        ("This work", "xy"): 4,
        ("This work", "z"): 5,
    }
    cases.sort(key=lambda case: order.get((case.get("parameter_set"), case.get("direction")), 99))
    width, height = 760, 390
    left, right, top, bottom = 82, 724, 58, 264
    values = [float(case["delta_paper_nm"]) for case in cases] + [float(case["delta_nm"]) for case in cases]
    ymin = min(values) - 1.0
    ymax = max(values) + 1.0
    span = max(ymax - ymin, 1.0)

    def x_at(index: int) -> float:
        return left + (right - left) * (index + 0.5) / len(cases)

    def y_at(value: float) -> float:
        return top + (ymax - value) / span * (bottom - top)

    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-labelledby="co-dw-title co-dw-desc">',
        '<title id="co-dw-title">Co Bloch-wall width: literature versus this work</title>',
        '<desc id="co-dw-desc">Red open squares are the six T = 0 K HCP Co widths from Moreno et al. 2016, Table II. Blue filled circles are this work: the N3.1 LLG kernel rescaled to SI units. Markers are offset horizontally only so both remain visible.</desc>',
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>',
        f'<text x="18" y="160" transform="rotate(-90 18 160)" text-anchor="middle" font-size="11" fill="#5b6b78">width (nm)</text>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#8a96a3"/>',
        f'<text x="{left}" y="24" font-size="12" fill="#17212b">HCP Co Bloch wall width at T = 0 K</text>',
        f'<text x="{left}" y="40" font-size="10" fill="#5b6b78">red = literature; blue = this work</text>',
    ]
    for tick in (23, 24, 25, 26, 27, 28, 29, 30, 31):
        if ymin <= tick <= ymax:
            y = y_at(tick)
            parts.append(f'<line x1="{left}" y1="{y:.2f}" x2="{right}" y2="{y:.2f}" stroke="#eef2f6"/>')
            parts.append(f'<text x="{left - 10}" y="{y + 4:.2f}" text-anchor="end" font-size="11" fill="#5b6b78">{tick}</text>')
    for index, case in enumerate(cases):
        x = x_at(index)
        paper = float(case["delta_paper_nm"])
        computed = float(case["delta_nm"])
        short = str(case["parameter_set"]).replace(" et al.", "")
        label = f"{short} {case['direction']}"
        parts.append(f'<line x1="{x:.2f}" y1="{y_at(paper):.2f}" x2="{x:.2f}" y2="{y_at(computed):.2f}" stroke="#c8d2dc" stroke-dasharray="3 3"/>')
        parts.append(f'<rect x="{x - 6:.2f}" y="{y_at(paper) - 5:.2f}" width="10" height="10" fill="#ffffff" stroke="#a51d2d" stroke-width="2"/>')
        parts.append(f'<circle cx="{x + 6:.2f}" cy="{y_at(computed):.2f}" r="4.5" fill="#155eef"/>')
        parts.append(f'<text x="{x:.2f}" y="{bottom + 22}" text-anchor="middle" font-size="11" fill="#17212b">{html.escape(label)}</text>')
        parts.append(f'<text x="{x:.2f}" y="{bottom + 39}" text-anchor="middle" font-size="10" fill="#a51d2d">paper {paper:.2f}</text>')
        parts.append(f'<text x="{x:.2f}" y="{bottom + 53}" text-anchor="middle" font-size="10" fill="#155eef">ours {computed:.2f}</text>')
    parts.extend([
        f'<rect x="{left}" y="360" width="10" height="10" fill="#ffffff" stroke="#a51d2d" stroke-width="2"/><text x="{left + 16}" y="369" font-size="11" fill="#5b6b78">literature: Moreno 2016 Table II</text>',
        f'<circle cx="{left + 300}" cy="365" r="4.5" fill="#155eef"/><text x="{left + 310}" y="369" font-size="11" fill="#5b6b78">this work: SI-scaled LLG</text>',
        f'<line x1="{left + 500}" y1="365" x2="{left + 522}" y2="365" stroke="#c8d2dc" stroke-dasharray="3 3"/><text x="{left + 530}" y="369" font-size="11" fill="#5b6b78">guide</text>',
        '</svg>',
    ])
    return "".join(parts)


def feedback_section(claim: dict[str, Any], lang: str) -> str:
    feedback_id = claim["claim_id"]
    page_url = (
        f"https://www.loomsci.com/formal/zh/numerics/{claim['page_slug']}/"
        if lang == "zh"
        else f"https://www.loomsci.com/formal/numerics/{claim['page_slug']}/"
    )
    body = "\n".join(
        [
            f"Page: {page_url}",
            f"Version: {SITE_VERSION}",
            f"Language: {lang}",
            f"Feedback ID: {feedback_id}",
            f"Claim: {claim['claim_id']}",
            f"Runs: {', '.join(claim.get('run_refs', []))}",
            "",
            "Observed:",
            "",
            "Expected:",
            "",
            "Evidence / source:",
        ]
    )
    issue_url = "https://github.com/jiyanjiang/loomsciformal/issues/new?" + urlencode(
        {"title": f"[Formal][{feedback_id}] Feedback", "body": body, "labels": "formal-feedback"}
    )
    discussions_url = "https://github.com/jiyanjiang/loomsciformal/discussions/categories/numerical-reproduction"
    title = "反馈" if lang == "zh" else "Feedback"
    issue_label = "报告问题 / Open an issue" if lang == "zh" else "Report an issue"
    discuss_label = "参与讨论 / Open discussion" if lang == "zh" else "Discuss this claim"
    return f'''
<section class="formal-section formal-feedback">
  <div class="formal-section-head"><h2>{title}</h2><span>{html.escape(feedback_id)}</span></div>
  <p class="formal-small">English and Chinese pages point to the same claim feedback target. Language is metadata.</p>
  <p><a class="formal-button" href="{html.escape(issue_url)}" target="_blank" rel="noopener">{issue_label}</a>
  <a class="formal-button" href="{html.escape(discussions_url)}" target="_blank" rel="noopener">{discuss_label}</a></p>
</section>
'''


def numerical_code_section(claim: dict[str, Any], runs: list[dict[str, Any]]) -> str:
    packages = {
        "claim-ssh-chain-spectrum": ("ssh_chain_ed", ["model.py", "ed.py", "run.py"], "model.py"),
        "claim-heisenberg-chain-ground-energy": ("heisenberg_dmrg", ["model.py", "dmrg.py", "run.py"], "dmrg.py"),
        "claim-llg-domain-wall": ("llg_domain_wall", ["model.py", "llg.py", "run.py"], "llg.py"),
        "claim-co-domain-wall": ("co_domain_wall", ["model.py", "llg.py", "run.py"], "model.py"),
        "claim-dice-magnon-chern-numbers": ("dice_magnon", ["model.py", "run.py"], "model.py"),
        "claim-pxp-floquet-chiral-imbalance": ("pxp_floquet", ["model.py", "run.py"], "model.py"),
        "claim-spin1-kitaev-zero-mode-count": ("spin1_kitaev", ["model.py", "run.py"], "model.py"),
    }
    if claim.get("claim_id") not in packages or not runs:
        return ""
    package, filenames, excerpt_name = packages[claim["claim_id"]]
    run = runs[0]
    commit = run["code"]["commit"].replace("-dirty", "")
    base = f"https://github.com/jiyanjiang/loomsciformal/blob/{commit}/numerics/{package}"
    excerpt_path = ROOT / "numerics" / package / excerpt_name
    excerpt = ""
    if excerpt_path.exists():
        excerpt = "\n".join(excerpt_path.read_text(encoding="utf-8").splitlines()[:40])
    links = " · ".join(
        f'<a href="{html.escape(base)}/{name}" target="_blank" rel="noopener">{name}</a>'
        for name in filenames
    )
    return f'''
<section class="formal-section">
  <div class="formal-section-head"><h2>Code</h2><span>agent-readable</span></div>
  <p>{links}</p>
  <details class="formal-details"><summary>View {html.escape(excerpt_name)} excerpt</summary>
  <pre class="formal-code"><code>{html.escape(excerpt)}</code></pre></details>
</section>
'''


def render_numerical_page(claim: dict[str, Any], library: dict[str, Any]) -> str:
    model = library["model_by_id"][claim["model_id"]]
    runs = [library["run_by_id"][run_id] for run_id in claim.get("run_refs", [])]
    reproductions = [
        library["reproduction_by_id"][reproduction_id]
        for reproduction_id in claim.get("reproduction_refs", [])
    ]
    axes = claim.get("status_axes", {})
    parameter_rows = "".join(
        f"<tr><td><code>{html.escape(str(item.get('symbol', item.get('name', ''))))}</code></td>"
        f"<td>{html.escape(str(item.get('kind', '')))}</td>"
        f"<td>{html.escape(str(item.get('unit', '')))}</td>"
        f"<td>{html.escape(str(item.get('description', '')))}</td></tr>"
        for item in model.get("parameters", [])
    )
    result_head, result_body = numerical_result_table(claim, runs)
    validation_rows = []
    output_rows = []
    manifest_rows = []
    for run in runs:
        for item in run.get("validation", []):
            value = item.get("value")
            value_text = f"{value:.3e}" if isinstance(value, (int, float)) else "n/a"
            validation_rows.append(
                f"<tr><td><code>{html.escape(run['run_id'])}</code></td>"
                f"<td>{html.escape(str(item.get('against', '')))}</td>"
                f"<td>{html.escape(str(item.get('metric', '')))}</td>"
                f"<td>{value_text}</td><td>{item.get('tolerance')}</td>"
                f"<td>{pill(item.get('status'))}</td></tr>"
            )
        for output in run.get("outputs", []):
            output_rows.append(
                f"<tr><td><code>{html.escape(output.get('path', ''))}</code></td>"
                f"<td><code>{html.escape(str(output.get('sha256', ''))[:16])}…</code></td></tr>"
            )
        manifest_rows.append(
            f"<tr><td><code>{html.escape(run['run_id'])}</code></td>"
            f"<td>{html.escape(run['code']['commit'])}</td>"
            f"<td>{pill(run.get('status'))}</td>"
            f'<td><a href="/formal/data/en/library/runs/{html.escape(run["run_id"])}.json">JSON</a></td></tr>'
        )

    reproduction_html = ""
    if reproductions:
        reproduction_blocks = []
        for reproduction in reproductions:
            comparison = reproduction.get("comparison", {})
            limitations = "".join(
                f"<li>{html.escape(str(item))}</li>" for item in reproduction.get("limitations", [])
            )
            source_html = ""
            for source_id in reproduction.get("source_refs", []):
                source = library.get("source_by_id", {}).get(source_id, {})
                if source:
                    identifiers = source.get("identifiers", {})
                    links = []
                    if identifiers.get("arxiv_id"):
                        links.append(f'<a href="https://arxiv.org/abs/{html.escape(identifiers["arxiv_id"])}" target="_blank" rel="noopener">arXiv:{html.escape(identifiers["arxiv_id"])}</a>')
                    if identifiers.get("doi"):
                        links.append(f'<a href="https://doi.org/{html.escape(identifiers["doi"])}" target="_blank" rel="noopener">DOI</a>')
                    source_html += f'<p><b>Source:</b> {html.escape(source.get("title", source_id))} · {" · ".join(links)}</p>'
                    audit = source.get("technical_audit")
                    if isinstance(audit, dict):
                        source_html += (
                            f'<p class="formal-small"><b>Technical audit:</b> '
                            f'{html.escape(str(audit.get("status", "")))} · '
                            f'{html.escape(str(audit.get("target", "")))} · '
                            f'{html.escape(str(audit.get("date", "")))}.</p>'
                        )
                    reviewer = source.get("reviewer_id")
                    if reviewer:
                        reviewed_at = str(source.get("reviewed_at", "")).split("T")[0]
                        review_target = (audit or {}).get("target", "") if isinstance(audit, dict) else ""
                        reviewer_type = source.get("reviewer_type")
                        if reviewer_type == "agent":
                            reviewer_label = f"Reviewed by Agent {html.escape(str(reviewer))}"
                        elif reviewer_type == "human":
                            reviewer_label = f"Reviewed by {html.escape(str(reviewer))} (human)"
                        else:
                            reviewer_label = f"Reviewed by {html.escape(str(reviewer))}"
                        source_html += (
                            f'<p class="formal-small"><b>{reviewer_label}</b>'
                            f' · {html.escape(str(source.get("review_scope", "")))}'
                            f' · {html.escape(str(review_target))}'
                            f' · {html.escape(reviewed_at)}'
                            f' · {html.escape(str(source.get("review_report_sha256", ""))[:12])}…</p>'
                        )
                else:
                    source_html += f'<p><b>Source:</b> <code>{html.escape(source_id)}</code></p>'
            ref_rows = ""
            reference_values = reproduction.get("reference_values", [])
            if reference_values:
                by_n = {
                    int(case["n_sites"]): case
                    for run in runs
                    for case in run.get("results", [])
                }
                rows = []
                for ref in reference_values:
                    n_sites = int(ref["n_sites"])
                    case = by_n.get(n_sites, {})
                    value = case.get("energy")
                    diff = abs(float(value) - float(ref["energy"])) if isinstance(value, (int, float)) else None
                    rows.append(
                        f"<tr><td>{n_sites}</td><td>{float(ref['energy']):.12f}</td>"
                        f"<td>{float(value):.12f}</td><td>{diff:.3e}</td>"
                        f"<td>{pill('passed' if diff is not None and diff <= float(comparison.get('tolerance', 1e-8)) else 'failed')}</td></tr>"
                        if isinstance(value, (int, float)) and diff is not None else
                        f"<tr><td>{n_sites}</td><td>{float(ref['energy']):.12f}</td><td>n/a</td><td>n/a</td><td>{pill('failed')}</td></tr>"
                    )
                ref_rows = (
                    '<div class="formal-table-wrap"><table class="formal-table"><thead><tr>'
                    '<th>N</th><th>paper E</th><th>this run E</th><th>|ΔE|</th><th>status</th>'
                    f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
                )
            reproduction_blocks.append(
                f"<div class=\"formal-edge-card\"><div class=\"formal-card-top\">"
                f"<span>REPRODUCTION</span><span>{pill(reproduction.get('status'))}</span></div>"
                f"<h3>{html.escape(reproduction['title'])}</h3>"
                f"{source_html}"
                f"<p><b>Target:</b> {html.escape(reproduction.get('target', ''))}</p>"
                f"<p><b>Comparison:</b> <code>{html.escape(str(comparison.get('kind', '')))}</code> · "
                f"{html.escape(str(comparison.get('metric', '')))} · tolerance "
                f"<code>{html.escape(str(comparison.get('tolerance', '')))}</code></p>"
                f"{ref_rows}"
                f"<ul class=\"formal-list\">{limitations}</ul></div>"
            )
        reproduction_html = "".join(reproduction_blocks)
    else:
        reproduction_html = '<p class="formal-muted">No reproduction record yet.</p>'

    formal_refs = "".join(
        f"<li><code>{html.escape(item)}</code></li>"
        for item in claim.get("formal_refs", {}).get("theorem_ids", [])
    )
    source_refs = "".join(
        f"<li><code>{html.escape(item)}</code></li>" for item in claim.get("source_refs", [])
    )
    limitations = "".join(f"<li>{html.escape(item)}</li>" for item in claim.get("limitations", []))
    narrative = numerical_narrative(claim, "en")
    narrative_html = (
        f'<section class="formal-section"><div class="formal-section-head"><h2>Narrative</h2>'
        f'<span>what and why</span></div><div class="formal-prose">{render_markdown(narrative)}</div></section>'
        if narrative else ""
    )
    figure_svg = ssh_spectrum_svg(claim, runs) or heisenberg_dmrg_svg(claim, runs) or llg_domain_wall_svg(claim, runs) or co_domain_wall_svg(claim, runs)
    if claim.get("claim_id") == "claim-heisenberg-chain-ground-energy":
        figure_caption = (
            "Left: DMRG and exact ground-state energy versus N. "
            "Right: absolute energy error versus bond dimension at N=10."
        )
    elif claim.get("claim_id") == "claim-llg-domain-wall":
        figure_caption = (
            "Left: relaxed m_z profile at N=128 compared with the analytic tanh wall. "
            "Right: maximum width/energy error versus N."
        )
    elif claim.get("claim_id") == "claim-co-domain-wall":
        figure_caption = (
            "Red open squares: literature values from Moreno et al. (2016), Table II (T = 0 K). "
            "Blue filled circles: this work, the N3.1 LLG kernel rescaled to SI units. "
            "Dashed connectors are guides only; the markers are offset horizontally so both remain visible."
        )
    else:
        figure_caption = (
            "Sorted single-particle eigenvalues at v=0 for M=1 to 4. "
            "Red points are zero modes; blue points are dimer modes."
        )
    figure_reading = ""
    if claim.get("claim_id") == "claim-co-domain-wall":
        figure_reading = (
            "Red open square = literature value from Moreno et al. (2016), Table II. "
            "Blue filled circle = this work, i.e. the N3.1 LLG kernel rescaled to SI units. "
            "The markers are offset horizontally only so both remain visible; the vertical position is the width."
        )
    figure_reading_html = (
        f'<p class="formal-small"><b>How to read:</b> {html.escape(figure_reading)}</p>'
        if figure_reading else ""
    )
    figure_html = (
        f'<section class="formal-section"><div class="formal-section-head"><h2>Figure</h2>'
        f'<span>generated from run data</span></div><figure class="formal-figure">'
        f'{figure_reading_html}'
        f'<div class="formal-figure-scroll">{figure_svg}</div>'
        f'<figcaption>{html.escape(figure_caption)}</figcaption>'
        f'<p class="formal-small">Scroll horizontally if the figure is wider than the screen.</p>'
        f'</figure></section>'
        if figure_svg else ""
    )
    code_html = numerical_code_section(claim, runs)
    feedback_html = feedback_section(claim, "en")
    body = f"""
{page_header(
    "NUMERICAL MODULE · EVIDENCE",
    claim["title"],
    f"{model['title']} · {claim['observable']}",
    [claim["claim_id"], f"{len(runs)} run(s)", f"{len(reproductions)} reproduction(s)"],
)}
<main class="formal-main formal-article">
  <div class="formal-article-actions">
    <a href="/formal/numerics/">← numerical modules</a>
    <a href="/formal/condensed-matter/">chapters</a>
    <a href="/formal/data/en/library/claims/{html.escape(claim['claim_id'])}.json">agent JSON</a>
  </div>
  {numerical_axis_pills(claim)}
  <section class="formal-section">
    <div class="formal-section-head"><h2>Claim</h2><span>{html.escape(claim['regime'])}</span></div>
    <div class="formal-prose">{render_markdown(claim['statement'])}</div>
    <p class="formal-small">Formal theorem refs: {', '.join(f'<code>{html.escape(item)}</code>' for item in claim.get('formal_refs', {}).get('theorem_ids', []))}</p>
    <p class="formal-small">Source refs: {', '.join(f'<code>{html.escape(item)}</code>' for item in claim.get('source_refs', []))}. Source review remains pending.</p>
  </section>
  {narrative_html}
  {figure_html}
  <section class="formal-section">
    <div class="formal-section-head"><h2>Model</h2><span>{html.escape(model['system_type'])}</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><tbody>
      <tr><th>Degrees of freedom</th><td>{html.escape(model['degrees_of_freedom'])}</td></tr>
      <tr><th>Boundary</th><td>{html.escape(model['boundary_conditions'])}</td></tr>
      <tr><th>Regime</th><td>{html.escape(model['regime'])}</td></tr>
      <tr><th>Approximations</th><td>{'; '.join(html.escape(item) for item in model.get('approximations', []))}</td></tr>
    </tbody></table></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>Symbol</th><th>Kind</th><th>Unit</th><th>Description</th></tr></thead><tbody>{parameter_rows}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Method and runs</h2><span>reproducible</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>Run</th><th>Commit</th><th>Status</th><th>Manifest</th></tr></thead><tbody>{''.join(manifest_rows)}</tbody></table></div>
    <p class="formal-small">Entrypoint: <code>{html.escape(runs[0]['code']['entrypoint'] if runs else 'not available')}</code></p>
  </section>
  {code_html}
  <section class="formal-section">
    <div class="formal-section-head"><h2>Results</h2><span>sampled finite sizes</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr>{result_head}</tr></thead><tbody>{result_body}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Validation</h2><span>independent axes</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>Run</th><th>Against</th><th>Metric</th><th>Value</th><th>Tolerance</th><th>Status</th></tr></thead><tbody>{''.join(validation_rows)}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Reproduction</h2><span>analytic / formal comparison</span></div>
    {reproduction_html}
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Outputs</h2><span>content-addressed</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>Path</th><th>SHA-256</th></tr></thead><tbody>{''.join(output_rows)}</tbody></table></div>
  </section>
  {feedback_html}
  <section class="formal-section formal-two-col">
    <div>
      <h2>Limitations</h2>
      <ul class="formal-list">{limitations}</ul>
    </div>
    <div class="formal-callout">
      <b>What this page does not claim</b>
      <p>Numerical agreement is not a Lean proof, source review is not complete, and no thermodynamic-limit or experimental claim is made.</p>
    </div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Formal links</h2><span>separate layer</span></div>
    <ul class="formal-list">{formal_refs}</ul>
    <p><a class="formal-button" href="/formal/status/">formal status →</a></p>
  </section>
</main>
"""
    return page_shell(claim["title"], claim["statement"], body, lang="en")


def load_zh_numerics(library: dict[str, Any] | None) -> dict[str, dict[str, Any]]:
    overlays: dict[str, dict[str, Any]] = {}
    if not library:
        return overlays
    for claim in library["claims"]:
        path = ZH_NUMERICS / f"{claim['page_slug']}.zh.json"
        if path.exists():
            overlays[claim["claim_id"]] = load_json(path)
    return overlays


def numerical_axis_pills_zh(claim: dict[str, Any]) -> str:
    axes = claim.get("status_axes", {})
    labels = [
        ("形式", axes.get("formal_status")),
        ("数值", axes.get("numerical_status")),
        ("复现", axes.get("reproduction_status")),
        ("来源审阅", axes.get("source_review_status")),
        ("证据", axes.get("evidence_status")),
    ]
    good = {"proved", "passed", "quantitative", "cross_checked", "reviewed", "supported", "confirmed"}
    warn = {"pending", "partial", "open", "not_run"}
    bad = {"failed", "flagged"}
    def cls(value: Any) -> str:
        if value in good:
            return "good"
        if value in bad:
            return "bad"
        if value in warn:
            return "warn"
        return "neutral"
    return '<div class="formal-pills">' + "".join(
        f'<span class="formal-pill {cls(value)}">{html.escape(label)}: {html.escape(str(value or "unknown"))}</span>'
        for label, value in labels
    ) + "</div>"


@with_pill_lang("zh")
def render_zh_numerics_index(library: dict[str, Any], overlays: dict[str, dict[str, Any]]) -> str:
    index = library["index"]
    cards = []
    for claim in sorted(library["claims"], key=lambda item: item["claim_id"]):
        overlay = overlays.get(claim["claim_id"], {})
        title = overlay.get("title", claim["title"])
        axes = claim.get("status_axes", {})
        cards.append(
            f'<a class="formal-chapter-card" href="/formal/zh/numerics/{html.escape(claim["page_slug"])}/">'
            f'<div class="formal-card-top"><span>数值模块</span><span>{pill(axes.get("numerical_status"))}</span></div>'
            f'<h3>{html.escape(title)}</h3>'
            f'<p>{html.escape(claim.get("model_title", claim["model_id"]))}</p>'
            f'<div class="formal-card-stats"><span>{len(claim.get("run_refs", []))} 次运行</span>'
            f'<span>{html.escape(axes.get("reproduction_status", "not_attempted"))}</span></div></a>'
        )
    body = f"""
{page_header(
    "数值证据 · N1",
    "数值模块",
    "为选定的形式化主张提供可执行数值证据。数值通过不是证明，也不是物理确认。",
    [f"{index['claim_count']} 个主张", f"{index['run_count']} 次运行", f"{index['model_count']} 个模型"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>证据边界。</strong>
    本层记录 run、validation 和 reproduction；形式状态、数值状态、来源审阅和物理证据仍是分开的轴。
  </div>
  <div class="formal-chapter-grid">{''.join(cards)}</div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>交付包</h2><span>可复现</span></div>
    <p><a class="formal-button" href="{RELEASE_BASE}/loomsciformal-numerics-{SITE_VERSION}.tar.gz">numerical artifact →</a> 包含 schema、library 记录、数值代码、run 输出和数值规范。</p>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Agent 数据</h2><span>机器可读</span></div>
    <div class="formal-agent-grid">
      <a href="/formal/data/en/library/index.json"><b>library/index.json</b><span>数值索引</span></a>
      <a href="/formal/data/en/library/claims.json"><b>claims.json</b><span>主张与状态轴</span></a>
      <a href="/formal/data/en/library/runs.json"><b>runs.json</b><span>run manifests</span></a>
      <a href="/formal/data/en/library/reproductions.json"><b>reproductions.json</b><span>复现记录</span></a>
    </div>
  </section>
</main>
"""
    return page_shell("数值模块", "LoomSci Formal 数值证据模块。", body)


@with_pill_lang("zh")
def render_numerical_page_zh(
    claim: dict[str, Any], library: dict[str, Any], overlay: dict[str, Any]
) -> str:
    model = library["model_by_id"][claim["model_id"]]
    runs = [library["run_by_id"][run_id] for run_id in claim.get("run_refs", [])]
    reproductions = [
        library["reproduction_by_id"][reproduction_id]
        for reproduction_id in claim.get("reproduction_refs", [])
    ]
    labels = overlay.get("labels", {})
    title = overlay.get("title", claim["title"])
    statement = overlay.get("statement", claim["statement"])
    limitations = overlay.get("limitations", claim.get("limitations", []))
    parameter_rows = "".join(
        f"<tr><td><code>{html.escape(str(item.get('symbol', item.get('name', ''))))}</code></td>"
        f"<td>{html.escape(str(item.get('kind', '')))}</td>"
        f"<td>{html.escape(str(item.get('unit', '')))}</td>"
        f"<td>{html.escape(str(item.get('description', '')))}</td></tr>"
        for item in model.get("parameters", [])
    )
    result_head, result_body = numerical_result_table(claim, runs)
    validation_rows = []
    output_rows = []
    manifest_rows = []
    for run in runs:
        for item in run.get("validation", []):
            value = item.get("value")
            value_text = f"{value:.3e}" if isinstance(value, (int, float)) else "n/a"
            validation_rows.append(
                f"<tr><td><code>{html.escape(run['run_id'])}</code></td>"
                f"<td>{html.escape(str(item.get('against', '')))}</td>"
                f"<td>{html.escape(str(item.get('metric', '')))}</td>"
                f"<td>{value_text}</td><td>{item.get('tolerance')}</td>"
                f"<td>{pill(item.get('status'))}</td></tr>"
            )
        for output in run.get("outputs", []):
            output_rows.append(
                f"<tr><td><code>{html.escape(output.get('path', ''))}</code></td>"
                f"<td><code>{html.escape(str(output.get('sha256', ''))[:16])}…</code></td></tr>"
            )
        manifest_rows.append(
            f"<tr><td><code>{html.escape(run['run_id'])}</code></td>"
            f"<td>{html.escape(run['code']['commit'])}</td>"
            f"<td>{pill(run.get('status'))}</td>"
            f'<td><a href="/formal/data/en/library/runs/{html.escape(run["run_id"])}.json">JSON</a></td></tr>'
        )

    reproduction_html = ""
    if reproductions:
        blocks = []
        for reproduction in reproductions:
            comparison = reproduction.get("comparison", {})
            reproduction_limitations = overlay.get(
                "reproduction_limitations", reproduction.get("limitations", [])
            )
            limitations_html = "".join(
                f"<li>{html.escape(str(item))}</li>" for item in reproduction_limitations
            )
            source_html = ""
            for source_id in reproduction.get("source_refs", []):
                source = library.get("source_by_id", {}).get(source_id, {})
                if source:
                    identifiers = source.get("identifiers", {})
                    links = []
                    if identifiers.get("arxiv_id"):
                        links.append(f'<a href="https://arxiv.org/abs/{html.escape(identifiers["arxiv_id"])}" target="_blank" rel="noopener">arXiv:{html.escape(identifiers["arxiv_id"])}</a>')
                    if identifiers.get("doi"):
                        links.append(f'<a href="https://doi.org/{html.escape(identifiers["doi"])}" target="_blank" rel="noopener">DOI</a>')
                    source_html += f'<p><b>来源：</b>{html.escape(source.get("title", source_id))} · {" · ".join(links)}</p>'
                    audit = source.get("technical_audit")
                    if isinstance(audit, dict):
                        source_html += (
                            f'<p class="formal-small"><b>技术审阅：</b>'
                            f'{html.escape(str(audit.get("status", "")))} · '
                            f'{html.escape(str(audit.get("target", "")))} · '
                            f'{html.escape(str(audit.get("date", "")))}。</p>'
                        )
                    reviewer = source.get("reviewer_id")
                    if reviewer:
                        reviewed_at = str(source.get("reviewed_at", "")).split("T")[0]
                        review_target = (audit or {}).get("target", "") if isinstance(audit, dict) else ""
                        reviewer_type = source.get("reviewer_type")
                        if reviewer_type == "agent":
                            reviewer_label = f"Reviewed by Agent {html.escape(str(reviewer))}"
                        elif reviewer_type == "human":
                            reviewer_label = f"Reviewed by {html.escape(str(reviewer))} (human)"
                        else:
                            reviewer_label = f"Reviewed by {html.escape(str(reviewer))}"
                        source_html += (
                            f'<p class="formal-small"><b>{reviewer_label}</b>'
                            f' · {html.escape(str(source.get("review_scope", "")))}'
                            f' · {html.escape(str(review_target))}'
                            f' · {html.escape(reviewed_at)}'
                            f' · {html.escape(str(source.get("review_report_sha256", ""))[:12])}…</p>'
                        )
                else:
                    source_html += f'<p><b>来源：</b><code>{html.escape(source_id)}</code></p>'
            ref_rows = ""
            reference_values = reproduction.get("reference_values", [])
            if reference_values:
                by_n = {
                    int(case["n_sites"]): case
                    for run in runs
                    for case in run.get("results", [])
                }
                rows = []
                for ref in reference_values:
                    n_sites = int(ref["n_sites"])
                    case = by_n.get(n_sites, {})
                    value = case.get("energy")
                    if isinstance(value, (int, float)):
                        diff = abs(float(value) - float(ref["energy"]))
                        rows.append(
                            f"<tr><td>{n_sites}</td><td>{float(ref['energy']):.12f}</td>"
                            f"<td>{float(value):.12f}</td><td>{diff:.3e}</td>"
                            f"<td>{pill('passed' if diff <= float(comparison.get('tolerance', 1e-8)) else 'failed')}</td></tr>"
                        )
                    else:
                        rows.append(f"<tr><td>{n_sites}</td><td>{float(ref['energy']):.12f}</td><td>n/a</td><td>n/a</td><td>{pill('failed')}</td></tr>")
                ref_rows = (
                    '<div class="formal-table-wrap"><table class="formal-table"><thead><tr>'
                    '<th>N</th><th>论文 E</th><th>本 run E</th><th>|ΔE|</th><th>状态</th>'
                    f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
                )
            blocks.append(
                f'<div class="formal-edge-card"><div class="formal-card-top">'
                f'<span>复现</span><span>{pill(reproduction.get("status"))}</span></div>'
                f'<h3>{html.escape(overlay.get("reproduction_title", reproduction["title"]))}</h3>'
                f'{source_html}'
                f'<p><b>目标：</b>{html.escape(overlay.get("reproduction_target", reproduction.get("target", "")))}</p>'
                f'<p><b>比较：</b><code>{html.escape(str(comparison.get("kind", "")))}</code> · '
                f'{html.escape(str(comparison.get("metric", "")))} · 容差 '
                f'<code>{html.escape(str(comparison.get("tolerance", "")))}</code></p>'
                f'{ref_rows}'
                f'<ul class="formal-list">{limitations_html}</ul></div>'
            )
        reproduction_html = "".join(blocks)
    else:
        reproduction_html = '<p class="formal-muted">尚无复现记录。</p>'

    formal_refs = "".join(
        f"<li><code>{html.escape(item)}</code></li>"
        for item in claim.get("formal_refs", {}).get("theorem_ids", [])
    )
    limitations_html = "".join(f"<li>{html.escape(str(item))}</li>" for item in limitations)
    narrative = numerical_narrative(claim, "zh")
    narrative_html = (
        f'<section class="formal-section"><div class="formal-section-head"><h2>说明</h2>'
        f'<span>算什么、为什么</span></div><div class="formal-prose">{render_markdown(narrative)}</div></section>'
        if narrative else ""
    )
    figure_svg = ssh_spectrum_svg(claim, runs) or heisenberg_dmrg_svg(claim, runs) or llg_domain_wall_svg(claim, runs) or co_domain_wall_svg(claim, runs)
    if claim.get("claim_id") == "claim-heisenberg-chain-ground-energy":
        figure_caption = "左：DMRG 与精确对角化的基态能量随 $N$ 变化；右：$N=10$ 时能量误差随 bond dimension 变化。"
    elif claim.get("claim_id") == "claim-llg-domain-wall":
        figure_caption = "左：$N=128$ 时弛豫后的 $m_z$ 剖面与解析 $\\tanh$ 畴壁；右：宽度/能量误差随 $N$ 变化。"
    elif claim.get("claim_id") == "claim-co-domain-wall":
        figure_caption = "红色空心方块：Moreno 等（2016）表 II 的 0 K 文献值；蓝色实心圆点：本工作，即 N3.1 的 LLG 核换算到 SI 单位后的结果。虚线只是引导线；两个标记在水平方向错开，以便同时看见。"
    else:
        figure_caption = "$v=0$ 时 $M=1$ 到 $4$ 的单粒子本征值。红点是零模，蓝点是二聚体模。"
    figure_reading = ""
    if claim.get("claim_id") == "claim-co-domain-wall":
        figure_reading = (
            "红色空心方块 = Moreno 等（2016）表 II 的文献值；"
            "蓝色实心圆点 = 本工作，即把 N3.1 的 LLG 核换算到 SI 单位后的结果。"
            "两个标记只在水平方向错开，以便同时看见；纵向位置才是宽度。"
        )
    figure_reading_html = (
        f'<p class="formal-small"><b>怎么看图：</b>{html.escape(figure_reading)}</p>'
        if figure_reading else ""
    )
    figure_html = (
        f'<section class="formal-section"><div class="formal-section-head"><h2>图</h2>'
        f'<span>由 run 数据生成</span></div><figure class="formal-figure">'
        f'{figure_reading_html}'
        f'<div class="formal-figure-scroll">{figure_svg}</div>'
        f'<figcaption>{figure_caption}</figcaption>'
        f'<p class="formal-small">手机端可横向滚动查看完整图。</p>'
        f'</figure></section>'
        if figure_svg else ""
    )
    code_html = numerical_code_section(claim, runs)
    feedback_html = feedback_section(claim, "zh")
    body = f"""
{page_header(
    "数值模块 · 证据",
    title,
    f"{model['title']} · {overlay.get('observable', claim['observable'])}",
    [claim["claim_id"], f"{len(runs)} 次运行", f"{len(reproductions)} 个复现记录"],
)}
<main class="formal-main formal-article">
  <div class="formal-article-actions">
    <a href="/formal/zh/numerics/">← 数值模块</a>
    <a href="/formal/data/en/library/claims/{html.escape(claim['claim_id'])}.json">agent JSON</a>
  </div>
  {numerical_axis_pills_zh(claim)}
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('claim', '主张'))}</h2><span>{html.escape(claim['regime'])}</span></div>
    <div class="formal-prose">{render_markdown(statement)}</div>
    <p class="formal-small">形式定理：{', '.join(f'<code>{html.escape(item)}</code>' for item in claim.get('formal_refs', {}).get('theorem_ids', []))}</p>
    <p class="formal-small">来源：{', '.join(f'<code>{html.escape(item)}</code>' for item in claim.get('source_refs', []))}。来源审阅仍为 pending。</p>
  </section>
  {narrative_html}
  {figure_html}
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('model', '模型'))}</h2><span>{html.escape(model['system_type'])}</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><tbody>
      <tr><th>自由度</th><td>{html.escape(model['degrees_of_freedom'])}</td></tr>
      <tr><th>边界</th><td>{html.escape(model['boundary_conditions'])}</td></tr>
      <tr><th>区域</th><td>{html.escape(model['regime'])}</td></tr>
      <tr><th>近似</th><td>{'; '.join(html.escape(item) for item in model.get('approximations', []))}</td></tr>
    </tbody></table></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>符号</th><th>类型</th><th>单位</th><th>说明</th></tr></thead><tbody>{parameter_rows}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('method', '方法与运行'))}</h2><span>可复现</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>运行</th><th>Commit</th><th>状态</th><th>Manifest</th></tr></thead><tbody>{''.join(manifest_rows)}</tbody></table></div>
    <p class="formal-small">{html.escape(labels.get('entrypoint', '复现入口'))}：<code>{html.escape(runs[0]['code']['entrypoint'] if runs else 'not available')}</code></p>
  </section>
  {code_html}
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('results', '数值结果'))}</h2><span>有限尺寸抽样</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr>{result_head}</tr></thead><tbody>{result_body}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('validation', '验证'))}</h2><span>分离状态轴</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>运行</th><th>对照</th><th>指标</th><th>值</th><th>容差</th><th>状态</th></tr></thead><tbody>{''.join(validation_rows)}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('reproduction', '复现'))}</h2><span>解析 / 形式比较</span></div>
    {reproduction_html}
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('outputs', '输出'))}</h2><span>内容寻址</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>路径</th><th>SHA-256</th></tr></thead><tbody>{''.join(output_rows)}</tbody></table></div>
  </section>
  {feedback_html}
  <section class="formal-section formal-two-col">
    <div>
      <h2>{html.escape(labels.get('limitations', '限制'))}</h2>
      <ul class="formal-list">{limitations_html}</ul>
    </div>
    <div class="formal-callout">
      <b>{html.escape(labels.get('what_not', '本页不声称什么'))}</b>
      <p>数值一致不是 Lean 证明；来源审阅尚未完成；不声称热力学极限或实验确认。</p>
    </div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>{html.escape(labels.get('formal_links', '形式化链接'))}</h2><span>独立层</span></div>
    <ul class="formal-list">{formal_refs}</ul>
    <p><a class="formal-button" href="/formal/zh/status/">形式化状态 →</a></p>
  </section>
</main>
"""
    return page_shell(title, statement, body)


def load_book_page(slug: str) -> tuple[dict[str, str], str]:
    path = BOOK / f"{slug}.md"
    text = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            _, front_matter, body = parts
            for line in front_matter.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip().strip('"')
    return meta, body


def load_zh_part_page(slug: str, part: str = "part-1") -> tuple[dict[str, str], str]:
    path = ZH / part / f"{slug}.md"
    text = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            _, front_matter, body = parts
            for line in front_matter.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip().strip('"')
    return meta, body


def render_zh_part_page(meta: dict[str, str], body: str, part: str = "part-1") -> str:
    part_config = READING_PARTS.get(part, READING_PARTS["part-1"])
    part_label = part_config.get("label", "第一部分")
    title = meta.get("title", part_label)
    lead = meta.get("lead", "")
    kicker = meta.get("kicker", "C1 中文阅读版")
    content = f"""
{page_header(kicker, title, lead, ["C1 中文优先", "派生英文视图", "source review pending"])}
<main class="formal-main formal-article">
  <div class="formal-article-actions">
    <a href="/formal/zh/{html.escape(part)}/">← {html.escape(part_label)}</a>
    <a href="/formal/zh/condensed-matter/">中文章节</a>
    <a href="/formal/zh/status/">形式化状态 →</a>
  </div>
  <div class="formal-prose formal-book-prose">{render_markdown(body)}</div>
</main>
"""
    return page_shell(title, lead, content, lang="zh-CN")


def render_zh_part_index(
    data: dict[str, Any],
    overlays: dict[str, dict[str, Any]],
    editorial_pages: dict[str, dict[str, Any]] | None = None,
) -> str:
    part_one = sorted(
        (chapter for chapter in data["chapters"].values() if int(chapter.get("part", 0)) == 1),
        key=lambda chapter: int(chapter.get("order", 0)),
    )
    chapter_cards = "".join(chapter_card_zh(chapter, data, overlays) for chapter in part_one)
    stored = (editorial_pages or {}).get("zh-part-1-overview")
    if stored:
        title = stored["title"]
        lead = stored["lead"]
        overview_body = stored["body_markdown"]
    else:
        overview_meta, overview_body = load_zh_part_page("overview")
        title = overview_meta.get("title", "第一部分 — 自旋与有限系统")
        lead = overview_meta.get("lead", "三个小模型，让后面的书都可检查。")
    body = f"""
{page_header(
    "C1 中文阅读版 · 第一部分",
    title,
    lead,
    [f"{len(part_one)} 章", "习题集 1", "实验 1"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>C1 中文优先。</strong> 中文是第一人类阅读视图；英文是派生视图，可以滞后或只覆盖片段。事实层只有一套，所有页面使用同一组 ID 和状态轴。
  </div>
  <div class="formal-prose formal-book-prose">{render_markdown(overview_body)}</div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>章节目录</h2><span>按顺序阅读</span></div>
    <div class="formal-chapter-grid">{chapter_cards}</div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>练习与代码</h2><span>C1 教学层</span></div>
    <div class="formal-chapter-grid">
      <a class="formal-chapter-card" href="/formal/zh/part-1/problem-set-1/">
        <div class="formal-card-top"><span>习题集 1</span><span>C1 中文</span></div>
        <h3>自旋、二聚体与三角形</h3>
        <p>解析、数值、形式化和来源边界练习。</p>
        <div class="formal-card-stats"><span>5 个问题</span><span>三层难度</span><span>提示</span></div>
      </a>
      <a class="formal-chapter-card" href="/formal/zh/part-1/lab-1/">
        <div class="formal-card-top"><span>实验 1</span><span>教学实验</span></div>
        <h3>二聚体与三角形的精确对角化</h3>
        <p>运行小型自旋 ED 代码，并与解析谱比较。</p>
        <div class="formal-card-stats"><span>2 个模型</span><span>8 个态</span><span>不是 claim</span></div>
      </a>
    </div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>本部分检验什么</h2>
      <ul class="formal-list">
        <li>中文优先的阅读顺序是否清晰；</li>
        <li>定义、定理、习题和代码是否指向同一事实层；</li>
        <li>形式化细节能否按需展开；</li>
        <li>教学实验是否明确不冒充 numerical claim。</li>
      </ul>
    </div>
    <div class="formal-callout">
      <b>边界</b>
      <p>英文人类版尚未开放。本页不改变任何定理、run 或来源状态。</p>
    </div>
  </section>
</main>
"""
    return page_shell(title, lead, body, lang="zh-CN")


def render_zh_part_two_index(
    data: dict[str, Any],
    overlays: dict[str, dict[str, Any]],
    editorial_pages: dict[str, dict[str, Any]] | None = None,
) -> str:
    part = READING_PARTS["part-2"]
    chapters = [data["chapters"][chapter_id] for chapter_id in part["chapter_ids"] if chapter_id in data["chapters"]]
    chapter_cards = "".join(chapter_card_zh(chapter, data, overlays) for chapter in chapters)
    stored = (editorial_pages or {}).get("zh-part-2-overview")
    if stored:
        title = stored["title"]
        lead = stored["lead"]
        overview_body = stored["body_markdown"]
    else:
        overview_meta, overview_body = load_zh_part_page("overview", "part-2")
        title = overview_meta.get("title", part["title"])
        lead = overview_meta.get("lead", "")
    body = f"""
{page_header(
    "C1 中文阅读版 · 第二部分",
    title,
    lead,
    [f"{len(chapters)} 章", "习题集 2", "实验 2"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>C1 中文优先。</strong> 本部分从占据数出发，进入有限 Fock 空间和 SSH 二次量子化。事实层只有一套，页面与数值证据使用同一组 ID。
  </div>
  <div class="formal-prose formal-book-prose">{render_markdown(overview_body)}</div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>章节目录</h2><span>按顺序阅读</span></div>
    <div class="formal-chapter-grid">{chapter_cards}</div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>练习与代码</h2><span>C1 教学层</span></div>
    <div class="formal-chapter-grid">
      <a class="formal-chapter-card" href="/formal/zh/part-2/problem-set-2/">
        <div class="formal-card-top"><span>习题集 2</span><span>C1 中文</span></div>
        <h3>费米子、Fock 空间与 SSH</h3>
        <p>CAR、粒子数、二次量子化与谱比较。</p>
        <div class="formal-card-stats"><span>5 个问题</span><span>三层难度</span><span>提示</span></div>
      </a>
      <a class="formal-chapter-card" href="/formal/zh/part-2/lab-2/">
        <div class="formal-card-top"><span>实验 2</span><span>教学实验</span></div>
        <h3>Fock 空间与 SSH 二次量子化</h3>
        <p>构造占据基、验证 CAR，并检查一粒子扇区。</p>
        <div class="formal-card-stats"><span>4 个模式</span><span>16 个态</span><span>不是 claim</span></div>
      </a>
    </div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>本部分检验什么</h2>
      <ul class="formal-list">
        <li>占据基与费米子符号是否一致；</li>
        <li>CAR 是否在有限矩阵中成立；</li>
        <li>一粒子扇区是否回到单粒子 SSH 谱；</li>
        <li>教学实验是否明确不冒充 numerical claim。</li>
      </ul>
    </div>
    <div class="formal-callout">
      <b>边界</b>
      <p>本部分不建立热力学极限，不引入材料参数，也不改变来源审阅状态。</p>
    </div>
  </section>
</main>
"""
    return page_shell(title, lead, body, lang="zh-CN")


def render_zh_part_three_index(
    data: dict[str, Any],
    overlays: dict[str, dict[str, Any]],
    editorial_pages: dict[str, dict[str, Any]] | None = None,
) -> str:
    part = READING_PARTS["part-3"]
    chapters = [
        data["chapters"][chapter_id]
        for chapter_id in part["chapter_ids"]
        if chapter_id in data["chapters"]
    ]
    stored = (editorial_pages or {}).get("zh-part-3-overview")
    if stored:
        title = stored["title"]
        lead = stored["lead"]
        overview_body = stored["body_markdown"]
    else:
        overview_meta, overview_body = load_zh_part_page("overview", "part-3")
        title = overview_meta.get("title", part["title"])
        lead = overview_meta.get("lead", "")
    sections_html = []
    for anchor, heading, chapter_ids in part["sections"]:
        section_cards = "".join(
            chapter_card_zh(data["chapters"][chapter_id], data, overlays)
            for chapter_id in chapter_ids
            if chapter_id in data["chapters"]
        )
        sections_html.append(
            f'''<section class="formal-section" id="{html.escape(anchor)}">
    <div class="formal-section-head"><h2>{html.escape(heading)}</h2><span>{len(chapter_ids)} 章</span></div>
    <div class="formal-chapter-grid">{section_cards}</div>
  </section>'''
        )
    body = f"""
{page_header(
    "C1 中文阅读版 · 第三部分",
    title,
    lead,
    [f"{len(chapters)} 章", "习题集 3", "实验 3"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>C1 中文优先。</strong> 本部分从 SSH 开链走到统一偶数长度链，再把手征对称性、零模计数和二聚体 Fock 块连成一条有限维阅读路径。事实层只有一套，页面与教学实验使用同一组 ID。
  </div>
  <div class="formal-prose formal-book-prose">{render_markdown(overview_body)}</div>
  {''.join(sections_html)}
  <section class="formal-section">
    <div class="formal-section-head"><h2>练习与代码</h2><span>C1 教学层</span></div>
    <div class="formal-chapter-grid">
      <a class="formal-chapter-card" href="/formal/zh/part-3/problem-set-3/">
        <div class="formal-card-top"><span>习题集 3</span><span>C1 中文</span></div>
        <h3>SSH 链、对称性、零模与二聚体分解</h3>
        <p>手征配对、零模计数、二聚体 Fock 块与证据边界。</p>
        <div class="formal-card-stats"><span>5 个问题</span><span>三层难度</span><span>提示</span></div>
      </a>
      <a class="formal-chapter-card" href="/formal/zh/part-3/lab-3/">
        <div class="formal-card-top"><span>实验 3</span><span>教学实验</span></div>
        <h3>SSH 链的谱、零模与手征检查</h3>
        <p>运行六格点谱、手征残差、零模计数和局域 Fock 块实验。</p>
        <div class="formal-card-stats"><span>6 个格点</span><span>64 个 Fock 态</span><span>不是 claim</span></div>
      </a>
    </div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>本部分检验什么</h2>
      <ul class="formal-list">
        <li>手征残差和谱配对是否在有限矩阵中成立；</li>
        <li>零模计数和边缘局域化是否一致；</li>
        <li>二聚体谱与局域 Fock 块是否分清单粒子和多体；</li>
        <li>教学实验是否明确不冒充 numerical claim。</li>
      </ul>
    </div>
    <div class="formal-callout">
      <b>边界</b>
      <p>本部分不建立热力学极限、绕数或体-边对应，也不声称所有全局乘积态的张量积分解和能量可加性已经证明；机制来源审阅仍为 pending。</p>
    </div>
  </section>
</main>
"""
    return page_shell(title, lead, body, lang="zh-CN")


def render_zh_navigation(chapter: dict[str, Any], data: dict[str, Any], overlays: dict[str, dict[str, Any]]) -> str:
    chapters = sorted(
        data["chapters"].values(),
        key=lambda item: int(item.get("order", 0)),
    )
    position = next(
        (index for index, item in enumerate(chapters) if item["chapter_id"] == chapter["chapter_id"]),
        -1,
    )
    next_chapter = chapters[position + 1] if 0 <= position < len(chapters) - 1 else None
    if next_chapter:
        continue_html = (
            f'<a class="formal-button" href="/formal/zh/condensed-matter/{html.escape(next_chapter["slug"])}/">'
            f'下一章：{html.escape(next_chapter["title"])} →</a>'
        )
    else:
        continue_html = (
            '<a class="formal-button" href="/formal/zh/condensed-matter/">'
            "返回章节目录 →</a>"
        )

    cards: list[str] = []

    def add_card(href: str, kind: str, title: str, intro: str) -> None:
        cards.append(
            f'<a class="formal-chapter-card" href="{html.escape(href)}">'
            f'<div class="formal-card-top"><span>{html.escape(kind)}</span><span>跳转</span></div>'
            f"<h3>{html.escape(title)}</h3>"
            f"<p>{html.escape(intro)}</p>"
            "</a>"
        )

    mechanism = data["mechanism_by_id"].get(chapter["chapter_id"], {})
    mechanism_overlay = zh_overlay(overlays, chapter["chapter_id"])
    add_card(
        f'/formal/zh/mechanisms/{chapter["chapter_id"]}/',
        "机制卡",
        mechanism_overlay.get("mechanism_title", mechanism.get("title", chapter["chapter_id"])),
        "对象、定律、Lean 映射与组合边",
    )
    part_key = next(
        (
            key
            for key, part in READING_PARTS.items()
            if chapter["chapter_id"] in part["chapter_ids"]
        ),
        None,
    )
    if part_key == "part-1":
        add_card(
            "/formal/zh/part-1/",
            "第一部分",
            "自旋与有限系统",
            "阅读顺序、习题集与教学实验",
        )
        add_card(
            "/formal/zh/part-1/problem-set-1/",
            "习题集 1",
            "自旋、二聚体与三角形",
            "解析、数值与形式化练习",
        )
        add_card(
            "/formal/zh/part-1/lab-1/",
            "实验 1",
            "二聚体与三角形的精确对角化",
            "一段可运行的教学代码",
        )
    elif part_key == "part-2":
        add_card(
            "/formal/zh/part-2/",
            "第二部分",
            "费米子与 Fock 空间",
            "占据数、CAR 与二次量子化",
        )
        add_card(
            "/formal/zh/part-2/problem-set-2/",
            "习题集 2",
            "费米子、Fock 空间与 SSH",
            "CAR、粒子数与谱比较",
        )
        add_card(
            "/formal/zh/part-2/lab-2/",
            "实验 2",
            "Fock 空间与 SSH 二次量子化",
            "一段可运行的教学代码",
        )
    elif part_key == "part-3":
        add_card(
            "/formal/zh/part-3/",
            "第三部分",
            "SSH 链：对称性、零模与二聚体分解",
            "从开链到二聚体 Fock 块",
        )
        add_card(
            "/formal/zh/part-3/problem-set-3/",
            "习题集 3",
            "SSH 链、对称性、零模与二聚体分解",
            "手征、零模与块谱练习",
        )
        add_card(
            "/formal/zh/part-3/lab-3/",
            "实验 3",
            "SSH 链的谱、零模与手征检查",
            "一段可运行的教学代码",
        )
    add_card(
        "/formal/zh/condensed-matter/",
        "章节目录",
        "全部章节",
        "按顺序浏览 21 章",
    )
    add_card(
        "/formal/zh/status/",
        "形式化状态",
        "定理 → Lean",
        "形式状态、陈述审计与来源审阅分开查看",
    )
    cards = cards[:6]
    return f"""
<section class="formal-section formal-book-nav">
  <div class="formal-section-head"><h2>继续阅读</h2><span>下一章与相关页面</span></div>
  <p>{continue_html}</p>
  <div class="formal-chapter-grid">{''.join(cards)}</div>
</section>
"""


def render_book_page(meta: dict[str, str], body: str) -> str:
    title = meta.get("title", "LoomSci Formal")
    lead = meta.get("lead", "")
    kicker = meta.get("kicker", "E1 READING EDITION")
    content = f"""
{page_header(kicker, title, lead, ["E1 Part I pilot", "English canonical", "source review pending"])}
<main class="formal-main formal-article">
  <div class="formal-article-actions">
    <a href="/formal/book/">← Part I reader</a>
    <a href="/formal/condensed-matter/">all chapters</a>
    <a href="/formal/status/">formal status →</a>
  </div>
  <div class="formal-prose formal-book-prose">{render_markdown(body)}</div>
</main>
"""
    return page_shell(title, lead, content, lang="en")


def book_resource_cards() -> str:
    return """
<a class="formal-chapter-card" href="/formal/book/problem-set-1/">
  <div class="formal-card-top"><span>PROBLEM SET 1</span><span>E1 pilot</span></div>
  <h3>Spins, dimers, and a triangle</h3>
  <p>Analytic, numerical, formal, and source-boundary exercises for Part I.</p>
  <div class="formal-card-stats"><span>5 problems</span><span>3 tiers</span><span>hints</span></div>
</a>
<a class="formal-chapter-card" href="/formal/book/lab-1/">
  <div class="formal-card-top"><span>LAB 1</span><span>teaching lab</span></div>
  <h3>Exact diagonalization of the dimer and triangle</h3>
  <p>Run the small spin ED code and compare the spectra with the analytic results.</p>
  <div class="formal-card-stats"><span>2 models</span><span>8 states</span><span>not a claim</span></div>
</a>
"""


def render_book_index(data: dict[str, Any]) -> str:
    part_one = sorted(
        (chapter for chapter in data["chapters"].values() if int(chapter.get("part", 0)) == 1),
        key=lambda chapter: int(chapter.get("order", 0)),
    )
    chapter_cards = "".join(chapter_card(chapter, data) for chapter in part_one)
    body = f"""
{page_header(
    "E1 READING EDITION · PART I",
    "Spins and finite systems",
    "A three-chapter reader that turns the fact layer into a route: spin algebra, the Heisenberg dimer, and the symmetric three-spin triangle.",
    [f"{len(part_one)} chapters", "Problem Set 1", "Lab 1"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>E1 pilot.</strong> This is the first English reading edition. It uses the existing canonical chapter bodies and IDs; it does not duplicate the fact layer. Source review remains pending.
  </div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Chapters</h2><span>read in order</span></div>
    <div class="formal-chapter-grid">{chapter_cards}</div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Part I resources</h2><span>practice and code</span></div>
    <div class="formal-chapter-grid">{book_resource_cards()}</div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>What this pilot tests</h2>
      <ul class="formal-list">
        <li>a readable chapter order over existing mechanism cards;</li>
        <li>reading mode with formal details one click away;</li>
        <li>one problem set and one teaching lab per part;</li>
        <li>explicit literature/computed semantics in numerical figures.</li>
      </ul>
    </div>
    <div class="formal-callout">
      <b>What this does not claim</b>
      <p>This is not the complete E1 edition. It does not change any theorem, run, or source-review status. It is a pilot for the writing system.</p>
    </div>
  </section>
</main>
"""
    return page_shell("E1 Part I — Spins and finite systems", "English reading edition pilot.", body, lang="en")


def render_book_nav(chapter: dict[str, Any]) -> str:
    if int(chapter.get("part", 0)) != 1:
        return ""
    return f"""
<section class="formal-section formal-book-nav">
  <div class="formal-section-head"><h2>Part I reader</h2><span>E1 pilot</span></div>
  <p>This chapter belongs to the first English reading-edition pilot. The part overview, problem set, and teaching lab share the same chapter IDs.</p>
  <p><a class="formal-button" href="/formal/book/">Part I overview →</a>
  <a class="formal-button" href="/formal/book/problem-set-1/">Problem Set 1 →</a>
  <a class="formal-button" href="/formal/book/lab-1/">Lab 1 →</a></p>
</section>
"""


def render_home(data: dict[str, Any]) -> str:
    index = data["index"]
    _chapters, theorem_count, declaration_count = data_counts(data)
    chapters = [data["chapters"][c["chapter_id"]] for c in index["chapters"]]
    cards = "".join(chapter_card(chapter, data) for chapter in chapters)
    body = f"""
{page_header(
    "LOOMSCI · FORMAL",
    "凝聚态与磁学形式化讲义",
    "从自旋代数开始，一本可以运行、可以检查的凝聚态讲义。这里展示当前已经形式化的定义、定理、机制卡和 Lean 对应关系。",
    ["E0 full preview", "E1 Part I pilot", f"content {index['updated_at']}"],
)}
<main class="formal-main">
  {stats_html(data)}
  <section class="formal-section">
    <div class="formal-section-head"><h2>阅读路径</h2><span>Spin → dimer → triangle</span></div>
    <div class="formal-chapter-grid">{cards}</div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>当前证明了什么</h2>
      <p>{theorem_count} 个定理编号全部为 <code>proved</code>，陈述映射审计为 <code>passed</code>；{declaration_count} 个 Lean 声明只依赖三条标准公理。</p>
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
      <a href="/formal/data/en/theorems.json"><b>theorems.json</b><span>{theorem_count} 个 theorem</span></a>
      <a href="/formal/data/en/mechanisms.json"><b>mechanisms.json</b><span>定律与 Lean 映射</span></a>
    </div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Numerical evidence</h2><span>N1 vertical slice</span></div>
    <p><a class="formal-button" href="/formal/numerics/">SSH exact diagonalization →</a> 一个可运行的数值证据页：模型、run manifest、验证、复现命令和 agent JSON。</p>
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
      <b>E1 Part I pilot</b>
      <p>The first English reading edition is now at <a href="/formal/book/">/formal/book/</a>: three chapters, Problem Set 1, and Lab 1.</p>
      <p><a href="/formal/book/">Open the reader →</a></p>
    </div>
  </section>
</main>
"""
    return page_shell(
        "凝聚态与磁学形式化讲义",
        "LoomSci Formal 的人类预览与 agent 数据入口。",
        body,
        lang="en",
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
    decl_html = render_declarations(declarations, "Scroll horizontally")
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
    <div><b>Lean</b> {decl_html}</div>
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
    view_switch = """
  <div class="formal-view-switch" role="group" aria-label="Reading mode">
    <button type="button" data-formal-view="reading">Reading</button>
    <button type="button" data-formal-view="formal">Formal details</button>
  </div>
"""
    reading_note = """
  <div class="formal-reading-note formal-reading-only">
    Reading mode: formal cards are collapsed. <a href="?view=formal">View formal details →</a>
  </div>
"""
    view_script = """
<script>
(function(){
  var key = 'loomsci-formal-view';
  var body = document.body;
  var buttons = Array.prototype.slice.call(document.querySelectorAll('[data-formal-view]'));
  function apply(view, persist) {
    var reading = view !== 'formal';
    body.classList.toggle('formal-reading', reading);
    buttons.forEach(function(button){
      var on = button.getAttribute('data-formal-view') === (reading ? 'reading' : 'formal');
      button.classList.toggle('active', on);
      button.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (persist) { try { localStorage.setItem(key, reading ? 'reading' : 'formal'); } catch (e) {} }
    var url = new URL(window.location.href);
    if (reading) { url.searchParams.delete('view'); }
    else { url.searchParams.set('view', 'formal'); }
    history.replaceState(null, '', url);
  }
  var query = new URLSearchParams(window.location.search).get('view');
  var saved = null;
  try { saved = localStorage.getItem(key); } catch (e) {}
  apply(query || saved || 'reading', false);
  buttons.forEach(function(button){
    button.addEventListener('click', function(){
      apply(button.getAttribute('data-formal-view'), true);
    });
  });
})();
</script>
"""
    body = f"""
{page_header(
    f"CHAPTER {int(chapter.get('order', 0)):02d} · {chapter.get('part_title', '')}",
    chapter["title"],
    intro,
    [chapter.get("subtitle", ""), f"{len(chapter.get('theorems', []))} theorem IDs", f"{len(declarations)} Lean declarations"],
)}
<main class="formal-main formal-article">
  {view_switch}
  <div class="formal-article-actions">
    <a href="/formal/condensed-matter/">← chapters</a>
    <a href="/formal/book/">Part I reader</a>
    <a href="/formal/status/">formal status →</a>
    <a href="/formal/data/en/condensed-matter/{html.escape(chapter['slug'])}.json">agent JSON</a>
  </div>
  {reading_note}
  <div class="formal-callout formal-callout-top formal-formal-only">
    <b>Reading note</b>
    <p>This is the English canonical chapter. Formal status is controlled by the Lean declarations, not by this page's styling.</p>
  </div>
  {''.join(parts)}
  {render_book_nav(chapter)}
  <section class="formal-section formal-formal-only">
    <div class="formal-section-head"><h2>Continue</h2><span>composition</span></div>
    <p><a href="/formal/mechanisms/{html.escape(chapter['chapter_id'])}/">Open the mechanism card: objects, laws, Lean mapping, and composition edges →</a></p>
  </section>
</main>
{view_script}
"""
    return page_shell(
        chapter["title"],
        chapter.get("subtitle", ""),
        body,
        body_class="formal-reading",
        lang="en",
    )


def stats_html_zh(data: dict[str, Any]) -> str:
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
  <div><b>{len(chapters)}</b><span>章</span></div>
  <div><b>{len(theorems)}</b><span>定理编号</span></div>
  <div><b>{len(declarations)}</b><span>Lean 声明</span></div>
  <div><b>{proved}</b><span>已证明</span></div>
  <div><b>{len(AXIOMS)}</b><span>允许公理</span></div>
  <div><b>{edges}</b><span>typed 组合边</span></div>
</section>
<div class="formal-note">
  <strong>C1 中文完整版。</strong> 章节正文、定义、定理、习题和状态说明均为中文；
  公式由 MathJax 渲染。机器可读的 theorem ID、Lean 声明和 agent JSON 仍保持英文 canonical。
  <span class="formal-inline-status">{review_pending} 个机制仍待 source review。</span>
</div>
"""


def chapter_card_zh(chapter: dict[str, Any], data: dict[str, Any], overlays: dict[str, dict[str, Any]]) -> str:
    overlay = zh_overlay(overlays, chapter["chapter_id"])
    mechanism = data["mechanism_by_id"].get(chapter["chapter_id"], {})
    laws = mechanism.get("laws", [])
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    title = overlay.get("title", chapter["title"])
    subtitle = overlay.get("subtitle", chapter.get("subtitle", ""))
    part_key = reading_part_for_chapter(chapter["chapter_id"])
    if part_key:
        part_title = READING_PARTS[part_key].get("label", overlay.get("part_title", chapter.get("part_title", "")))
    else:
        part_title = overlay.get("part_title", chapter.get("part_title", ""))
    return f"""
<a class="formal-chapter-card" href="/formal/zh/condensed-matter/{chapter['slug']}/">
  <div class="formal-card-top"><span>第 {int(chapter.get('order', 0)):02d} 章</span><span>{html.escape(part_title)}</span></div>
  <h3>{html.escape(title)}</h3>
  <p>{html.escape(subtitle)}</p>
  <div class="formal-card-stats">
    <span>{len(chapter.get('theorems', []))} 个定理编号</span>
    <span>{len(declarations)} 个 Lean 声明</span>
    <span>{chapter.get('reading_minutes', '—')} 分钟</span>
  </div>
</a>
"""


def render_definition_zh(definition: dict[str, Any], overlay: dict[str, Any]) -> str:
    body = overlay.get("definitions", {}).get(definition["id"], definition.get("body_markdown", ""))
    return f"""
<article class="formal-def" id="{html.escape(definition['id'])}">
  <div class="formal-card-top"><span>定义</span><code>{html.escape(definition['id'])}</code></div>
  <div class="formal-prose">{render_markdown(body)}</div>
  <div class="formal-card-foot">Lean 文件：<code>{html.escape(definition.get('lean_target', ''))}</code></div>
</article>
"""


@with_pill_lang("zh")
def render_theorem_zh(theorem: dict[str, Any], data: dict[str, Any], overlay: dict[str, Any]) -> str:
    mechanism, law = data["law_by_id"].get(theorem["id"], ({}, {}))
    declarations = law.get("lean_declarations", []) if law else []
    decl_html = render_declarations(declarations)
    assumptions = overlay.get("theorem_assumptions", {}).get(
        theorem["id"], theorem.get("assumptions") or []
    )
    assumption_html = "".join(f"<li>{inline(str(item))}</li>" for item in assumptions)
    statement = overlay.get("theorems", {}).get(
        theorem["id"], theorem.get("statement_markdown", "")
    )
    source_review = mechanism.get("source_review_status", "pending")
    return f"""
<article class="formal-theorem" id="{html.escape(theorem['id'])}">
  <div class="formal-card-top"><span>定理</span><code>{html.escape(theorem['id'])}</code></div>
  <div class="formal-pills">
    {pill(theorem.get('formal_status'))}
    {pill(theorem.get('statement_audit'))}
    {pill(source_review)}
  </div>
  <div class="formal-prose">{render_markdown(statement)}</div>
  <div class="formal-card-foot">
    <div><b>Lean</b> {decl_html}</div>
    <div><b>文件</b> <code>{html.escape(theorem.get('lean_file', ''))}</code></div>
  </div>
  <details class="formal-details"><summary>假设与边界</summary><ul>{assumption_html}</ul></details>
</article>
"""


def render_exercises_zh(chapter: dict[str, Any], overlay: dict[str, Any]) -> str:
    answers = {a["for"]: a for a in chapter.get("answers", [])}
    cards = []
    for exercise in chapter.get("exercises", []):
        answer = answers.get(exercise["id"])
        body = overlay.get("exercises", {}).get(exercise["id"], exercise.get("body_markdown", ""))
        answer_body = (
            overlay.get("answers", {}).get(answer["for"], answer.get("body_markdown", ""))
            if answer
            else ""
        )
        answer_html = (
            f'<details class="formal-details"><summary>参考答案</summary>'
            f'<div class="formal-prose">{render_markdown(answer_body)}</div></details>'
            if answer
            else ""
        )
        cards.append(
            f'<article class="formal-exercise" id="{html.escape(exercise["id"])}">'
            f'<div class="formal-card-top"><span>习题</span><code>{html.escape(exercise["id"])}</code></div>'
            f'<div class="formal-prose">{render_markdown(body)}</div>'
            f"{answer_html}</article>"
        )
    return "".join(cards)


def render_chapter_zh(
    chapter: dict[str, Any], data: dict[str, Any], overlays: dict[str, dict[str, Any]]
) -> str:
    overlay = zh_overlay(overlays, chapter["chapter_id"])
    mechanism = data["mechanism_by_id"].get(chapter["chapter_id"], {})
    laws = mechanism.get("laws", [])
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    title = overlay.get("title", chapter["title"])
    subtitle = overlay.get("subtitle", chapter.get("subtitle", ""))
    lead = overlay.get("lead", subtitle)
    part_key = reading_part_for_chapter(chapter["chapter_id"])
    if part_key:
        part_title = READING_PARTS[part_key].get("label", overlay.get("part_title", chapter.get("part_title", "")))
    else:
        part_title = overlay.get("part_title", chapter.get("part_title", ""))
    section_titles = overlay.get("section_titles", {})
    section_bodies = overlay.get("sections", {})
    enable_view_toggle = True
    view_switch = ""
    reading_note = ""
    view_script = ""
    if enable_view_toggle:
        view_switch = """
  <div class="formal-view-switch" role="group" aria-label="阅读模式">
    <button type="button" data-formal-view="reading">阅读模式</button>
    <button type="button" data-formal-view="formal">形式化模式</button>
  </div>
"""
        reading_note = """
  <div class="formal-reading-note formal-reading-only">
    当前为阅读模式，形式化细节已隐藏。
    <a href="?view=formal">查看形式化细节 →</a>
  </div>
"""
        view_script = """
<script>
(function(){
  var key = 'loomsci-formal-view';
  var body = document.body;
  var buttons = Array.prototype.slice.call(document.querySelectorAll('[data-formal-view]'));
  function apply(view, persist) {
    var reading = view !== 'formal';
    body.classList.toggle('formal-reading', reading);
    buttons.forEach(function(button){
      var on = button.getAttribute('data-formal-view') === (reading ? 'reading' : 'formal');
      button.classList.toggle('active', on);
      button.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (persist) { try { localStorage.setItem(key, reading ? 'reading' : 'formal'); } catch (e) {} }
    var url = new URL(window.location.href);
    if (reading) { url.searchParams.delete('view'); }
    else { url.searchParams.set('view', 'formal'); }
    history.replaceState(null, '', url);
  }
  var query = new URLSearchParams(window.location.search).get('view');
  var saved = null;
  try { saved = localStorage.getItem(key); } catch (e) {}
  apply(query || saved || 'reading', false);
  buttons.forEach(function(button){
    button.addEventListener('click', function(){
      apply(button.getAttribute('data-formal-view'), true);
    });
  });
})();
</script>
"""
    parts: list[str] = []
    for section in chapter.get("sections", []):
        heading = section_titles.get(section["id"], section.get("heading") or section["id"])
        body = section_bodies.get(section["id"], section.get("body_markdown", ""))
        if section.get("heading") == "Definitions":
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                + "".join(render_definition_zh(d, overlay) for d in chapter.get("definitions", []))
                + "</section>"
            )
        elif section.get("heading") == "Theorems":
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                + "".join(render_theorem_zh(t, data, overlay) for t in chapter.get("theorems", []))
                + "</section>"
            )
        elif section.get("heading") == "Exercises":
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                + render_exercises_zh(chapter, overlay)
                + "</section>"
            )
        elif section.get("heading") == "Answers":
            continue
        elif body:
            parts.append(
                f'<section class="formal-section" id="{html.escape(section["id"])}">'
                f"<h2>{html.escape(heading)}</h2>"
                f'<div class="formal-prose">{render_markdown(body)}</div>'
                "</section>"
            )
    body = f"""
{page_header(
    f"第 {int(chapter.get('order', 0)):02d} 章 · {part_title}",
    title,
    lead,
    [subtitle, f"{len(chapter.get('theorems', []))} 个定理编号", f"{len(declarations)} 个 Lean 声明"],
)}
<main class="formal-main formal-article">
  {view_switch}
  <div class="formal-article-actions">
    <a href="/formal/zh/condensed-matter/">← 章节列表</a>
    <a href="/formal/zh/status/">形式化状态 →</a>
    <a href="/formal/data/en/condensed-matter/{html.escape(chapter['slug'])}.json">agent JSON</a>
  </div>
  {reading_note}
  <div class="formal-callout formal-callout-top formal-formal-only">
    <b>阅读提示</b>
    <p>本页是 C1 中文人类版；定理编号、形式状态和 Lean 声明与英文 canonical 共用同一套数据。公式由 MathJax 渲染。</p>
  </div>
  {''.join(parts)}
  {render_zh_navigation(chapter, data, overlays)}
  <section class="formal-section formal-formal-only">
    <div class="formal-section-head"><h2>继续</h2><span>composition</span></div>
    <p><a href="/formal/zh/mechanisms/{html.escape(chapter['chapter_id'])}/">查看本章机制卡：对象、定律、Lean 映射与组合边 →</a></p>
  </section>
</main>
{view_script}
"""
    return page_shell(
        title,
        subtitle,
        body,
        body_class="formal-reading" if enable_view_toggle else "",
    )


def load_knowledge_cards_files() -> list[dict[str, Any]]:
    """Fallback reader for builds that do not pass a fact database."""
    cards: list[dict[str, Any]] = []
    cards_dir = ROOT / "library" / "knowledge_cards"
    if not cards_dir.exists():
        return cards
    zh_dir = ZH / "knowledge_cards"
    for path in sorted(cards_dir.glob("*.json")):
        card = json.loads(path.read_text(encoding="utf-8"))
        zh_path = zh_dir / f"{card['card_id']}.zh.json"
        if zh_path.exists():
            overlay = json.loads(zh_path.read_text(encoding="utf-8"))
            if overlay.get("title"):
                card["title_zh"] = overlay["title"]
            if overlay.get("summary_markdown"):
                card["summary_markdown_zh"] = overlay["summary_markdown"]
        cards.append(card)
    cards.sort(
        key=lambda item: (str(item.get("entered_at", "")), item.get("card_id", "")),
        reverse=True,
    )
    return cards


def _knowledge_card_item_zh(card: dict[str, Any]) -> str:
    title = card.get("title_zh") or card.get("title") or card["card_id"]
    summary = card.get("summary_markdown_zh") or card.get("summary_markdown") or ""
    entered = str(card.get("entered_at", ""))
    kind = str(card.get("kind", ""))
    domain = str(card.get("domain", ""))
    return """<article class="formal-feed-item">
      <div class="formal-feed-meta"><span class="formal-feed-kind">%s</span><time datetime="%s">%s</time></div>
      <h3>%s</h3>
      <p>%s</p>
      <p class="formal-small"><code>%s</code> · %s</p>
    </article>""" % (
        html.escape(kind),
        html.escape(entered),
        html.escape(entered[:10]),
        html.escape(str(title)),
        html.escape(str(summary)),
        html.escape(str(card["card_id"])),
        html.escape(domain),
    )


def render_knowledge_feed_zh(
    knowledge_cards: list[dict[str, Any]],
    limit: int | None = HOME_KNOWLEDGE_FEED_LIMIT,
) -> str:
    if not knowledge_cards:
        return ""
    total = len(knowledge_cards)
    shown = knowledge_cards if limit is None else knowledge_cards[:limit]
    items = "".join(_knowledge_card_item_zh(card) for card in shown)
    more = (
        f'<p class="formal-small"><a class="formal-button" href="/formal/zh/knowledge-cards/">'
        f'查看全部知识卡（共 {total} 张，每页 30 条）→</a></p>'
    )
    return """
  <section class="formal-section" id="knowledge-feed">
    <div class="formal-section-head"><h2>知识卡信息流</h2><span>按入库时间倒序 · 与教材式目录互补</span></div>
    <p class="formal-small">这里展示最新 6 张进入知识库的标准知识卡；它们按 <code>entered_at</code> 倒序排列，最新在最上面，宽屏双列、窄屏自动单列，便于真实读者看到最近补充了什么。教材式目录仍按章节和前置关系组织同一批知识。</p>
    <div class="formal-feed-grid">%s</div>
    %s
  </section>""" % (items, more)


TRIAGE_BATCHES = ROOT / "library" / "triage" / "batches"
TRIAGE_ZH = ZH / "triage"
TRIAGE_FEEDBACK = ROOT / "library" / "triage" / "feedback.json"


def load_triage_batches() -> list[dict[str, Any]]:
    """Load daily triage batches and their optional Chinese translation overlays."""
    batches: list[dict[str, Any]] = []
    if not TRIAGE_BATCHES.exists():
        return batches
    for path in sorted(TRIAGE_BATCHES.glob("*.json")):
        try:
            batch = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(batch, dict) or not batch.get("batch_id"):
            continue
        for card in batch.get("items", []):
            arxiv_id = str(card.get("arxiv_id", ""))
            zh_path = TRIAGE_ZH / f"{arxiv_id}.zh.json"
            if zh_path.exists():
                try:
                    overlay = json.loads(zh_path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    overlay = {}
                for field in ("title_zh", "one_sentence_problem_zh", "main_claim_zh", "translation_status"):
                    if overlay.get(field):
                        card[field] = overlay[field]
        batches.append(batch)
    batches.sort(key=lambda item: str(item.get("batch_id", "")), reverse=True)
    return batches


def load_triage_feedback() -> dict[str, Any]:
    if not TRIAGE_FEEDBACK.exists():
        return {"feedback": {}, "reproduction_queue": []}
    try:
        data = json.loads(TRIAGE_FEEDBACK.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"feedback": {}, "reproduction_queue": []}
    return data if isinstance(data, dict) else {"feedback": {}, "reproduction_queue": []}


def render_zh_digest(
    batches: list[dict[str, Any]] | None = None,
    feedback: dict[str, Any] | None = None,
) -> str:
    batches = batches or []
    feedback = feedback or {}
    feedback_map = feedback.get("feedback", {}) if isinstance(feedback, dict) else {}
    active_queue = [
        item for item in (feedback.get("reproduction_queue", []) if isinstance(feedback, dict) else [])
        if item.get("status") in {"queued", "active"}
    ]
    latest = batches[0] if batches else None
    if latest:
        items = list(latest.get("items", []))
        top_pick = latest.get("top_pick")
        items.sort(
            key=lambda card: (
                0 if card.get("arxiv_id") == top_pick else 1,
                -int(card.get("score", 0)),
                str(card.get("arxiv_id", "")),
            )
        )
        cards_html = []
        for card in items:
            is_top = card.get("arxiv_id") == top_pick
            top_label = '<span class="formal-feed-kind">TOP PICK</span> ' if is_top else ""
            authors = ", ".join(card.get("authors", [])) or "n/a"
            title_display = card.get("title_zh") or card.get("title", "")
            title_original = card.get("title", "")
            original_line = (
                f'<p class="formal-small">原标题：{html.escape(str(title_original))}</p>'
                if card.get("title_zh")
                else ""
            )
            problem_display = card.get("one_sentence_problem_zh") or card.get("one_sentence_problem", "")
            claim_display = card.get("main_claim_zh") or card.get("main_claim", "")
            missing_zh = "" if card.get("one_sentence_problem_zh") and card.get("main_claim_zh") else " <span class=\"formal-small\">（中文译文待补）</span>"
            feedback_record = feedback_map.get(str(card.get("arxiv_id", "")), {})
            feedback_action = feedback_record.get("action") or "未处理"
            feedback_note = feedback_record.get("note") or ""
            feedback_line = (
                f'<p class="formal-small">用户反馈：<code>{html.escape(str(feedback_action))}</code>'
                + (f' · {html.escape(str(feedback_note))}' if feedback_note else "")
                + "</p>"
            )
            translation_note = ""
            if card.get("translation_status"):
                translation_note = f'<p class="formal-small">译文状态：<code>{html.escape(str(card.get("translation_status")))}</code>（AI 初筛译文，以 arXiv 原文为准）</p>'
            cards_html.append(
                f'''<article class="formal-feed-item formal-digest-item">
      <div class="formal-feed-meta"><span>{top_label}<span class="formal-feed-kind">{html.escape(str(card.get("recommended_lane", "")))}</span></span><time>{html.escape(str(card.get("submission_date", "")))}</time></div>
      <h3><a href="https://arxiv.org/abs/{html.escape(str(card.get("arxiv_id", "")))}" target="_blank" rel="noopener">{html.escape(str(title_display))}</a></h3>
      {original_line}
      <p class="formal-small"><code>{html.escape(str(card.get("arxiv_id", "")))}</code> · {html.escape(authors)} · {html.escape(str(card.get("categories", "")))}</p>
      <p><b>一句话问题：</b>{html.escape(str(problem_display))}{missing_zh}</p>
      <p><b>摘要线索：</b>{html.escape(str(claim_display))}</p>
      {translation_note}
      {feedback_line}
      <p class="formal-small">score <code>{html.escape(str(card.get("score", "")))}</code> · 本地可行性 <code>{html.escape(str(card.get("compute_feasibility_32gb", "")))}</code> · gate 建议 <code>{html.escape(str(card.get("gate_recommendation", "")))}</code> · 深读 <code>{html.escape(str(card.get("deep_read_status", "pending")))}</code> · PDF <code>{html.escape(str(card.get("pdf_status", "not_fetched")))}</code></p>
    </article>'''
            )
        cards_block = "".join(cards_html)
        batch_meta = (
            f"{html.escape(str(latest.get('batch_id', '')))} · "
            f"语料最大 datestamp {html.escape(str(latest.get('corpus_snapshot', {}).get('max_datestamp', 'unknown')))} · "
            f"top pick <code>{html.escape(str(top_pick or 'none'))}</code>"
        )
        note = html.escape(
            str(
                latest.get(
                    "promotion_rule",
                    "at most 1 top pick may be promoted; no automatic reproduction is launched",
                )
            )
        )
        if active_queue:
            queue_text = "；".join(
                f"{item.get('arxiv_id')} ({item.get('status')})" for item in active_queue
            )
        else:
            queue_text = "空（尚无 promote_to_reproduction）"
        queue_html = (
            f'<p class="formal-small"><b>复现队列（WIP=1）：</b>{html.escape(queue_text)} · '
            '反馈动作：<code>keep / defer / skip / promote_to_reproduction</code> '
            '（通过 <code>scripts/triage_feedback.py</code> 记录）</p>'
        )
    else:
        cards_block = '<p class="formal-muted">尚无每日文献初筛批次。</p>'
        batch_meta = "尚无批次"
        note = "每日文献初筛页会展示本地 triage 结果；它不自动启动复现。"
        queue_html = '<p class="formal-small"><b>复现队列（WIP=1）：</b>空</p>'
    previous = ""
    if len(batches) > 1:
        previous = '<p class="formal-small">历史批次：' + " · ".join(
            f'<code>{html.escape(str(batch.get("batch_id", "")))}</code>'
            for batch in batches[1:5]
        ) + "</p>"
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · 每日文献",
    "每日文献初筛",
    "每天 3–5 篇预印本的结构化初筛记录。这里是研究日志视角，不是复现证据，也不是知识卡。",
    ["D1 页面", "只读 triage", f"当前批次 {latest.get('batch_id', 'none') if latest else 'none'}"],
)}
<main class="formal-main">
  <section class="formal-section">
    <div class="formal-section-head"><h2>最新批次</h2><span>{batch_meta}</span></div>
    <div class="formal-callout"><b>提醒</b><p>初筛仅基于本地元数据与摘要。它不是完整复现，不产生 claim，不改变 evidence_status；只有经过 gate 和后续有界复现，才可能进入知识库。标题、一句话问题和摘要线索提供中文初稿，英文原题保留以便检索；AI 初筛译文以 arXiv 原文为准。本页只展示最新一批 triage，不是全部文献或全部知识卡汇总；全部知识卡见 <a href="/formal/zh/knowledge-cards/">知识卡汇总</a>，历史批次保存在本地研究日志中。</p></div>
    <p class="formal-small">{note}</p>
    {queue_html}
    <div class="formal-feed-list">{cards_block}</div>
    {previous}
    <p class="formal-small"><a class="formal-button" href="/formal/zh/">← 返回中文首页</a> <a class="formal-button" href="/formal/zh/numerics/">数值证据 →</a> <a class="formal-button" href="/formal/zh/knowledge-cards/">知识卡汇总 →</a></p>
  </section>
</main>
"""
    return page_shell("每日文献初筛", "LoomSci Formal 每日预印本初筛页（研究日志）。", body)


def render_knowledge_cards_index_zh(
    knowledge_cards: list[dict[str, Any]], page: int, total_pages: int
) -> str:
    total = len(knowledge_cards)
    page = max(1, min(page, total_pages))
    start = (page - 1) * KNOWLEDGE_CARDS_PER_PAGE
    end = start + KNOWLEDGE_CARDS_PER_PAGE
    shown = knowledge_cards[start:end]
    items = "".join(_knowledge_card_item_zh(card) for card in shown)
    def page_href(number: int) -> str:
        return "/formal/zh/knowledge-cards/" if number == 1 else f"/formal/zh/knowledge-cards/page-{number}/"
    nav = []
    if page > 1:
        nav.append(f'<a class="formal-button" href="{page_href(page - 1)}">← 上一页</a>')
    if page < total_pages:
        nav.append(f'<a class="formal-button" href="{page_href(page + 1)}">下一页 →</a>')
    nav_html = (
        f'<nav class="formal-pagination" aria-label="知识卡分页">{"".join(nav)}</nav>'
        if nav else ""
    )
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · 知识卡",
    "知识卡汇总",
    "按入库时间倒序排列的标准知识卡，与教材式章节阅读互补。每页 30 条，宽屏双列、窄屏自动单列。",
    [f"共 {total} 张知识卡", f"第 {page}/{total_pages} 页", f"每页 {KNOWLEDGE_CARDS_PER_PAGE} 条"],
)}
<main class="formal-main">
  <section class="formal-section">
    <p class="formal-small"><a href="/formal/zh/">← 返回中文首页</a></p>
    <div class="formal-feed-grid">{items}</div>
    {nav_html}
  </section>
</main>
"""
    return page_shell("知识卡汇总", "LoomSci Formal 知识卡汇总页。", body)


def render_zh_home(
    data: dict[str, Any],
    overlays: dict[str, dict[str, Any]],
    knowledge_cards: list[dict[str, Any]] | None = None,
    triage_batches: list[dict[str, Any]] | None = None,
) -> str:
    index = data["index"]
    _chapters, theorem_count, declaration_count = data_counts(data)
    cards = "".join(
        chapter_card_zh(data["chapters"][item["chapter_id"]], data, overlays)
        for item in index["chapters"]
    )
    latest_batch = (triage_batches or [{}])[0] if triage_batches else {}
    latest_batch_id = latest_batch.get("batch_id", "尚无批次")
    latest_batch_count = len(latest_batch.get("items", [])) if latest_batch else 0
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · 中文版",
    "凝聚态与磁学形式化讲义",
    "从自旋代数到前沿预印本复现的可检查中文知识库。这里展示形式化定义、定理、数值证据与知识卡信息流。",
    ["C1 中文完整版", f"内容日期 {index['updated_at']}", f"站点 {SITE_VERSION}"],
)}
<main class="formal-main">
  {stats_html_zh(data)}
  <section class="formal-section">
    <div class="formal-section-head"><h2>第一部分教学层</h2><span>C1 中文优先</span></div>
    <p>从自旋代数、Heisenberg 二聚体到三自旋三角形，配一份习题集和一段教学实验。英文是派生视图，中文是当前主阅读路径。</p>
    <p><a class="formal-button" href="/formal/zh/part-1/">进入第一部分阅读版 →</a></p>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>第二部分教学层</h2><span>Fermions / Fock</span></div>
    <p>从两模与 N 模 Fock 空间到 SSH 二次量子化，配习题集 2 和实验 2。</p>
    <p><a class="formal-button" href="/formal/zh/part-2/">进入第二部分阅读版 →</a></p>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>第三部分教学层</h2><span>SSH / Symmetry</span></div>
    <p>从 SSH 开链走到统一偶数长度链，再检查手征对称性、零模计数和二聚体 Fock 块，配习题集 3 和实验 3。</p>
    <p><a class="formal-button" href="/formal/zh/part-3/">进入第三部分阅读版 →</a></p>
  </section>
  {render_knowledge_feed_zh(knowledge_cards or [])}
  <section class="formal-section" id="daily-digest">
    <div class="formal-section-head"><h2>每日文献初筛</h2><span>{latest_batch_count} 篇/批 · 最新批次 {html.escape(str(latest_batch_id))}</span></div>
    <p>每天 3–5 篇预印本的结构化初筛记录，展示最新批次；它是研究日志，不是复现证据，也不是知识卡。最新批次之外的历史记录保存在研究日志中。</p>
    <p><a class="formal-button" href="/formal/zh/digest/">进入每日文献初筛 →</a></p>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>全部章节</h2><span>21 章 · 自旋 → Fock → SSH</span></div>
    <p class="formal-small">第一次阅读建议从第一部分开始；本目录用于按顺序阅读或查阅全部章节。</p>
    <div class="formal-chapter-grid">{cards}</div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>当前证明了什么</h2>
      <p>{theorem_count} 个定理编号全部为 <code>proved</code>，陈述映射审计为 <code>passed</code>；{declaration_count} 个 Lean 声明只依赖三条标准公理。</p>
      <p class="formal-small">这不等于物理陈述已经被文献确认，也不等于数值/实验证据已经成立。</p>
      <p><a class="formal-button" href="/formal/zh/status/">查看形式化状态总览 →</a></p>
    </div>
    <div class="formal-edge-card">
      <div class="formal-kicker">TYPED COMPOSITION</div>
      <div class="formal-edge-line"><a href="/formal/zh/mechanisms/cm-spin/">cm-spin</a><span>→</span><a href="/formal/zh/mechanisms/cm-heisenberg-dimer/">cm-heisenberg-dimer</a></div>
      <p>两自旋状态空间和单态/三重态基是二聚体交换项的输入接口。</p>
    </div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>辅助页面</h2><span>navigation</span></div>
    <div class="formal-agent-grid">
      <a href="/formal/zh/condensed-matter/"><b>章节目录</b><span>{len(data['chapters'])} 个章节</span></a>
      <a href="/formal/zh/status/"><b>形式化状态</b><span>定理 → Lean</span></a>
      <a href="/formal/zh/mechanisms/"><b>机制卡</b><span>对象与组合边</span></a>
      <a href="/formal/zh/reference/"><b>状态说明</b><span>proved ≠ confirmed</span></a>
      <a href="/formal/zh/knowledge-cards/"><b>知识卡汇总</b><span>{len(knowledge_cards or [])} 张 · 按入库时间</span></a>
      <a href="/formal/zh/digest/"><b>每日文献初筛</b><span>{len((triage_batches or [{}])[0].get('items', [])) if triage_batches else 0} 篇/批 · triage</span></a>
    </div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>语言与数据</h2>
      <ul class="formal-list">
        <li>中文正文：本页与后续章节；</li>
        <li>英文 canonical：用于 theorem ID、Lean 映射和 agent JSON；</li>
        <li>英文人类版：尚未开放；</li>
        <li>agent 数据：<a href="/formal/data/en/index.json">/formal/data/en/index.json</a>。</li>
      </ul>
    </div>
    <div class="formal-callout">
      <b>如何阅读这个库</b>
      <p>教材式章节用于系统学习；<a href="/formal/zh/knowledge-cards/">知识卡汇总</a>用于查看最近补充的标准知识；<a href="/formal/zh/digest/">每日文献初筛</a>用于看每日预印本 triage；<a href="/formal/zh/numerics/">数值证据</a>用于检查可运行的复现。</p>
      <p><a href="/formal/zh/reference/">先看状态语义 →</a></p>
    </div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>数值证据</h2><span>Models &amp; reproductions</span></div>
    <p><a class="formal-button" href="/formal/zh/numerics/">数值证据总览 →</a> SSH 精确对角化、Heisenberg DMRG、LLG/Co 畴壁、dice-lattice 磁振子 Chern 数、driven PXP 部分复现与 spin-1 Kitaev 零模计数；每个 claim 包含模型、run manifest、验证、复现命令和 agent JSON。</p>
  </section>
</main>
"""
    return page_shell("凝聚态与磁学形式化讲义", "LoomSci Formal C1 中文完整版。", body)


def render_zh_chapter_index(data: dict[str, Any], overlays: dict[str, dict[str, Any]]) -> str:
    cards = "".join(
        chapter_card_zh(data["chapters"][item["chapter_id"]], data, overlays)
        for item in data["index"]["chapters"]
    )
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · 中文版 · 章节",
    "章节目录",
    f"当前包含 {len(data['chapters'])} 章：自旋代数、Heisenberg 二聚体、对称三自旋三角形、SSH 开链、两模与 N 模 Fock 空间、SSH 二次量子化、多体结构、手征/粒子-空穴对称、多体谱结构、六格点与统一 N 格点扩展、统一多体手征、统一块谱与零模、精确零模维数、非零二聚体谱、Fock 二聚体谱、两粒子二聚体零模、全局张量积零模、局域 Fock 块谱、局部算子分解。后续章节先完成形式化状态审计，再进入中文版。",
    [f"{len(data['chapters'])} 章", "有限维", "Lean 4.12.0"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>中文教学层。</strong> 第一部分：自旋与有限系统；第二部分：费米子与 Fock 空间；第三部分：SSH 链的对称性、零模与二聚体分解。
    <a href="/formal/zh/part-1/">第一部分 →</a>
    <a href="/formal/zh/part-2/">第二部分 →</a>
    <a href="/formal/zh/part-3/">第三部分 →</a>
  </div>
  <div class="formal-chapter-grid">{cards}</div>
  <section class="formal-section"><a class="formal-button" href="/formal/zh/">← 返回中文首页</a></section>
</main>
"""
    return page_shell("章节目录", "LoomSci Formal 中文章节目录。", body)


@with_pill_lang("zh")
def render_zh_status(data: dict[str, Any], overlays: dict[str, dict[str, Any]]) -> str:
    rows = []
    for theorem in data["theorems"]["theorems"]:
        mechanism, law = data["law_by_id"].get(theorem["id"], ({}, {}))
        overlay = zh_overlay(overlays, theorem["chapter_id"])
        declarations = law.get("lean_declarations", []) if law else []
        decl_html = "<br>".join(
            f"<code>LoomSciPhys.{html.escape(name.split('.')[-1])}</code>" for name in declarations
        )
        rows.append(
            f"<tr><td><code>{html.escape(theorem['id'])}</code></td>"
            f"<td>{html.escape(overlay.get('title', theorem['chapter_id']))}</td>"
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
    "LOOMSCI · FORMAL · 中文版 · 状态",
    "形式化状态总览",
    "把形式证明、陈述审计、来源审阅、数值状态和物理证据分开看。Lean 通过只改变 formal_status。",
    [f"构建内容日期 {data['index']['updated_at']}", f"{len(data['theorems']['theorems'])} 个定理编号", f"{len({name for m in data['mechanisms']['mechanisms'] for law in m.get('laws', []) for name in law.get('lean_declarations', [])})} 个 Lean 声明"],
)}
<main class="formal-main">
  <div class="formal-callout formal-callout-top">
    <b>关键区别</b>
    <p><code>proved</code> 表示 Lean kernel 接受了形式陈述；<code>statement_audit: passed</code> 表示形式陈述与英文陈述的映射已审计；<code>source_review_status: pending</code> 表示文献来源审阅尚未完成；<code>evidence_status: open</code> 表示物理证据仍未确认。</p>
  </div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>定理 → Lean</h2><span>公理审计通过</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>定理</th><th>章节</th><th>形式状态</th><th>陈述审计</th><th>来源审阅</th><th>Lean 声明</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>机制状态</h2><span>分离的状态轴</span></div>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>机制</th><th>来源审阅</th><th>数值</th><th>组合</th><th>物理证据</th></tr></thead><tbody>{mechanism_rows}</tbody></table></div>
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
      <p>来源审阅仍是 release blocker。下一章的形式化可以继续，但公开 C1 的正式发布前应完成来源审阅和人工签字。</p>
    </div>
  </section>
</main>
"""
    return page_shell("形式化状态总览", "LoomSci Formal 中文形式化状态。", body)


def render_zh_reference(data: dict[str, Any]) -> str:
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · 中文版 · 参考",
    "状态与阅读说明",
    "这些标签是分开的，不能互相替代。形式化证明、物理确认和文献审阅是三件事。",
    ["状态语义", "阅读边界", "agent 数据"],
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
    return page_shell("状态与阅读说明", "LoomSci Formal 中文状态语义。", body)


@with_pill_lang("zh")
def render_zh_mech_index(data: dict[str, Any], overlays: dict[str, dict[str, Any]]) -> str:
    cards = []
    for mechanism in data["mechanisms"]["mechanisms"]:
        overlay = zh_overlay(overlays, mechanism["mechanism_id"])
        laws = mechanism.get("laws", [])
        declarations = {name for law in laws for name in law.get("lean_declarations", [])}
        cards.append(
            f'<a class="formal-chapter-card" href="/formal/zh/mechanisms/{html.escape(mechanism["mechanism_id"])}/">'
            f'<div class="formal-card-top"><span>机制卡</span><span>{pill(mechanism.get("composition_status"))}</span></div>'
            f'<h3>{html.escape(overlay.get("mechanism_title", mechanism["mechanism_id"]))}</h3>'
            f'<p><code>{html.escape(mechanism["mechanism_id"])}</code></p>'
            f'<div class="formal-card-stats"><span>{len(laws)} 条定律</span><span>{len(declarations)} 个 Lean 声明</span></div>'
            f"</a>"
        )
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · 中文版 · 机制",
    "机制卡",
    "机制卡把对象、参数、条件、定律和 Lean 声明连在一起。机器可读字段保留英文，定理陈述使用中文。",
    [f"{len(data['mechanisms']['mechanisms'])} 个机制", "typed objects", "Lean mapping"],
)}
<main class="formal-main">
  <div class="formal-chapter-grid">{''.join(cards)}</div>
</main>
"""
    return page_shell("机制卡", "LoomSci Formal 中文机制卡。", body)


@with_pill_lang("zh")
def render_zh_mechanism(
    mechanism: dict[str, Any], data: dict[str, Any], overlays: dict[str, dict[str, Any]]
) -> str:
    overlay = zh_overlay(overlays, mechanism["mechanism_id"])
    chapter = data["chapters"].get(mechanism["mechanism_id"], {})
    chapter_slug = chapter.get("slug", mechanism["mechanism_id"])
    objects = mechanism.get("objects", [])
    laws = mechanism.get("laws", [])
    edges = mechanism.get("composition_edges", [])
    object_rows = "".join(
        f"<tr><td><code>{html.escape(obj['id'])}</code></td>"
        f"<td>{html.escape(overlay.get('mechanism_object_domains', {}).get(obj['id'], obj.get('domain', '')))}</td>"
        f"<td>{'<br>'.join(f'<code>{html.escape(k)}</code>: {html.escape(str(v))}' for k, v in (obj.get('fields') or {}).items())}</td></tr>"
        for obj in objects
    )
    conditions = overlay.get("mechanism_conditions", mechanism.get("conditions", []))
    condition_html = "".join(f"<li>{inline(str(item))}</li>" for item in conditions)
    law_cards = "".join(
        f'<article class="formal-theorem" id="{html.escape(law["id"])}">'
        f'<div class="formal-card-top"><span>定律</span><code>{html.escape(law["id"])}</code></div>'
        f'<div class="formal-pills">{pill(law.get("formal_status"))}{pill(law.get("statement_audit"))}</div>'
        f'<div class="formal-prose">{render_markdown(overlay.get("theorems", {}).get(law["id"], law.get("statement_markdown", "")))}</div>'
        f'<div class="formal-card-foot"><div><b>Lean</b> {render_declarations(law.get("lean_declarations", []))}</div>'
        f'<div><b>文件</b> <code>{html.escape(law.get("lean_file", ""))}</code></div></div>'
        f'</article>'
        for law in laws
    )
    edge_html = ""
    if edges:
        edge_html = "".join(
            f'<div class="formal-edge-card"><div class="formal-kicker">组合边</div>'
            f'<div class="formal-edge-line"><span>{html.escape(mechanism["mechanism_id"])}</span><span>→</span>'
            f'<a href="/formal/zh/mechanisms/{html.escape(edge["to"])}/">{html.escape(edge["to"])}</a></div>'
            f'<p>{html.escape(edge.get("note", ""))}</p><div>{pill(edge.get("status"))}</div></div>'
            for edge in edges
        )
    else:
        edge_html = '<p class="formal-muted">本机制卡没有 outgoing composition edge。</p>'
    body = f"""
{page_header(
    f"机制 · {mechanism['mechanism_id']}",
    overlay.get("mechanism_title", mechanism.get("title", mechanism["mechanism_id"])),
    "对象、参数、条件、定律和 Lean 声明共同构成一个可检查的机制接口。",
    [mechanism.get("representation", ""), f"{len(laws)} 条定律", f"{len(objects)} 个对象"],
)}
<main class="formal-main formal-article">
  <div class="formal-article-actions">
    <a href="/formal/zh/mechanisms/">← 机制卡列表</a>
    <a href="/formal/zh/condensed-matter/{html.escape(chapter_slug)}/">章节页 →</a>
    <a href="/formal/data/en/mechanisms/{html.escape(mechanism['mechanism_id'])}.json">agent JSON</a>
  </div>
  <div class="formal-callout formal-callout-top">
    <b>说明</b><p>对象 ID、字段名和 JSON 保持机器可读的英文；定理陈述、条件和机制说明为中文。</p>
  </div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>状态</h2><span>分离的状态轴</span></div>
    <div class="formal-pills">
      {pill(mechanism.get('source_review_status'))}
      {pill(mechanism.get('numerical_status'))}
      {pill(mechanism.get('composition_status'))}
      {pill(mechanism.get('evidence_status'))}
    </div>
  </section>
  <section class="formal-section">
    <h2>对象</h2>
    <div class="formal-table-wrap"><table class="formal-table"><thead><tr><th>id</th><th>定义域</th><th>字段</th></tr></thead><tbody>{object_rows}</tbody></table></div>
  </section>
  <section class="formal-section"><h2>条件</h2><ul class="formal-list">{condition_html}</ul></section>
  <section class="formal-section"><h2>定律</h2>{law_cards}</section>
  <section class="formal-section"><h2>组合</h2>{edge_html}</section>
  <section class="formal-section"><h2>参数</h2><pre class="formal-json">{html.escape(json.dumps(mechanism.get('params', {}), ensure_ascii=False, indent=2))}</pre></section>
</main>
"""
    return page_shell(overlay.get("mechanism_title", mechanism["mechanism_id"]), "LoomSci Formal 中文机制卡。", body)


def render_project_root(data: dict[str, Any], library: dict[str, Any] | None) -> str:
    chapters = len(data["chapters"])
    theorems = len(data["theorems"]["theorems"])
    declarations = len(
        {
            name
            for mechanism in data["mechanisms"]["mechanisms"]
            for law in mechanism.get("laws", [])
            for name in law.get("lean_declarations", [])
        }
    )
    models = library["index"]["model_count"] if library else 0
    body = f"""
{page_header(
    "LOOMSCI · FORMAL",
    "LoomSci Formal",
    "A formal and numerical knowledge base for finite condensed matter and magnetism.",
    [f"{chapters} chapters", f"{theorems} theorem IDs", f"{declarations} Lean declarations", f"{models} numerical models"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>Project portal.</strong> The current human edition is Chinese. The English human edition is under construction; the English fact layer is available to agents.
  </div>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Editions</h2><span>current availability</span></div>
    <div class="formal-chapter-grid">
      <a class="formal-chapter-card" href="/formal/zh/">
        <div class="formal-card-top"><span>CHINESE VERSION</span><span>AVAILABLE</span></div>
        <h3>Chinese Version</h3>
        <p>Definitions, theorems, exercises, numerical evidence, and status axes in Chinese.</p>
        <div class="formal-card-stats"><span>{chapters} chapters</span><span>{theorems} theorem IDs</span><span>reading mode</span></div>
      </a>
      <div class="formal-chapter-card" aria-disabled="true">
        <div class="formal-card-top"><span>ENGLISH EDITION</span><span>UNDER CONSTRUCTION</span></div>
        <h3>English human edition</h3>
        <p>Not yet available. The English fact layer remains available for agents.</p>
        <div class="formal-card-stats"><span>planned</span><span>not released</span></div>
      </div>
    </div>
  </section>
  <section class="formal-section">
    <div class="formal-section-head"><h2>Agent access</h2><span>files, not pages</span></div>
    <div class="formal-agent-grid">
      <a href="/formal/llms.txt"><b>llms.txt</b><span>agent contract</span></a>
      <a href="/formal/data/facts/index.json"><b>fact layer</b><span>language-neutral export</span></a>
      <a href="/formal/data/en/index.json"><b>English data</b><span>canonical agent view</span></a>
      <a href="/formal/data/en/theorems.json"><b>theorems</b><span>formal mapping</span></a>
    </div>
  </section>
  <section class="formal-section formal-two-col">
    <div>
      <h2>What this portal is</h2>
      <p>This is the stable project entry, not a third edition. It links to the current Chinese reading edition and the machine-readable fact layer.</p>
    </div>
    <div class="formal-callout">
      <b>English edition</b>
      <p>The English human edition is the last planned step. It is visible here only as an unavailable status, not as a live route.</p>
    </div>
  </section>
</main>
"""
    return page_shell("Formal Condensed Matter and Magnetism", "Project portal.", body, lang="en")


def render_chapter_index(data: dict[str, Any]) -> str:
    index = data["index"]
    cards = "".join(
        chapter_card(data["chapters"][item["chapter_id"]], data) for item in index["chapters"]
    )
    body = f"""
{page_header(
    "LOOMSCI · FORMAL · CHAPTERS",
    "章节目录",
    f"当前包含 {len(data['chapters'])} 章。后续章节先完成形式化状态审计，再进入公开预览。",
    [f"{len(data['chapters'])} chapters", "finite-dimensional", "Lean 4.12.0"],
)}
<main class="formal-main">
  <div class="formal-note">
    <strong>E1 Part I pilot.</strong> The first English reading edition covers spins, the Heisenberg dimer, and the three-spin triangle.
    <a href="/formal/book/">Open the Part I reader →</a>
  </div>
  <div class="formal-chapter-grid">{cards}</div>
  <section class="formal-section">
    <a class="formal-button" href="/formal/">← 返回 Formal 首页</a>
  </section>
</main>
"""
    return page_shell("章节目录", "LoomSci Formal 章节目录。", body, lang="en")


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
    return page_shell("机制卡", "LoomSci Formal 机制卡。", body, lang="en")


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
        f'<div class="formal-card-foot"><div><b>Lean</b> {render_declarations(law.get("lean_declarations", []), "Scroll horizontally")}</div>'
        f'<div><b>File</b> <code>{html.escape(law.get("lean_file", ""))}</code></div></div>'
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
    return page_shell(mechanism["mechanism_id"], "LoomSci Formal mechanism card.", body, lang="en")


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
    [f"built {data['index']['updated_at']}", f"{len(data['theorems']['theorems'])} theorem IDs", f"{len({name for m in data['mechanisms']['mechanisms'] for law in m.get('laws', []) for name in law.get('lean_declarations', [])})} Lean declarations"],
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
    return page_shell("形式化状态总览", "LoomSci Formal 形式化状态和审计结果。", body, lang="en")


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
    return page_shell("状态与阅读说明", "LoomSci Formal 状态语义。", body, lang="en")


def write_page(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def copy_agent_data(out: Path) -> None:
    target = out / "data" / "en"
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(DATA, target)
    facts = ROOT / "data" / "facts"
    if facts.exists():
        facts_target = out / "data" / "facts"
        if facts_target.exists():
            shutil.rmtree(facts_target)
        shutil.copytree(facts, facts_target)
    shutil.copy2(ROOT / "llms.txt", out / "llms.txt")


def build_artifact(out: Path) -> Path:
    artifacts = out / "artifacts"
    artifacts.mkdir(parents=True, exist_ok=True)
    archive = artifacts / f"loomsciformal-lean-{SITE_VERSION}.tar.gz"
    lean_sources = sorted(
        str(path.relative_to(ROOT))
        for path in (ROOT / "lean" / "LoomSciPhys").glob("*.lean")
    )
    files = [
        "lean/lean-toolchain",
        "lean/lakefile.lean",
        "lean/lake-manifest.json",
        "lean/LoomSciPhys.lean",
        *lean_sources,
        "README.md",
        "docs/PHASE_ROADMAP_2026-12-12.md",
        "docs/STATEMENT_AUDIT_2026-12-10.md",
        "docs/STATEMENT_AUDIT_2026-12-11.md",
        "docs/STATEMENT_AUDIT_2026-12-12.md",
    ]
    for old in artifacts.glob("loomsciformal-lean-*.tar.gz"):
        if old.name != archive.name:
            old.unlink()
    with tarfile.open(archive, "w:gz") as tar:
        for rel in files:
            path = ROOT / rel
            if path.exists():
                tar.add(path, arcname=rel)
    (artifacts / "README.md").write_text(
        f"""# LoomSci Formal artifacts

Version: `{SITE_VERSION}`

Two archives are published:

- `loomsciformal-lean-{SITE_VERSION}.tar.gz` — Lean source and formal
  statement/proof material. It does not contain the Mathlib cache or `.lake`
  artifacts.
- `loomsciformal-numerics-{SITE_VERSION}.tar.gz` — numerical schemas,
  `library` records, executable numerical code, and run outputs.

Canonical downloads are GitHub Release assets:

https://github.com/jiyanjiang/loomsciformal/releases/tag/{SITE_VERSION}


Build the Lean archive from its root:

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

Run the numerical archive from its root:

```bash
python3 -m venv .venv
.venv/bin/pip install -r numerics/requirements.txt
PYTHON=.venv/bin/python scripts/verify_numerics.sh
```
""",
        encoding="utf-8",
    )
    return archive


def build_numerical_artifact(out: Path) -> Path:
    artifacts = out / "artifacts"
    artifacts.mkdir(parents=True, exist_ok=True)
    archive = artifacts / f"loomsciformal-numerics-{SITE_VERSION}.tar.gz"
    files = [
        "README.md",
        "docs/NUMERICAL_FRAMEWORK_SPEC_v0.1.md",
        "docs/DESIGN_AND_SELF_CHECK_v0.1.md",
        "scripts/build_library.py",
        "scripts/verify_numerics.sh",
    ]
    for old in artifacts.glob("loomsciformal-numerics-*.tar.gz"):
        if old.name != archive.name:
            old.unlink()

    def include(path: Path, arcname: str) -> None:
        if path.is_file():
            tar.add(path, arcname=arcname)
            return
        for child in sorted(path.rglob("*")):
            if child.is_dir():
                continue
            if any(part in {".venv", "__pycache__", ".git"} for part in child.parts):
                continue
            if child.suffix in {".pyc", ".pyo"}:
                continue
            tar.add(child, arcname=str(child.relative_to(ROOT)))

    with tarfile.open(archive, "w:gz") as tar:
        for rel in files:
            path = ROOT / rel
            if path.exists():
                tar.add(path, arcname=rel)
        for rel in ("schemas", "library", "numerics", "content/en/numerics", "content/zh/numerics", "data/facts", "data/en/feedback"):
            path = ROOT / rel
            if path.exists():
                include(path, rel)
    return archive


def current_notation_version() -> str | None:
    path = ROOT / "library" / "notation" / "mother" / "current.json"
    if not path.exists():
        return None
    try:
        return str(json.loads(path.read_text(encoding="utf-8"))["version"])
    except (KeyError, json.JSONDecodeError):
        return None


def build_info(
    data: dict[str, Any],
    artifact: Path | None,
    numerical_artifact: Path | None,
    knowledge_card_count: int = 0,
) -> dict[str, Any]:
    laws = [law for m in data["mechanisms"]["mechanisms"] for law in m.get("laws", [])]
    declarations = {name for law in laws for name in law.get("lean_declarations", [])}
    library = load_library()
    library_index = library["index"] if library else {}
    content_dates = [str(data["index"]["updated_at"])]
    if library_index.get("updated_at"):
        content_dates.append(str(library_index["updated_at"]))
    return {
        "site": "LoomSci Formal",
        "stage": "C1 Chinese edition + fact layer + numerical evidence + knowledge cards",
        "version": SITE_VERSION,
        "content_updated_at": max(content_dates),
        "chapters": len(data["chapters"]),
        "theorems": len(data["theorems"]["theorems"]),
        "lean_declarations": len(declarations),
        "numerical_models": library_index.get("model_count", 0),
        "numerical_claims": library_index.get("claim_count", 0),
        "numerical_runs": library_index.get("run_count", 0),
        "reproductions": library_index.get("reproduction_count", 0),
        "knowledge_cards": knowledge_card_count,
        "axioms": list(AXIOMS),
        "notation_version": current_notation_version(),
        "source_review_status": "reviewed (target numerical sources); pending (mechanisms)",
        "artifact": artifact.name if artifact else None,
        "artifact_url": f"{RELEASE_BASE}/{artifact.name}" if artifact else None,
        "numerical_artifact": numerical_artifact.name if numerical_artifact else None,
        "numerical_artifact_url": f"{RELEASE_BASE}/{numerical_artifact.name}" if numerical_artifact else None,
    }


def build(out: Path, db_path: Path | None = None, clean: bool = False) -> None:
    editorial_pages: dict[str, dict[str, Any]] = {}
    if db_path is not None:
        from fact_layer_reader import (
            load_data as load_data_db,
            load_editorial_pages,
            load_knowledge_cards,
            load_library as load_library_db,
            load_overlays as load_overlays_db,
            load_zh_numerics as load_zh_numerics_db,
        )

        data = load_data_db(db_path)
        overlays = load_overlays_db(db_path)
        library = load_library_db(db_path) if db_path.exists() else None
        zh_numerics = load_zh_numerics_db(db_path)
        knowledge_cards = load_knowledge_cards(db_path)
        triage_batches = load_triage_batches()
        triage_feedback = load_triage_feedback()
        editorial_pages = load_editorial_pages(db_path)
    else:
        data = load_data()
        overlays = load_zh_overlays(data)
        library = load_library()
        zh_numerics = load_zh_numerics(library)
        knowledge_cards = load_knowledge_cards_files()
        triage_batches = load_triage_batches()
        triage_feedback = load_triage_feedback()

    if clean and out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    css = CSS_SOURCE.read_text(encoding="utf-8")
    (out / "formal.css").write_text(css, encoding="utf-8")

    # Stable English project portal. This is not an English human edition.
    write_page(out / "index.html", render_project_root(data, library))

    # C1 Chinese human edition only.
    zh = out / "zh"
    write_page(zh / "index.html", render_zh_home(data, overlays, knowledge_cards, triage_batches))
    write_page(zh / "digest" / "index.html", render_zh_digest(triage_batches, triage_feedback))
    total_card_pages = max(1, (len(knowledge_cards) + KNOWLEDGE_CARDS_PER_PAGE - 1) // KNOWLEDGE_CARDS_PER_PAGE)
    for page_number in range(1, total_card_pages + 1):
        page_path = (
            zh / "knowledge-cards" / "index.html"
            if page_number == 1
            else zh / "knowledge-cards" / f"page-{page_number}" / "index.html"
        )
        write_page(
            page_path,
            render_knowledge_cards_index_zh(knowledge_cards, page_number, total_card_pages),
        )
    part_renderers = {
        "part-1": render_zh_part_index,
        "part-2": render_zh_part_two_index,
        "part-3": render_zh_part_three_index,
    }
    for part_key, part in READING_PARTS.items():
        write_page(
            zh / part_key / "index.html",
            part_renderers[part_key](data, overlays, editorial_pages),
        )
        for part_slug, _label in part["resources"]:
            stored = editorial_pages.get(f"zh-{part_key}-{part_slug}")
            if stored:
                part_meta = {
                    "title": stored["title"],
                    "lead": stored["lead"],
                    "kicker": (stored.get("meta") or {}).get("kicker", "C1 中文阅读版"),
                }
                part_body = stored["body_markdown"]
            else:
                part_meta, part_body = load_zh_part_page(part_slug, part_key)
            write_page(
                zh / part_key / part_slug / "index.html",
                render_zh_part_page(part_meta, part_body, part=part_key),
            )
    write_page(zh / "condensed-matter" / "index.html", render_zh_chapter_index(data, overlays))
    for chapter in data["chapters"].values():
        write_page(
            zh / "condensed-matter" / chapter["slug"] / "index.html",
            render_chapter_zh(chapter, data, overlays),
        )
    write_page(zh / "mechanisms" / "index.html", render_zh_mech_index(data, overlays))
    for mechanism in data["mechanisms"]["mechanisms"]:
        write_page(
            zh / "mechanisms" / mechanism["mechanism_id"] / "index.html",
            render_zh_mechanism(mechanism, data, overlays),
        )
    if library:
        write_page(zh / "numerics" / "index.html", render_zh_numerics_index(library, zh_numerics))
        for claim in library["claims"]:
            write_page(
                zh / "numerics" / claim["page_slug"] / "index.html",
                render_numerical_page_zh(claim, library, zh_numerics.get(claim["claim_id"], {})),
            )
    write_page(zh / "status" / "index.html", render_zh_status(data, overlays))
    write_page(zh / "reference" / "index.html", render_zh_reference(data))

    copy_agent_data(out)
    artifact = build_artifact(out)
    numerical_artifact = build_numerical_artifact(out)
    (out / "build-info.json").write_text(
        json.dumps(
            build_info(data, artifact, numerical_artifact, len(knowledge_cards)),
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"built {out}")
    print(f"chapters: {len(data['chapters'])}")
    print(f"theorems: {len(data['theorems']['theorems'])}")
    print(f"zh overlays: {len(overlays)}")
    print(f"knowledge cards: {len(knowledge_cards)}")
    if library:
        print(f"numerical claims: {library['index']['claim_count']}")
        print(f"numerical runs: {library['index']['run_count']}")
    print(f"artifact: {artifact}")
    print(f"numerical artifact: {numerical_artifact}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "dist" / "formal",
        help="output directory (default: dist/formal)",
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=None,
        help="read the fact layer from SQLite instead of legacy generated JSON",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="remove the output directory before building",
    )
    args = parser.parse_args()
    build(args.out.resolve(), db_path=args.db.resolve() if args.db else None, clean=args.clean)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
