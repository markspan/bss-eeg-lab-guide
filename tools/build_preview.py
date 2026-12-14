"""Build a single-file HTML preview of the Lab guide wiki section.

The wiki itself is a Jekyll site with the Just the Docs theme. This script
renders the same Markdown files into one self-contained page that mimics the
wiki's look (Groningen colour scheme, sidebar navigation), so the draft can be
reviewed before it is merged into the repository.

Usage:
    python tools/build_preview.py <wiki_root> <output.html>

Conventions handled:
  * YAML front matter: title, parent, grand_parent, nav_order, has_children.
  * Relative links to other .md files in the section become in-page links
    (#page-id); links to pages elsewhere in the wiki point to the live site.
  * Images under assets/ are inlined as data: URIs.
"""
from __future__ import annotations

import base64
import html
import mimetypes
import posixpath
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import markdown
import yaml

LIVE_WIKI = "https://rug-gmw.github.io/E-department-research-wiki/"
SECTION = "lab-guide"
REPO_RAW = "https://github.com/markspan/bss-eeg-lab-guide/raw/main/"


@dataclass
class Page:
    """One Markdown page of the section."""
    rel: str                      # path relative to the wiki root, e.g. lab-guide/eeg/montages.md
    meta: dict
    body: str
    children: list["Page"] = field(default_factory=list)

    @property
    def id(self) -> str:
        stem = self.rel[:-3]
        if stem.endswith("/index"):
            stem = stem[: -len("/index")]
        return stem.replace("/", "-")

    @property
    def title(self) -> str:
        return str(self.meta.get("title", self.id))

    @property
    def order(self) -> float:
        return float(self.meta.get("nav_order", 999))


def read_page(root: Path, path: Path) -> Page:
    """Split a Markdown file into front matter and body."""
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        meta = yaml.safe_load(m.group(1)) or {}
        body = text[m.end():]
    return Page(path.relative_to(root).as_posix(), meta, body)


def build_tree(pages: list[Page]) -> Page:
    """Attach every page to its parent by title, as Just the Docs does."""
    by_title = {p.title: p for p in pages}
    root = next(p for p in pages if p.rel == f"{SECTION}/index.md")
    for p in pages:
        if p is root:
            continue
        parent = by_title.get(p.meta.get("parent"))
        if parent is None:
            raise ValueError(f"{p.rel}: unknown parent {p.meta.get('parent')!r}")
        parent.children.append(p)
    for p in pages:
        p.children.sort(key=lambda c: c.order)
    return root


def resolve_link(page: Page, href: str, ids: dict[str, str], root: Path) -> str:
    """Map a relative link in a page to a preview anchor or a live-wiki URL."""
    if re.match(r"^[a-z]+:", href) or href.startswith("#"):
        return href
    target, _, frag = href.partition("#")
    joined = posixpath.normpath(posixpath.join(posixpath.dirname(page.rel), target))
    if joined in ids:
        return f"#{ids[joined]}"
    if joined.startswith("assets/") and not joined.endswith(".md"):
        # Downloads (installers and the like) are served from the repository.
        return REPO_RAW + joined
    if joined.endswith(".md"):
        live = joined[:-3]
        live = live[: -len("index")] if live.endswith("index") else live + ".html"
        return LIVE_WIKI + live + (f"#{frag}" if frag else "")
    return href


def inline_image(page: Page, src: str, root: Path) -> str:
    """Return a data: URI for an image referenced relative to the page."""
    path = root / posixpath.normpath(posixpath.join(posixpath.dirname(page.rel), src))
    if not path.exists():
        return src
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def render(page: Page, ids: dict[str, str], root: Path) -> str:
    """Render one page body to HTML with links and images resolved."""
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "md_in_html", "toc"])
    out = md.convert(page.body)
    out = re.sub(r'href="([^"]+)"',
                 lambda m: f'href="{html.escape(resolve_link(page, html.unescape(m.group(1)), ids, root))}"', out)
    out = re.sub(r'src="([^"]+)"',
                 lambda m: f'src="{inline_image(page, html.unescape(m.group(1)), root)}"', out)
    # TODO blockquotes get their own style, so open questions stand out.
    out = re.sub(r"<blockquote>\s*<p><strong>TODO:</strong>", '<blockquote class="todo"><p><strong>To do:</strong>', out)
    out = out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    return out


def nav_html(page: Page, depth: int = 0) -> str:
    """Nested navigation list."""
    kids = "".join(nav_html(c, depth + 1) for c in page.children)
    sub = f"<ul>{kids}</ul>" if kids else ""
    return f'<li><a href="#{page.id}" data-id="{page.id}">{html.escape(page.title)}</a>{sub}</li>'


def walk(page: Page):
    yield page
    for c in page.children:
        yield from walk(c)


def main(root_dir: str, out_file: str) -> None:
    root = Path(root_dir)
    pages = [read_page(root, p) for p in sorted((root / SECTION).rglob("*.md"))]
    tree = build_tree(pages)
    ids = {p.rel: p.id for p in pages}
    ordered = list(walk(tree))
    articles = []
    for p in ordered:
        crumbs = [p.meta.get(k) for k in ("grand_parent", "parent") if p.meta.get(k)]
        crumb_html = " / ".join(
            f'<a href="#{next(q.id for q in pages if q.title == c)}">{html.escape(c)}</a>' for c in crumbs)
        articles.append(
            f'<article id="{p.id}" data-title="{html.escape(p.title)}" hidden>'
            f'<nav class="crumbs">{crumb_html}</nav>'
            f'<div class="src">{html.escape(p.rel)}</div>{render(p, ids, root)}</article>')
    template = (Path(__file__).parent / "preview_template.html").read_text(encoding="utf-8")
    out = (template.replace("{{NAV}}", f"<ul>{nav_html(tree)}</ul>")
                   .replace("{{ARTICLES}}", "\n".join(articles))
                   .replace("{{HOME}}", tree.id)
                   .replace("{{COUNT}}", str(len(pages))))
    Path(out_file).write_text(out, encoding="utf-8")
    print(f"{len(pages)} pages -> {out_file}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
