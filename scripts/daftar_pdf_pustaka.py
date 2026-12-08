"""Segarkan bagian "Daftar PDF menurut Nomor Daftar Pustaka" di docs/literatur/DAFTAR-REFERENSI.md.

Nomor diambil dari urutan \\bibitem pada thesis/main.bbl (= nomor dalam kurung siku di
naskah). Metadata diambil dari thesis/refs.bib. Status PDF dibaca dari docs/literatur/pdf/.
Nama berkas di Drive (satu folder papers/pdf/) = "NN - <kunci>.pdf".

Pakai:
    .\\.venv\\Scripts\\python.exe scripts\\daftar_pdf_pustaka.py            # tulis ke dokumen
    .\\.venv\\Scripts\\python.exe scripts\\daftar_pdf_pustaka.py --cek      # hanya cetak ringkasan
"""

from __future__ import annotations

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BBL = os.path.join(ROOT, "thesis", "main.bbl")
BIB = os.path.join(ROOT, "thesis", "refs.bib")
PDFDIR = os.path.join(ROOT, "docs", "literatur", "pdf")
DOC = os.path.join(ROOT, "docs", "literatur", "DAFTAR-REFERENSI.md")

MULAI = "<!-- MASTER-PDF:MULAI -->"
SELESAI = "<!-- MASTER-PDF:SELESAI -->"

JENIS = {"article": "artikel", "book": "buku", "inproceedings": "prosiding"}


def baca(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def entri_bib(teks: str) -> dict[str, dict[str, str]]:
    """Pecah refs.bib menjadi {kunci: {jenis, author, year, doi, url, publisher}}."""
    hasil: dict[str, dict[str, str]] = {}
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,]+),", teks):
        jenis, kunci = m.group(1).lower(), m.group(2).strip()
        # ambil badan entri sampai @ berikutnya di awal baris
        sisa = teks[m.end() :]
        n = re.search(r"\n@", sisa)
        badan = sisa[: n.start()] if n else sisa
        d = {"jenis": jenis}
        for f in ("author", "year", "doi", "url", "howpublished", "publisher", "note"):
            mm = re.search(r"\n\s*%s\s*=\s*\{" % f, badan)
            if not mm:
                continue
            i, depth = mm.end(), 1
            while i < len(badan) and depth:
                if badan[i] == "{":
                    depth += 1
                elif badan[i] == "}":
                    depth -= 1
                i += 1
            d[f] = badan[mm.end() : i - 1].strip()
        hasil[kunci] = d
    return hasil


def nama_penulis(author: str) -> str:
    """"Surname dkk. " / "A & B" / "A" dari daftar penulis BibTeX."""
    if not author:
        return ""
    # nama lembaga ditulis dalam kurung kurawal: pakai apa adanya
    if author.startswith("{") and author.endswith("}") and " and " not in author:
        return author[1:-1].strip()
    orang = [a.strip() for a in re.split(r"\s+and\s+", author) if a.strip()]

    def surname(a: str) -> str:
        a = a.replace("{", "").replace("}", "")
        return (a.split(",")[0] if "," in a else a.split()[-1]).strip()

    if len(orang) == 1:
        return surname(orang[0])
    if len(orang) == 2:
        return "%s & %s" % (surname(orang[0]), surname(orang[1]))
    return "%s dkk." % surname(orang[0])


def tautan(d: dict[str, str]) -> str:
    if d.get("doi"):
        return "[%s](https://doi.org/%s)" % (d["doi"], d["doi"])
    for f in ("url", "howpublished"):
        if d.get(f):
            m = re.search(r"\\url\{([^}]+)\}", d[f])
            u = m.group(1) if m else d[f]
            if u.startswith("http"):
                return "[%s](%s)" % (u.split("//", 1)[-1][:48], u)
            return u
    return "—"


def jenis_label(d: dict[str, str]) -> str:
    if d["jenis"] in JENIS:
        return JENIS[d["jenis"]]
    pub = (d.get("publisher", "") + " " + d.get("note", "")).lower()
    if d.get("doi") and ("dryad" in pub or "data" in pub or "heidata" in pub):
        return "dataset"
    if d.get("doi"):
        return "dataset"
    return "web"


def main() -> int:
    kunci_urut = re.findall(r"\\bibitem\{([^}]+)\}", baca(BBL))
    bib = entri_bib(baca(BIB))
    ada = {
        os.path.splitext(f)[0]
        for f in os.listdir(PDFDIR)
        if f.lower().endswith(".pdf")
    }

    hilang = [k for k in kunci_urut if k not in bib]
    if hilang:
        print("PERINGATAN: tidak ada di refs.bib:", ", ".join(hilang))

    baris = []
    for i, k in enumerate(kunci_urut, 1):
        no = str(i).zfill(2)
        d = bib.get(k, {"jenis": "misc"})
        penulis = nama_penulis(d.get("author", ""))
        tahun = d.get("year", "")
        baris.append(
            "| %s | `%s` | %s | %s | %s | %s |"
            % (
                no,
                k,
                ("%s (%s)" % (penulis, tahun)).strip(),
                jenis_label(d),
                tautan(d),
                "`%s - %s.pdf`" % (no, k) if k in ada else "—",
            )
        )

    punya = sum(1 for k in kunci_urut if k in ada)
    print("%d pustaka · %d punya PDF · %d tanpa PDF" % (len(kunci_urut), punya, len(kunci_urut) - punya))
    yatim = sorted(ada - set(kunci_urut))
    if yatim:
        print("PDF tanpa entri daftar pustaka:", ", ".join(yatim))
    if "--cek" in sys.argv:
        return 0

    blok = "\n".join(
        [
            MULAI,
            "## Daftar PDF menurut Nomor Daftar Pustaka",
            "",
            "Nomor mengikuti urutan `\\bibitem` pada daftar pustaka naskah (`thesis/main.bbl`), yaitu nomor",
            "yang tampil dalam kurung siku di teks. Di Drive semua PDF ada dalam **satu** folder",
            "`Project-Skripsi/papers/pdf/` dengan nama `NN - <kunci>.pdf`. Di laptop namanya tetap",
            "`<kunci>.pdf` (`docs/literatur/pdf/`) karena dipakai `scripts/pustaka_checklist.py`.",
            "Nomor tanpa berkas adalah pustaka tanpa PDF (web, dataset, buku).",
            "",
            "Tabel ini dibuat ulang dengan `scripts/daftar_pdf_pustaka.py` (jalankan setelah naskah",
            "dikompilasi ulang, karena nomor dapat bergeser).",
            "",
            "| No. dafpus | Kunci | Penulis (tahun) | Jenis | DOI / URL | Berkas di `papers/pdf/` |",
            "|---|---|---|---|---|---|",
            "\n".join(baris),
            SELESAI,
        ]
    )

    doc = baca(DOC)
    if MULAI in doc and SELESAI in doc:
        a, b = doc.index(MULAI), doc.index(SELESAI) + len(SELESAI)
        doc = doc[:a] + blok + doc[b:]
        aksi = "disegarkan"
    else:
        anchor = "## Ceklis Cepat Referensi Bab I"
        i = doc.index(anchor)
        doc = doc[:i] + blok + "\n\n" + doc[i:]
        aksi = "disisipkan"
    with open(DOC, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)
    print("Bagian master", aksi, "di", os.path.relpath(DOC, ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
