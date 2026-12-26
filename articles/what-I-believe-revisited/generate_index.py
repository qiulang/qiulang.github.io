#!/usr/bin/env python3
"""Generate index.html from same sources as 我的信仰_长风书店1946_胡适篇.pdf."""
from __future__ import annotations

import html

import markdown
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MD_ZH = ROOT / "生活哲学之修订.md"
MD_EN = ROOT / "生活哲学之修订_英文.md"
MD_NOTES = ROOT / "生活哲学之修订_翻译勘误与注释.md"
OUT = ROOT / "index.html"

SCANS = [
    ("frontpage.png", "封面"),
    ("content.png", "目次"),
    ("202.png", "書影 p.202"),
    ("203.png", "書影 p.203"),
    ("204.png", "書影 p.204"),
    ("205.png", "書影 p.205"),
    ("206.png", "書影 p.206"),
]


def load_zh_paragraphs() -> tuple[dict[str, str], list[str]]:
    raw = MD_ZH.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body_start = raw
    if "---" in raw:
        head, body_start = raw.split("---", 1)
        for line in head.splitlines():
            line = line.strip()
            if line.startswith("#"):
                meta["title"] = line.lstrip("#").strip()
            elif line.startswith("**") and "：" in line:
                clean = line.strip().strip("*").strip()
                k, v = clean.split("：", 1)
                meta[k.strip()] = v.strip().strip("*")
    paras: list[str] = []
    bio = ""
    for block in body_start.strip().split("\n\n"):
        block = block.strip()
        if block.startswith(">"):
            bio = block.lstrip("> ").strip()
        elif block:
            paras.append(block)
    if bio:
        meta["bio"] = bio
    return meta, paras


NOTE_SECTIONS = (
    ("一 明确的错误", "notes-1"),
    ("二 需要斟酌", "notes-2"),
    ("三 其他值得斟酌的措辞", "notes-3"),
    ("四 历史背景注释", "notes-4"),
)


def load_notes_html() -> str:
    raw = MD_NOTES.read_text(encoding="utf-8")
    html_notes = markdown.markdown(raw, extensions=["tables", "footnotes"])
    for title, hid in NOTE_SECTIONS:
        html_notes = html_notes.replace(f"<h2>{title}</h2>", f'<h2 id="{hid}">{title}</h2>', 1)
    return html_notes


def load_en_paragraphs() -> list[str]:
    lines = MD_EN.read_text(encoding="utf-8").splitlines()
    start = 0
    for i, ln in enumerate(lines):
        if ln.strip() and not ln.strip().startswith("#"):
            start = i
            break
    body = "\n".join(lines[start:])
    return [b.strip() for b in body.split("\n\n") if b.strip()]


def p(text: str, cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return f"<p{c}>{html.escape(text)}</p>\n"


def build() -> str:
    meta, zh_paras = load_zh_paragraphs()
    en_paras = load_en_paragraphs()
    notes_html = load_notes_html()

    gallery = "\n".join(
        f'      <figure><img src="{html.escape(fn)}" alt="{html.escape(label)}" loading="lazy" />'
        f"<figcaption>{html.escape(label)}</figcaption></figure>"
        for fn, label in SCANS
    )

    zh_body = "".join(p(t, "zh") for t in zh_paras)
    en_body = "".join(p(t, "en") for t in en_paras)

    title = meta.get("title", "生活哲學之修訂")
    bio = meta.get("bio", "")

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)} · 胡適 · 長風書店 1946</title>
  <meta name="description" content="《我的信仰》叢書胡適篇：書影 202–206、附錄一 OCR 繁體校對本、附錄二英文原文 Living Philosophies Revised (1939)。" />
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <header>
    <h1>{html.escape(title)}</h1>
    <p class="subtitle">胡適 · 《我的信仰》長風書店 1946（目次「一九　胡適」· 書影 202–206）</p>
  </header>
  <nav aria-label="頁内導覽">
    <a href="#meta">整理說明</a>
    <a href="#scans">書影</a>
    <a href="#appendix-1">附錄一（繁體校對）</a>
    <a href="#appendix-2">附錄二（英文）</a>
    <div class="nav-notes">
      <a href="#notes">翻译勘误与注释</a>
      <div class="nav-sub">
        <a href="#notes-1">一 明确的错误</a>
        <a href="#notes-2">二 需要斟酌</a>
        <a href="#notes-3">三 其他值得斟酌的措辞</a>
        <a href="#notes-4">四 历史背景注释</a>
      </div>
    </div>
  </nav>
  <main>
    <section id="meta" class="meta">
      <h2>整理說明</h2>
      <dl>
        <dt>作者</dt><dd>{html.escape(meta.get("作者", "胡適"))}</dd>
        <dt>出處</dt><dd>{html.escape(meta.get("出處", ""))}</dd>
        <dt>頁碼</dt><dd>{html.escape(meta.get("頁碼", ""))}</dd>
        <dt>英文原題</dt><dd><em>{html.escape(meta.get("英文原題", "Living Philosophies Revised (1939)").strip("*"))}</em></dd>
      </dl>
      <div class="note">
        <strong>【譯文缺段說明】</strong> 漏譯 1931–1937 年事述這一段。長風 1946 譯本在「反而更加實在了」之後逕接「簡言之」；完整敘事見英文附錄及福建人民出版社對照本。
      </div>
    </section>

    <section id="scans">
      <h2>書影</h2>
      <div class="books">
{gallery}
      </div>
    </section>

    <section id="appendix-1" class="article">
      <h2>附錄一：文字稿（OCR 校對）</h2>
      <h3>{html.escape(title)}</h3>
      <p class="zh">【作者簡介】{html.escape(bio)}</p>
      {zh_body}
    </section>

    <section id="appendix-2" class="article">
      <h2>附錄二：英文原文</h2>
      <h3 class="en-title">Living Philosophies Revised (1939)</h3>
      <div class="en">
{en_body}
      </div>
    </section>

    <section id="notes" class="article">
      <h2>翻译勘误与注释</h2>
      <div class="notes-content">
{notes_html}
      </div>
    </section>
  </main>
  <footer>
    本页正文保留繁体，勘误与注释用简体，因此版式与本站其他文章不同。
  </footer>
  <a class="to-top" href="#top" aria-label="回到顶部">↑</a>
</body>
</html>
"""


def main() -> None:
    OUT.write_text(build(), encoding="utf-8")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()