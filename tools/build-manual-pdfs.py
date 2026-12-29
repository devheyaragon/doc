#!/usr/bin/env python3
"""Builds the PDFs of the user manual (UserGuide-ARAGON2, Handbuch, Guide de l'utilisateur) from their .md files.

  tools/build-manual-pdfs.py            all three languages

Needs pandoc 3 and WeasyPrint (pip install weasyprint). Not build-guide-pdfs.sh: that one goes through LaTeX, which
drops the HTML headings of the manual (<h2 id="konfigsat">). Their ids are jump marks: the Maestro page and the setup
help of the Aragon AI Chat open the PDF at these chapters, so this script stops when one of them is missing.
Links to other guides (ui-guide.md#system) become links to the PDF next to this one, at the same chapter.
"""
import re
import subprocess
import sys
from pathlib import Path

import pypdf
import weasyprint

ROOT = Path(__file__).resolve().parent.parent
MANUALS = (("en", "English/User Guide/UserGuide-ARAGON2.md", "User Guide"),
           ("de", "Deutsch/Handbuch/Handbuch-ARAGON2.md", "Handbuch"),
           ("fr", "Français/Guide de l'utilisateur/Guide-de-l-utilisateur-ARAGON2.md", "Guide de l'utilisateur"))
# Used by aragon-maestro (app/en.json, help-*) and aragon-ai (aragon-system-mcp, setup_steps.py)
MARKS = {"Anhang1", "proServ", "x1", "allknx", "svs", "aufstellung", "konfigsat", "verbindung", "sprache", "gateway",
         "update", "konfiggate", "sonos"}
CSS = """
@page { size: A4; margin: 2cm; @bottom-center { content: counter(page); font: 9pt "DejaVu Sans", sans-serif; } }
html { font: 10pt/1.4 "DejaVu Sans", sans-serif; }
body { max-width: none; margin: 0; padding: 0; color: #000; }
h1, h2, h3 { line-height: 1.2; break-after: avoid; }
h1 { font-size: 18pt; margin: 18pt 0 8pt; }
h2 { font-size: 13pt; margin: 14pt 0 6pt; }
p, ul, ol, blockquote, table { margin: 0 0 7pt; }
p.title { break-after: avoid; }
ul, ol { padding-left: 16pt; }
li { margin-bottom: 2pt; }
li > p { margin-bottom: 3pt; }
blockquote { margin-left: 0; padding: 0 0 0 10pt; border-left: 2pt solid #bbb; color: #000; }
img { max-width: 100%; }
hr { border: 0; border-top: 0.5pt solid #999; margin: 12pt 0; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; }
th, td { border: 0.5pt solid #999; padding: 3pt 5pt; text-align: left; vertical-align: top; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 9pt; }
a { color: #00408a; }
"""


def pdf_link(folder: Path, name: str, mark: str) -> str:
    """./name.pdf#mark. "./" is needed: without it Chrome takes "ui-guide.de.pdf" for a web address."""
    if not mark:
        return f"./{name}.pdf"
    # LaTeX (build-guide-pdfs.sh) writes other letters than a-z as uxe4 and the like
    wanted = "".join(c if c.isascii() else f"ux{ord(c):x}" for c in mark)
    if wanted not in {n.lstrip("/") for n in pypdf.PdfReader(folder / f"{name}.pdf").named_destinations}:
        sys.exit(f"{name}.pdf has no chapter '{mark}': build it first, or correct the link")
    return f"./{name}.pdf#{wanted}"


for lang, path, title in MANUALS:
    md = ROOT / path
    html = subprocess.run(["pandoc", md.name, "-f", "gfm", "-t", "html5", "-s", "--embed-resources", "-M", f"title={title}",
                           "-M", f"lang={lang}", "-M", "document-css=false"], cwd=md.parent, check=True, capture_output=True, text=True).stdout
    html = re.sub(r'href="([\w.-]+)\.md(?:#([^"]*))?"', lambda m: f'href="{pdf_link(md.parent, m[1], m[2] or "")}"', html)
    html = re.sub(r"<p><strong>([^<]*)</strong></p>", r'<p class="title"><strong>\1</strong></p>', html)   # a title: stays with the text below
    out = md.with_suffix(".pdf")
    # no base_url: the links to the other guides stay relative (the pictures are inside the HTML)
    weasyprint.HTML(string=html).write_pdf(out, stylesheets=[weasyprint.CSS(string=CSS)])
    pdf = pypdf.PdfReader(out)
    missing = MARKS - {n.lstrip("/") for n in pdf.named_destinations}
    if missing:
        sys.exit(f"{out.name}: jump marks missing: {', '.join(sorted(missing))}")
    print(f"built {out.relative_to(ROOT)} ({len(pdf.pages)} pages)")
