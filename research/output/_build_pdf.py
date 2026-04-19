"""Build styled feasibility report PDF.

Pipeline: research.md -> HTML (pandoc) -> wrap in themed template -> Chrome headless -> PDF.
"""
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
MD = HERE / "research.md"
CSS = HERE / "_theme.css"
HTML = HERE / "feasibility-report.html"
PDF = HERE / "feasibility-report.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def md_to_body_html(md_text: str) -> str:
    # drop YAML frontmatter if present
    if md_text.startswith("---"):
        end = md_text.find("\n---", 3)
        if end != -1:
            md_text = md_text[end + 4 :].lstrip()
    result = subprocess.run(
        ["uv", "tool", "run", "pypandoc", "pandoc",
         "-f", "markdown+pipe_tables+backtick_code_blocks+fenced_code_blocks+auto_identifiers",
         "-t", "html5",
         "--no-highlight"],
        input=md_text, capture_output=True, text=True, check=True,
    )
    return result.stdout


def extract_toc(md_text: str) -> list[tuple[str, str]]:
    # Return [(num, title)] for each top-level "# N. Title" heading.
    items = []
    for line in md_text.splitlines():
        m = re.match(r"^#\s+(\d+)\.\s+(.+?)\s*$", line)
        if m:
            items.append((m.group(1), m.group(2).strip()))
    return items


def slugify(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", s)


COVER_HTML = """
<div class="cover" style="background-color:#0f2b2e !important; color:#faf8f4; -webkit-print-color-adjust:exact !important; print-color-adjust:exact !important;">
  <div class="cover-accent-block-2"></div>
  <div class="cover-accent-block"></div>
  <div>
    <div class="eyebrow">Feasibility Analysis · 2026</div>
    <div class="title-block">
      <h1 class="cover-title">Project Midfield</h1>
      <h2 class="cover-subtitle">A UAE-incorporated football analytics venture<br/>from concept to Phase-3 global expansion</h2>
      <div class="cover-rule"></div>
      <p class="cover-lead">
        This pack answers whether a three-module platform — performance testing,
        computer-vision video analysis, and wearable-health integration — can launch
        profitably in the UAE, scale across Saudi Arabia and the GCC, and expand
        globally. It sets out the competitor landscape, business model, partnership
        strategy, regulatory architecture, a phased go-to-market, and the risks.
      </p>
    </div>
  </div>

  <div class="cover-meta">
    <div>
      <span class="label">Prepared</span>
      <span class="value">19 April 2026</span>
    </div>
    <div>
      <span class="label">Scope</span>
      <span class="value">Feasibility · pre-launch</span>
    </div>
    <div>
      <span class="label">Status</span>
      <span class="value">Confidential — for founders</span>
    </div>
  </div>
</div>
"""


def build_toc_html(items: list[tuple[str, str]]) -> str:
    rows = []
    for num, title in items:
        rows.append(
            f'<li><span class="toc-num">{num.zfill(2)}</span>'
            f'<span class="toc-title">{title}</span></li>'
        )
    return (
        '<section class="toc-page">'
        '<h1>Contents</h1>'
        '<div class="toc-rule"></div>'
        f'<ul>{"".join(rows)}</ul>'
        '</section>'
    )


def main() -> None:
    md_text = MD.read_text(encoding="utf-8")
    css = CSS.read_text(encoding="utf-8")

    body_html = md_to_body_html(md_text)
    toc_items = extract_toc(md_text)
    toc_html = build_toc_html(toc_items)

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Project Midfield — Feasibility Analysis</title>
<style>
{css}
</style>
</head>
<body>
{COVER_HTML}
{toc_html}
<main class="body-wrap">
{body_html}
</main>
</body>
</html>
"""
    HTML.write_text(doc, encoding="utf-8")
    print(f"Wrote {HTML} ({HTML.stat().st_size} bytes)")

    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--hide-scrollbars",
        "--virtual-time-budget=10000",
        f"--print-to-pdf={PDF}",
        f"file://{HTML}",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("Chrome stderr:", result.stderr, file=sys.stderr)
        sys.exit(result.returncode)
    print(f"Wrote {PDF} ({PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
