"""Quick-read PDF of the paper without a TeX installation.

pandoc (LaTeX -> JSON AST) -> math rendered to SVG by matplotlib mathtext -> HTML -> weasyprint PDF.
This is an inspection copy; layout differs from a pdflatex compile.
Usage: python build_quick_pdf.py [out.pdf]
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
TEX = HERE / "m3_feo_isfeo_mineral_v6.tex"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "m3_feo_isfeo_mineral_v6_quickread.pdf"
MATHDIR = HERE / "_math"
MATHDIR.mkdir(exist_ok=True)

SUBS = [
    (r"\operatorname{logit}", r"\mathrm{logit}"), (r"\operatorname{atan2}", r"\mathrm{atan2}"),
    (r"\operatorname", r"\mathrm"), (r"\bmod", r"\ \mathrm{mod}\ "), (r"\textmu", r"\mu"),
    (r"\text{", r"\mathrm{"), (r"\left", ""), (r"\right", ""), (r"\,", r"\ "), (r"\qquad", r"\quad"),
    (r"\textbf{", r"\mathbf{"), (r"\{", r"\{"),
]


def mathtext(tex):
    t = tex.strip()
    for a, b in SUBS:
        t = t.replace(a, b)
    t = re.sub(r"\\le(?![a-z])", r"\\leq", t)
    t = re.sub(r"\\ge(?![a-z])", r"\\geq", t)
    t = re.sub(r"\\(hat|bar|mathbf|widehat)\s+([A-Za-z])", r"\\\1{\2}", t)
    return t


def render(tex, display):
    key = hashlib.md5((tex + str(display)).encode()).hexdigest()[:12]
    path = MATHDIR / f"m{key}.svg"
    if not path.exists():
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, f"${mathtext(tex)}$", fontsize=13 if display else 11.5)
        try:
            fig.savefig(path, format="svg", bbox_inches="tight", pad_inches=0.02, transparent=True)
        except Exception:
            plt.close(fig)
            return None
        plt.close(fig)
    return path


def walk(x):
    if isinstance(x, list):
        return [walk(i) for i in x]
    if isinstance(x, dict):
        if x.get("t") == "Math":
            kind, tex = x["c"]
            display = kind["t"] == "DisplayMath"
            p = render(tex, display)
            if p is None:
                return {"t": "Code", "c": [["", [], []], tex]}
            cls = "dmath" if display else "imath"
            m = re.search(r'height="([0-9.]+)pt"', p.read_text())
            attrs = [["style", f"height:{float(m.group(1)) * 0.92:.2f}pt"]] if m else []
            img = {"t": "Image", "c": [["", [cls], attrs], [], [str(p), ""]]}
            return img
        return {k: walk(v) for k, v in x.items()}
    return x


CSS = """
@page { size: A4; margin: 2cm; @bottom-center { content: counter(page); font-size: 9pt; } }
body { font-family: 'DejaVu Serif', serif; font-size: 10.5pt; line-height: 1.38; }
h1.title { font-size: 16pt; text-align: center; } .subtitle, .author, .date { text-align: center; }
h1 { font-size: 13.5pt; margin-top: 1.2em; } h2 { font-size: 12pt; } h3 { font-size: 11pt; }
img.imath { vertical-align: -0.3em; }
img.dmath { display: block; margin: 0.6em auto; }
figure { margin: 0.8em 0; text-align: center; page-break-inside: avoid; }
figure img { max-width: 100%; } figcaption { font-size: 9pt; text-align: left; }
table { border-collapse: collapse; margin: 0.6em auto; font-size: 8.5pt; page-break-inside: avoid; }
th, td { padding: 2px 6px; border-bottom: 0.5px solid #bbb; } caption { font-size: 9pt; }
.abstract { margin: 0 2em; font-size: 9.8pt; }
"""


def main():
    src = TEX.read_text()
    src = re.sub(r"\\todo\{", r"\\textbf{TODO: ", src)
    src = re.sub(r"\\textmu\s*m", "\u00b5m", src)
    ast = json.loads(subprocess.run(["pandoc", "-f", "latex", "-t", "json"], input=src,
                                    capture_output=True, text=True, check=True).stdout)
    ast = walk(ast)
    css = HERE / "_quick.css"
    css.write_text(CSS)
    html = HERE / "_quick.html"
    subprocess.run(["pandoc", "-f", "json", "-t", "html5", "-s", "--css", str(css),
                    "--resource-path", f"{HERE}:{HERE/'figs'}", "--metadata", "lang=en",
                    "-o", str(html)], input=json.dumps(ast), text=True, check=True)
    h = html.read_text()
    h = re.sub(r'src="(?!/)([^"]+\.png)"', lambda m: f'src="{(HERE/"figs"/Path(m.group(1)).name).as_uri()}"', h)
    html.write_text(h)
    from weasyprint import HTML
    HTML(filename=str(html), base_url=str(HERE)).write_pdf(str(OUT))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
