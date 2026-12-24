"""Build the article from build/article.md.

    python build/build.py [--html-only]

Writes, next to this folder:
    10-best-data-viz-2026.ipynb   executed notebook (prompts, code, charts)
    10-best-data-viz-2026.html    self-contained article (images and audio embedded)
    figures/                      every image as a standalone file
    taxi_jazz.wav                 written by the Train.Jazz recreation

Needs: matplotlib seaborn plotly kaleido pandas scipy scikit-learn vega_datasets
       nbformat nbclient ipykernel markdown pygments
"""
import base64
import html
import re
import sys
from pathlib import Path

import markdown
import matplotlib
import nbformat
from nbclient import NotebookClient
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent
FIGS = ROOT / "figures"
NAME = "10-best-data-viz-2026"
CREDIT = "Author: Shelby Temple; made with Claude Fable 5.2"

# Runs before the article's cells and is removed afterwards: keeps the figure
# margins exactly as drawn and makes Plotly emit a static image for the page.
HIDDEN_SETUP = """%config InlineBackend.print_figure_kwargs = {"bbox_inches": None}
import plotly.io as pio
pio.renderers.default = "png"
pio.renderers["png"].scale = 1.6
"""


# ---------------------------------------------------------------- parse
def parse(text):
    blocks, md, lines, i = [], [], text.splitlines(), 0

    def flush():
        if "".join(md).strip():
            blocks.append(("md", "\n".join(md).strip()))
        md.clear()

    while i < len(lines):
        line = lines[i]
        if line.startswith("::prompt"):
            flush()
            j = lines.index("::end", i)
            blocks.append(("prompt", "\n".join(lines[i + 1:j])))
            i = j
        elif line.startswith("::"):
            flush()
            kind, _, rest = line[2:].partition(" ")
            blocks.append((kind, [part.strip() for part in rest.split("|")]))
        else:
            md.append(line)
        i += 1
    flush()
    return blocks


def chart_source(name):
    return (BUILD / "charts" / f"{name}.py").read_text(encoding="utf-8").strip()


def code_caption(name, library):
    n = sum(1 for line in chart_source(name).splitlines() if line.strip())
    return f"Drawn from real data by the code above ({n} lines of {library}). {CREDIT}"


# ---------------------------------------------------------------- editorial figures
def render_editorial():
    style = chart_source("00_style")
    for script in sorted((BUILD / "editorial").glob("*.py")):
        scope = {}
        exec(style, scope)
        plt.show = lambda *a, _n=script.stem, **k: (
            plt.gcf().savefig(FIGS / f"{_n}.png", facecolor=plt.gcf().get_facecolor()), plt.close("all"))
        exec(compile(script.read_text(encoding="utf-8"), script.name, "exec"), scope)


# ---------------------------------------------------------------- notebook
def build_notebook(blocks):
    nb = nbformat.v4.new_notebook()
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    cells, chart_cells = [], {}

    def add_md(text):
        if cells and cells[-1].cell_type == "markdown":
            cells[-1].source += "\n\n" + text
        else:
            cells.append(nbformat.v4.new_markdown_cell(text))

    for kind, body in blocks:
        if kind == "md":
            add_md(body)
        elif kind == "dek":
            add_md(f"*{' | '.join(body)}*\n\n**By Shelby Temple**")
        elif kind == "figure":
            add_md(f"![{body[2]}](figures/{body[0]})\n\n<sub>{body[1]}</sub>")
        elif kind == "prompt":
            add_md(f"**Prompt**\n\n```text\n{body}\n```")
        elif kind == "code":
            cells.append(nbformat.v4.new_code_cell(chart_source(body[0])))
            chart_cells[body[0]] = cells[-1]
            if len(body) > 1:
                add_md(f"<sub>{code_caption(*body)}</sub>")
        elif kind == "audio":
            cells.append(nbformat.v4.new_code_cell(f'from IPython.display import Audio\nAudio("{body[0]}")'))
            add_md(f"<sub>{body[1]}</sub>")

    nb.cells = [nbformat.v4.new_code_cell(HIDDEN_SETUP)] + cells
    NotebookClient(nb, timeout=600, kernel_name="python3",
                   resources={"metadata": {"path": str(ROOT)}}).execute()
    nb.cells = nb.cells[1:]
    count = 0
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        count += 1
        cell.execution_count = count
        cell.outputs = [o for o in cell.outputs if o.output_type in ("display_data", "execute_result")]
        for out in cell.outputs:
            if out.output_type == "execute_result":
                out.execution_count = count
    for name, cell in chart_cells.items():
        for out in cell.outputs:
            if "image/png" in out.get("data", {}):
                (FIGS / f"{name}.png").write_bytes(base64.b64decode(out.data["image/png"]))
    nbformat.validate(nb)
    nbformat.write(nb, ROOT / f"{NAME}.ipynb")


# ---------------------------------------------------------------- html
def data_uri(path):
    mime = {".png": "image/png", ".jpg": "image/jpeg", ".wav": "audio/wav"}[path.suffix]
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def md_html(text):
    out = markdown.markdown(text, extensions=["extra"])
    out = re.sub(r"<h2>(.*?)</h2>", lambda m: f'<h2 id="{slug(re.sub("<.*?>", "", m.group(1)))}">{m.group(1)}</h2>', out)
    return out.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')


def figure_html(src, caption, alt, cls="wide"):
    return (f'<figure class="{cls}"><img src="{data_uri(src)}" alt="{html.escape(alt)}">'
            f"<figcaption>{html.escape(caption)}</figcaption></figure>")


def build_html(blocks):
    fmt = HtmlFormatter(cssclass="hl")
    dark = HtmlFormatter(cssclass="hl", style="github-dark")
    parts, title, dek, ranks = [], "", "", []
    for kind, body in blocks:
        if kind == "md":
            if body.startswith("# "):
                first, _, body = body.partition("\n")
                title = first[2:]
            ranks += re.findall(r"^## (\d+)\. (.*)$", body, flags=re.M)
            if body.strip():
                parts.append(md_html(body))
        elif kind == "dek":
            dek = " | ".join(body)
        elif kind == "figure":
            cls = "hero" if body[0].startswith("00_") else "wide"
            parts.append(figure_html(FIGS / body[0], body[1], body[2], cls))
        elif kind == "prompt":
            parts.append(f'<div class="prompt"><span class="tag">Prompt</span><p>{html.escape(" ".join(body.split()))}</p></div>')
        elif kind == "code":
            src = chart_source(body[0])
            n = sum(1 for line in src.splitlines() if line.strip())
            parts.append(
                f'<details class="code"><summary><span class="tag">Python</span> {n} lines'
                f'<span class="hint"></span></summary><button class="copy" type="button">Copy</button>'
                f"{highlight(src, PythonLexer(), fmt)}</details>")
            if len(body) > 1:
                alt = re.search(r'frame\(fig,\s*f?"(.*?)",', src, flags=re.S)
                parts.append(figure_html(FIGS / f"{body[0]}.png", code_caption(*body),
                                         "Chart: " + (alt.group(1) if alt else body[0])))
        elif kind == "audio":
            parts.append(f'<figure class="audio"><audio controls preload="none" src="{data_uri(ROOT / body[0])}">'
                         f"</audio><figcaption>{html.escape(body[1])}</figcaption></figure>")

    nav = "".join(f'<a href="#{slug(f"{n}. {name}")}" title="{html.escape(name)}">{n}</a>' for n, name in ranks)
    css = (BUILD / "article.css").read_text(encoding="utf-8")
    css += fmt.get_style_defs(".hl") + "\n@media (prefers-color-scheme: dark){" + dark.get_style_defs(".hl") + "}"
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(dek)}">
<meta name="author" content="Shelby Temple">
<style>
{css}
</style>
</head>
<body>
<article>
<header>
<p class="kicker">Data visualization &middot; 2026 in review</p>
<h1>{html.escape(title)}</h1>
<p class="dek">{html.escape(dek)}</p>
<p class="byline">By <strong>Shelby Temple</strong></p>
</header>
<nav class="countdown" aria-label="Jump to a ranking"><span>Jump to</span>{nav}</nav>
{chr(10).join(parts)}
</article>
<script>
document.querySelectorAll(".copy").forEach(function (button) {{
  button.addEventListener("click", function () {{
    var code = button.parentElement.querySelector("pre").innerText;
    navigator.clipboard.writeText(code).then(function () {{
      button.textContent = "Copied";
      setTimeout(function () {{ button.textContent = "Copy"; }}, 1500);
    }});
  }});
}});
</script>
</body>
</html>
"""
    (ROOT / f"{NAME}.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    FIGS.mkdir(exist_ok=True)
    blocks = parse((BUILD / "article.md").read_text(encoding="utf-8"))
    if "--html-only" not in sys.argv:      # reuse the figures from the last full build
        render_editorial()
        build_notebook(blocks)
    build_html(blocks)
    for path in (ROOT / f"{NAME}.ipynb", ROOT / f"{NAME}.html"):
        print(f"{path.name}: {path.stat().st_size / 1e6:.1f} MB")
