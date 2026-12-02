"""Build a bimbingan slide deck (slides/project/deck.json + slides/*.html) into one HTML file and a PDF.

Usage: python scripts/build_slides.py docs/bimbingan/B9_belum-dijadwalkan/slides --name Bimbingan9_Skripsi_Rahul
- Sections are concatenated in deck.json "order"; speaker notes (<aside>) are removed.
- Local images (<img src="relative/path.png">) are embedded as data URIs so the HTML/PDF is self-contained.
- The PDF (1920x1080 per page) is printed with Microsoft Edge headless (the Poppins web font needs internet).
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import re
import subprocess
from pathlib import Path

EDGE = [Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")]
PAGE_CSS = ("@page { size:1920px 1080px; margin:0 } html,body { margin:0; padding:0 }\n"
            "section { position:relative; width:1920px; height:1080px; overflow:hidden; page-break-after:always;"
            " break-after:page }\nh1,h2,h3,p,ul,ol { margin:0 } .anim { animation:none !important }\n")


def embed_images(html: str, base: Path) -> str:
    def repl(m):
        src = m.group(2)
        if src.startswith(("data:", "http")):
            return m.group(0)
        p = (base / src).resolve()
        mime = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        return f'{m.group(1)}data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}{m.group(3)}'
    return re.sub(r'(<img[^>]*?src=")([^"]+)(")', repl, html)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slides_dir", help="folder that contains project/deck.json")
    ap.add_argument("--name", required=True, help="output base name, e.g. Bimbingan9_Skripsi_Rahul")
    a = ap.parse_args()
    root = Path(a.slides_dir)
    proj = root / "project"
    deck = json.loads((proj / "deck.json").read_text(encoding="utf-8"))
    css = (proj / "deck.css").read_text(encoding="utf-8")
    fonts = "".join(f'<link rel="stylesheet" href="{f["href"]}">\n' for f in deck.get("faces", {}).values())
    parts = []
    for sid in deck["order"]:
        f = proj / "slides" / f"{sid}.html"
        html = re.sub(r"<aside>.*?</aside>\s*", "", f.read_text(encoding="utf-8"), flags=re.S)
        parts.append(embed_images(html, f.parent))
    out_html = root / f"{a.name}.html"
    out_html.write_text(f'<!doctype html><html lang="id"><head><meta charset="utf-8"><title>{deck["title"]}</title>\n'
                        f"{fonts}<style>{PAGE_CSS}{css}</style></head><body>\n" + "\n".join(parts) + "\n</body></html>\n",
                        encoding="utf-8")
    edge = next((e for e in EDGE if e.exists()), None)
    if edge is None:
        print("Edge tidak ditemukan; HTML saja:", out_html)
        return
    out_pdf = root / f"{a.name}.pdf"
    subprocess.run([str(edge), "--headless", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                    f"--print-to-pdf={out_pdf.resolve()}", out_html.resolve().as_uri()], check=True,
                   capture_output=True)
    print(f"{out_html}\n{out_pdf} ({out_pdf.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
