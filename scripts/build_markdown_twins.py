"""Generate Markdown twins (``index.md``) for all hand-written HTML pages.

Generated pages under ``web/drugs/<slug>/`` and ``web/hospitals/<slug>/``
already write their own ``index.md`` twins. This script converts every
hand-written HTML page (homepage, hubs, explainers, notes, skills) into a
clean, standalone Markdown twin so AI agents and ``Accept: text/markdown``
clients can fetch any page on troveproject.com as plain Markdown.

Usage: ``uv run python scripts/build_markdown_twins.py``
"""

from __future__ import annotations

import html
import re
from html.parser import HTMLParser
from pathlib import Path

SITE = "https://troveproject.com"
WEB = Path("web")

HAND_WRITTEN_PAGES: list[tuple[str, str]] = [
    ("web/index.html", "/"),
    ("web/hospitals/index.html", "/hospitals/"),
    ("web/drugs/index.html", "/drugs/"),
    ("web/notes/index.html", "/notes/"),
    ("web/notes/charity-care-gap/index.html", "/notes/charity-care-gap/"),
    ("web/docs/index.html", "/docs/"),
    ("web/docs/hcris/index.html", "/docs/hcris/"),
    ("web/docs/schedule-h/index.html", "/docs/schedule-h/"),
    ("web/docs/fda-nme/index.html", "/docs/fda-nme/"),
    ("web/docs/new-molecular-entity/index.html", "/docs/new-molecular-entity/"),
    ("web/docs/fda-approval-package/index.html", "/docs/fda-approval-package/"),
    ("web/docs/drug-trials-snapshot/index.html", "/docs/drug-trials-snapshot/"),
    ("web/skills/index.html", "/skills/"),
    ("web/skills/fda-analyst/index.html", "/skills/fda-analyst/"),
    ("web/skills/hcris-analyst/index.html", "/skills/hcris-analyst/"),
]

SKIP_TAGS = {
    "head",
    "style",
    "script",
    "nav",
    "svg",
    "noscript",
    "footer",
    "input",
    "select",
    "button",
}
SKIP_CLASSES = {
    "breadcrumb",
    "skip",
    "board-controls",
    "board-more",
    "search-box",
    "toast",
    "gapkey",
}
VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


def _abs_url(href: str) -> str:
    if href.startswith("/"):
        return f"{SITE}{href}"
    return href


class _HtmlToMd(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip_depth = 0
        self.in_pre = False
        self.in_code = False
        self.in_table = False
        self.table_rows: list[list[str]] = []
        self.cur_row: list[str] = []
        self.cur_cell: list[str] = []
        self.in_cell = False
        self.link_stack: list[tuple[str, list[str]]] = []
        self.list_depth = 0

    def _emit(self, text: str) -> None:
        if self.link_stack:
            self.link_stack[-1][1].append(text)
        elif self.in_cell:
            self.cur_cell.append(text)
        else:
            self.out.append(text)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        classes = set((attr_map.get("class") or "").split())
        if self.skip_depth > 0:
            if tag not in VOID_TAGS:
                self.skip_depth += 1
            return
        if tag in SKIP_TAGS or (classes & SKIP_CLASSES):
            if tag not in VOID_TAGS:
                self.skip_depth = 1
            return
        if tag == "h1":
            self._emit("\n# ")
        elif tag == "h2":
            self._emit("\n\n## ")
        elif tag == "h3":
            self._emit("\n\n### ")
        elif tag == "p":
            if not self.in_cell:
                self._emit("\n\n")
        elif tag == "br":
            self._emit(" " if self.in_cell else "\n")
        elif tag in ("ul", "ol"):
            self.list_depth += 1
            self._emit("\n")
        elif tag == "li":
            indent = "  " * max(self.list_depth - 1, 0)
            self._emit(f"\n{indent}- ")
        elif tag == "summary":
            self._emit("\n\n### ")
        elif tag == "pre":
            self.in_pre = True
            self._emit("\n\n```\n")
        elif tag == "code":
            self.in_code = True
            if not self.in_pre:
                self._emit("`")
        elif tag == "strong" or tag == "b":
            self._emit("**")
        elif tag == "em" or tag == "i":
            self._emit("*")
        elif tag == "a":
            href = (attr_map.get("href") or "").strip()
            self.link_stack.append((href, []))
        elif tag == "table":
            self.in_table = True
            self.table_rows = []
        elif tag == "tr" and self.in_table:
            self.cur_row = []
        elif tag in ("th", "td") and self.in_table:
            self.in_cell = True
            self.cur_cell = []

    def handle_endtag(self, tag: str) -> None:
        if self.skip_depth > 0:
            self.skip_depth -= 1
            return
        if tag in ("h1", "h2", "h3", "summary"):
            self._emit("\n")
        elif tag in ("ul", "ol"):
            self.list_depth = max(0, self.list_depth - 1)
            self._emit("\n")
        elif tag == "pre":
            self.in_pre = False
            self._emit("\n```\n")
        elif tag == "code":
            if not self.in_pre:
                self._emit("`")
            self.in_code = False
        elif tag == "strong" or tag == "b":
            self._emit("**")
        elif tag == "em" or tag == "i":
            self._emit("*")
        elif tag == "a" and self.link_stack:
            href, parts = self.link_stack.pop()
            label = re.sub(r"\s+", " ", "".join(parts)).strip()
            if not label:
                return
            if href and not href.startswith("#"):
                self._emit(f"[{label}]({_abs_url(href)})")
            else:
                self._emit(label)
        elif tag in ("th", "td") and self.in_cell:
            cell_txt = re.sub(r"\s+", " ", "".join(self.cur_cell)).strip()
            cell_txt = cell_txt.replace("|", "\\|")
            self.cur_row.append(cell_txt)
            self.in_cell = False
            self.cur_cell = []
        elif tag == "tr" and self.in_table:
            if any(self.cur_row):
                self.table_rows.append(self.cur_row)
            self.cur_row = []
        elif tag == "table" and self.in_table:
            self.in_table = False
            if self.table_rows:
                ncols = max(len(r) for r in self.table_rows)
                lines = ["\n"]
                for i, row in enumerate(self.table_rows):
                    padded = row + [""] * (ncols - len(row))
                    lines.append("| " + " | ".join(padded) + " |")
                    if i == 0:
                        lines.append("|" + "|".join("---" for _ in range(ncols)) + "|")
                lines.append("\n")
                self.out.append("\n".join(lines))

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        if self.in_pre:
            self._emit(data)
            return
        text = re.sub(r"[ \t\r\n]+", " ", data)
        if text:
            self._emit(text)

    def render(self) -> str:
        raw = "".join(self.out)
        # Clean whitespace around newlines and collapse excess blank lines.
        lines = [line.rstrip() if not line.startswith("```") else line for line in raw.splitlines()]
        cleaned: list[str] = []
        in_code = False
        for line in lines:
            if line.startswith("```"):
                in_code = not in_code
                cleaned.append(line)
                continue
            if in_code:
                cleaned.append(line)
            else:
                s = line.strip() if not line.startswith("  - ") else line.rstrip()
                cleaned.append(s)
        text = "\n".join(cleaned)
        text = re.sub(r"\n{3,}", "\n\n", text).strip()
        return text


def convert_html(html_text: str, page_path: str) -> str:
    parser = _HtmlToMd()
    parser.feed(html_text)
    body = parser.render()
    m_date = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})"', html_text)
    updated = f" (updated {m_date.group(1)})" if m_date else ""
    canonical = f"{SITE}{page_path}"
    footer = (
        f"\n\n---\n\nCanonical HTML: {canonical}{updated}. "
        f"Overview for LLMs: {SITE}/llms.txt · Full briefing: {SITE}/llms-full.txt. "
        "Source code (MIT): https://github.com/cbetz/trove. Not medical, legal, or financial advice.\n"
    )
    return html.unescape(body) + footer


def write_all() -> int:
    count = 0
    for src_s, page_path in HAND_WRITTEN_PAGES:
        src = Path(src_s)
        out = src.with_name("index.md")
        out.write_text(convert_html(src.read_text(), page_path))
        count += 1
    print(f"  → wrote {count} Markdown twins for hand-written pages")
    return count


if __name__ == "__main__":
    write_all()
