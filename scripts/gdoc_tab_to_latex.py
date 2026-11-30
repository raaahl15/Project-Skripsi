"""Convert one tab of the thesis Google Doc (saved `read_doc` JSON) to a LaTeX chapter body (conventions: docs/PANDUAN-GDOCS.md).

    python -I scripts/gdoc_tab_to_latex.py <read_doc.json> <tabId> <out.tex>

- HEADING_1 -> \\chapter{<second line>} ; HEADING_2 -> \\section ; HEADING_3 -> \\subsection (typed numbers "I.2." removed)
- NORMAL_TEXT -> paragraph; italic runs -> \\textit{}; bold runs -> \\textbf{}
- [@a; @b] -> \\cite{a,b}
- bulleted paragraphs -> enumerate (DECIMAL glyph) or itemize
- "$$...$$ (II.3)" paragraph -> equation with \\label{eq:II-3}; the next "dengan ..." paragraph gets \\noindent
- "Tabel II.1. <judul>" paragraph + following Docs table -> table/tabularx with \\label{tab:II-1} (caption above)
- image paragraph + following "Gambar III.2. <judul>" paragraph -> figure with \\label{fig:III-2} (caption below);
  image files are taken from the repo path in the raw.githubusercontent URL (thesis/figures/ or results/)
- in-text "Tabel II.1", "Gambar III.2", "Persamaan II.7" -> \\ref{} (the template numbers them 2.1, 3.2, (2.7))
- Greek letters, sub/superscripts, x_k, sqrt, minus etc. in body text -> inline math
- the grey italic "Draf berbantuan AI ..." note paragraph is skipped
"""
import json
import re
import sys

LATEX_ESC = {"\\": r"\textbackslash{}", "%": r"\%", "&": r"\&", "#": r"\#", "_": r"\_", "$": r"\$", "{": r"\{", "}": r"\}",
             "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
GREEK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon", "θ": "theta", "κ": "kappa", "λ": "lambda",
         "μ": "mu", "ν": "nu", "ξ": "xi", "π": "pi", "ρ": "rho", "σ": "sigma", "τ": "tau", "φ": "phi", "χ": "chi", "ψ": "psi",
         "ω": "omega", "Γ": "Gamma", "Δ": "Delta", "Θ": "Theta", "Λ": "Lambda", "Σ": "Sigma", "Φ": "Phi", "Ω": "Omega"}
SUB = {**{chr(0x2080 + i): str(i) for i in range(10)}, "ᵢ": "i", "ⱼ": "j", "ₖ": "k"}
SYM = {"−": "-", "≥": r"\geq", "≤": r"\leq", "≈": r"\approx", "×": r"\times", "·": r"\cdot", "±": r"\pm", "∂": r"\partial",
       "→": r"\rightarrow", "∣": r"\mid"}
TOKEN = re.compile(r"√?(?:Ī|[A-Za-zͰ-Ͽ]̄?|\d+)(?:[₀-₉ᵢⱼₖ]+|_[A-Za-z0-9]+|[²′])*"
                   r"|[−≥≤≈×·±∂→∣]")
RAW = "https://raw.githubusercontent.com/"


def esc(s: str) -> str:
    return "".join(LATEX_ESC.get(c, c) for c in s)


def label_of(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def tok_math(t: str) -> str:
    if t in SYM:
        return SYM[t]
    root = t.startswith("√")
    t = t[1:] if root else t
    m = re.match(r"(Ī|[A-Za-zͰ-Ͽ]̄?|\d+)(.*)", t)
    base, rest = m.group(1), m.group(2)
    if base == "Ī":
        b = r"\bar{I}"
    elif base.endswith("̄"):
        b = r"\bar{" + GREEK.get(base[0], base[0]) + "}" if base[0] not in GREEK else r"\bar{\%s}" % GREEK[base[0]]
    elif base in GREEK:
        b = "\\" + GREEK[base] + " "
    else:
        b = base
    sub, sup = "", ""
    for s in re.findall(r"[₀-₉ᵢⱼₖ]+|_[A-Za-z0-9]+|[²′]", rest):
        if s == "²":
            sup += "2"
        elif s == "′":
            sup += r"\prime"
        elif s.startswith("_"):
            sub += r"\mathrm{%s}" % s[1:] if len(s) > 2 and s[1:].isalpha() else s[1:]
        else:
            sub += "".join(SUB[c] for c in s)
    out = b.strip() if not (sub or sup) else b
    out = out + ("_{%s}" % sub if sub else "") + ("^{%s}" % sup if sup else "")
    return r"\sqrt{%s}" % out.strip() if root else out.strip()


PATH = re.compile(r"([\w.\-]+(?:/[\w.\-]*)+)")


def text_to_latex(raw: str) -> str:
    """Escape plain text; turn Greek/sub/superscript/underscore tokens into inline math (file paths stay plain text)."""
    parts = PATH.split(raw)
    if len(parts) > 1:
        return "".join(esc(p) if i % 2 else _text_to_latex(p) for i, p in enumerate(parts))
    return _text_to_latex(raw)


def _text_to_latex(raw: str) -> str:
    out, pos = [], 0
    for m in TOKEN.finditer(raw):
        t = m.group(0)
        is_math = any(ord(c) > 127 for c in t) or "_" in t
        if not is_math:
            continue
        out.append(esc(raw[pos:m.start()]))
        out.append("$" + tok_math(t) + "$")
        pos = m.end()
    out.append(esc(raw[pos:]))
    s = "".join(out)
    s = s.replace("…", r"\ldots{}").replace("µ", r"\textmu{}").replace("°", r"\textdegree{}")
    return re.sub(r"\$\s*\$", " ", s.replace("$ $", " "))  # merge adjacent math with a thin gap


def refs(s: str) -> str:
    s = re.sub(r"Tabel ([IVX]+)\.(\d+)(?!\d|\.\d)", r"Tabel~\\ref{tab:\1-\2}", s)
    s = re.sub(r"Gambar ([IVX]+)\.(\d+)(?!\d|\.\d)", r"Gambar~\\ref{fig:\1-\2}", s)
    s = re.sub(r"Persamaan ([IVX]+)\.(\d+)[–-]([IVX]+)\.(\d+)", r"Persamaan~(\\ref{eq:\1-\2})--(\\ref{eq:\3-\4})", s)
    s = re.sub(r"Persamaan ([IVX]+)\.(\d+)(?!\d|\.\d)", r"Persamaan~(\\ref{eq:\1-\2})", s)
    return s


def run_text(run) -> str:
    tr = run.get("textRun")
    if not tr:
        return ""
    raw = tr["content"].replace("\n", "").replace("\x0b", " ")
    st = tr.get("textStyle", {})
    parts = re.split(r"(\[@[^\]]+\])", raw)  # protect citations before escaping
    out = []
    for p in parts:
        if p.startswith("[@"):
            keys = [k.strip().lstrip("@") for k in p[1:-1].split(";")]
            out.append(r"\cite{" + ",".join(keys) + "}")
        else:
            out.append(text_to_latex(p))
    s = "".join(out)
    if not s.strip():
        return s
    if st.get("italic"):
        s = r"\textit{" + s + "}"
    if st.get("bold"):
        s = r"\textbf{" + s + "}"
    return s


def para_latex(p) -> str:
    return refs("".join(run_text(e) for e in p["elements"]).strip())


def plain_of(p) -> str:
    return "".join(e.get("textRun", {}).get("content", "") for e in p["elements"]).strip()


def table_latex(tbl, caption, label) -> str:
    rows = tbl["tableRows"]
    ncol = len(rows[0]["tableCells"])
    spec = "|".join([r">{\raggedright\arraybackslash}X"] * ncol)
    L = [r"\begin{table}[!htbp]", r"\centering", r"\caption{%s}\label{%s}" % (caption, label), r"\footnotesize\setstretch{1.0}",
         r"\begin{tabularx}{\textwidth}{|%s|}" % spec, r"\hline"]
    for ri, r in enumerate(rows):
        cells = []
        for c in r["tableCells"]:
            txt = " ".join(para_latex(x["paragraph"]) for x in c["content"] if "paragraph" in x).strip()
            cells.append(r"\textbf{%s}" % txt if ri == 0 and txt and not txt.startswith(r"\textbf{") else txt)
        L.append(" & ".join(cells) + r" \\ \hline")
    L += [r"\end{tabularx}", r"\end{table}", ""]
    return "\n".join(L)


def figure_latex(images, caption, label) -> str:
    L = [r"\begin{figure}[!htb]", r"\centering"]
    for i, (path, frac) in enumerate(images):
        L.append(r"\includegraphics[width=%.2f\textwidth]{%s}%s" % (frac, path, r"\hfill" if i < len(images) - 1 else ""))
    L += [r"\caption{%s}\label{%s}" % (caption, label), r"\end{figure}", ""]
    return "\n".join(L)


def image_path(uri: str) -> str:
    path = re.sub(r"^" + re.escape(RAW) + r"[^/]+/[^/]+/[^/]+/", "", uri)  # drop owner/repo/ref
    if path.startswith("thesis/figures/"):
        return path[len("thesis/figures/"):]
    if path.startswith("results/"):
        return path[len("results/"):]
    return path


def main():
    src, tab_id, out = sys.argv[1], sys.argv[2], sys.argv[3]
    d = json.load(open(src, encoding="utf-8"))
    d = d.get("content", d)

    def walk(tabs):
        for t in tabs:
            yield t
            yield from walk(t.get("childTabs", []))

    tab = next(t for t in walk(d["tabs"]) if t["tabProperties"]["tabId"] == tab_id)
    dt = tab["documentTab"]
    lists = dt.get("lists", {})
    objs = dt.get("inlineObjects", {})
    lines, open_list = [], None
    pending_cap, pending_img, after_eq = None, None, False
    for el in dt["body"]["content"]:
        if "table" in el:
            cap, lab = pending_cap or ("", "tab:x")
            lines.append(table_latex(el["table"], cap, lab))
            pending_cap = None
            continue
        p = el.get("paragraph")
        if not p:
            continue
        style = p["paragraphStyle"].get("namedStyleType", "NORMAL_TEXT")
        plain = plain_of(p)
        imgs = [e["inlineObjectElement"]["inlineObjectId"] for e in p["elements"] if "inlineObjectElement" in e]
        if imgs:
            pending_img = []
            for oid in imgs:
                eo = objs[oid]["inlineObjectProperties"]["embeddedObject"]
                frac = min(0.49 if len(imgs) > 1 else 1.0, eo["size"]["width"]["magnitude"] / 430.0)
                pending_img.append((image_path(eo.get("imageProperties", {}).get("sourceUri", "")), frac))
            continue
        if not plain or plain.startswith("Draf berbantuan AI"):
            continue
        mcap = re.match(r"^(Tabel|Gambar) ([IVX]+)\.(\d+)\.\s*(.*)$", plain)
        if mcap and style == "NORMAL_TEXT":
            kind = "tab" if mcap.group(1) == "Tabel" else "fig"
            cap = refs(text_to_latex(mcap.group(4)))
            lab = f"{kind}:{mcap.group(2)}-{mcap.group(3)}"
            if kind == "fig" and pending_img:
                lines.append(figure_latex(pending_img, cap, lab))
                pending_img = None
            else:
                pending_cap = (cap, lab)
            continue
        meq = re.match(r"^\$\$(.*)\$\$\s*\(([IVX]+)\.(\d+)\)\s*$", plain, re.S)
        if meq:
            lines.append("\\begin{equation}\\label{eq:%s-%s}\n%s\n\\end{equation}\n" % (meq.group(2), meq.group(3), meq.group(1).strip()))
            after_eq = True
            continue
        bullet = p.get("bullet")
        kind = None
        if bullet:
            lvl0 = lists.get(bullet["listId"], {}).get("listProperties", {}).get("nestingLevels", [{}])[0]
            kind = "enumerate" if lvl0.get("glyphType", "").startswith(("DECIMAL", "ALPHA", "ROMAN", "UPPER")) else "itemize"
        if open_list and kind != open_list:
            lines.append(rf"\end{{{open_list}}}" + "\n")
            open_list = None
        if style == "HEADING_1":
            title = plain.split("\x0b")[-1].strip() if "\x0b" in plain else plain
            lines.append(rf"\chapter{{{title}}}\label{{{label_of(title)}}}" + "\n")
            continue
        if style in ("HEADING_2", "HEADING_3"):
            title = re.sub(r"^[IVX]+(\.\d+)+\.?\s*", "", plain)
            cmd = "section" if style == "HEADING_2" else "subsection"
            lines.append(rf"\{cmd}{{{text_to_latex(title)}}}\label{{{label_of(title)}}}" + "\n")
            continue
        body = para_latex(p)
        if kind:
            if not open_list:
                lines.append(rf"\begin{{{kind}}}")
                open_list = kind
            lines.append(r"  \item " + body)
        else:
            if after_eq and re.match(r"^(dengan|yang|sehingga|di mana)\b", plain):
                body = r"\noindent " + body
            lines.append(body + "\n")
        after_eq = False
    if open_list:
        lines.append(rf"\end{{{open_list}}}" + "\n")
    header = (f"% Dikonversi otomatis dari Google Docs (tab {tab_id}) dengan scripts/gdoc_tab_to_latex.py.\n"
              "% Sejak konversi, revisi bab ini dilakukan di file .tex ini (docs/PANDUAN-GDOCS.md).\n")
    open(out, "w", encoding="utf-8").write(header + "\n".join(lines))
    print(f"{out}: {len(lines)} blok")


if __name__ == "__main__":
    main()
