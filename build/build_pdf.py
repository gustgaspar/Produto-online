#!/usr/bin/env python3
"""Gera os PDFs do produto a partir dos arquivos Markdown.

Uso: python3 build/build_pdf.py
Requisitos: pip install markdown + Chromium (usa o do Playwright se existir).
Saída: dist/*.pdf
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DOCS = [
    ("produto/guia-ia-na-pratica-corretores.md", "guia-ia-na-pratica-corretores.pdf"),
    ("produto/prompts-50-corretores.md", "pack-50-prompts-corretores.pdf"),
    ("produto/isca-10-prompts-gratis.md", "isca-10-prompts-gratis.pdf"),
]

CSS = """
@page { size: A4; margin: 22mm 18mm; }
* { box-sizing: border-box; }
body {
  font-family: Georgia, 'Times New Roman', serif;
  color: #1a2233; font-size: 11.5pt; line-height: 1.65; margin: 0;
}
h1, h2, h3 { font-family: Helvetica, Arial, sans-serif; color: #0d1b3e; line-height: 1.25; }
h1 { font-size: 24pt; margin: 0 0 8pt; }
h2 { font-size: 16pt; margin-top: 28pt; border-bottom: 2px solid #4f7cff; padding-bottom: 6pt; page-break-after: avoid; }
h3 { font-size: 12.5pt; margin-top: 18pt; page-break-after: avoid; }
blockquote {
  background: #f2f5ff; border-left: 4px solid #4f7cff; margin: 10pt 0;
  padding: 10pt 14pt; font-family: 'Courier New', monospace; font-size: 10pt;
  page-break-inside: avoid;
}
table { border-collapse: collapse; width: 100%; font-size: 10pt; font-family: Helvetica, Arial, sans-serif; page-break-inside: avoid; }
th, td { border: 1px solid #c9d2e8; padding: 6pt 8pt; text-align: left; vertical-align: top; }
th { background: #e8eeff; }
hr { border: none; border-top: 1px solid #c9d2e8; margin: 22pt 0; }
li { margin-bottom: 4pt; }
strong { color: #0d1b3e; }
.cover { text-align: center; page-break-after: always; padding-top: 220px; }
.cover .kicker { font-family: Helvetica, Arial, sans-serif; letter-spacing: 3px; text-transform: uppercase; color: #4f7cff; font-size: 10pt; }
.cover h1 { font-size: 30pt; margin: 14pt 0; border: none; }
.cover .sub { font-size: 13pt; color: #4a556e; }
"""


def find_chromium() -> str:
    candidates = sorted(glob.glob("/opt/pw-browsers/chromium*/chrome-linux/chrome"))
    for c in candidates:
        if os.access(c, os.X_OK):
            return c
    for name in ("chromium", "chromium-browser", "google-chrome"):
        path = shutil.which(name)
        if path:
            return path
    sys.exit("Chromium não encontrado. Instale-o ou ajuste find_chromium().")


def md_to_html(md_path: str, title: str, subtitle: str) -> str:
    with open(md_path, encoding="utf-8") as f:
        body = markdown.markdown(f.read(), extensions=["tables", "fenced_code", "smarty"])
    cover = (
        f'<div class="cover"><div class="kicker">Edição 2026</div>'
        f"<h1>{title}</h1><p class=\"sub\">{subtitle}</p></div>"
    )
    return (
        f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
        f"<title>{title}</title><style>{CSS}</style></head>"
        f"<body>{cover}{body}</body></html>"
    )


TITLES = {
    "guia-ia-na-pratica-corretores.md": (
        "IA na Prática para Corretores de Imóveis",
        "Economize 2 horas por dia com IA — sem saber nada de tecnologia",
    ),
    "prompts-50-corretores.md": (
        "Pack: 50 Prompts Prontos",
        "Para corretores de imóveis — organizados por tarefa",
    ),
    "isca-10-prompts-gratis.md": (
        "10 Prompts que Economizam 2h/dia",
        "Material gratuito para corretores de imóveis",
    ),
}


def main() -> None:
    chrome = find_chromium()
    dist = os.path.join(ROOT, "dist")
    os.makedirs(dist, exist_ok=True)
    for md_rel, pdf_name in DOCS:
        md_path = os.path.join(ROOT, md_rel)
        title, subtitle = TITLES[os.path.basename(md_rel)]
        html = md_to_html(md_path, title, subtitle)
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
            tmp.write(html)
            tmp_path = tmp.name
        out = os.path.join(dist, pdf_name)
        subprocess.run(
            [
                chrome, "--headless", "--disable-gpu", "--no-sandbox",
                "--no-pdf-header-footer", f"--print-to-pdf={out}", f"file://{tmp_path}",
            ],
            check=True, capture_output=True,
        )
        os.unlink(tmp_path)
        print(f"OK  {pdf_name}  ({os.path.getsize(out) // 1024} KB)")


if __name__ == "__main__":
    main()
