"""Build the reference checklist docs/literatur/DAFTAR-PERIKSA-PUSTAKA.md from the thesis sources.

For every key cited in thesis/*.tex (in order of first appearance): bibliographic data from refs*.bib, DOI/URL link,
every place it is cited (chapter/section number + the sentence), local PDF availability, whether it is already in
refs.bib, and the "% CEK" comments next to it. The student opens each source, checks the claim, ticks "Dibaca",
and the entry is then moved from refs-kandidat.bib to refs.bib.

Usage: python scripts/pustaka_checklist.py   (rerun after editing the thesis; the "Dibaca" ticks live in refs.bib)
"""
from __future__ import annotations

import re
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TH = ROOT / "thesis"
FILES = ["abstrakind.tex", "bab1-pendahuluan.tex", "bab2-tinjauan-pustaka.tex", "bab3-pelaksanaan-penelitian.tex",
         "bab4-hasil-pembahasan.tex", "bab5-kesimpulan-saran.tex", "lampiran-a.tex", "lampiran-b.tex"]
ROMAN = ["I", "II", "III", "IV", "V"]
PDF_DIR = ROOT / "docs" / "literatur" / "pdf"


def parse_bib(path: Path) -> dict:
    out = {}
    if not path.exists():
        return out
    text = path.read_text(encoding="utf-8")
    for m in re.finditer(r"@(\w+)\{([^,\s]+),(.*?)\n\}", text, flags=re.S):
        kind, key, body = m.group(1).lower(), m.group(2), m.group(3)
        fields = {f.lower(): v.strip() for f, v in re.findall(r"(\w+)\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}", body)}
        fields["_type"] = kind
        out[key] = fields
    return out


def clean(s: str) -> str:
    s = re.sub(r"\\cite\{([^}]*)\}", lambda m: "[" + m.group(1).replace(",", ", ") + "]", s)
    s = re.sub(r"\\(?:textit|textbf|emph|mathrm|text)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\ref\{[^}]*\}", "(ref)", s)
    s = s.replace("~", " ").replace("\\textmu{}", "µ").replace("{,}", ",").replace("\\%", "%").replace("\\&", "&")
    s = re.sub(r"\\[a-zA-Z]+\*?", "", s).replace("{", "").replace("}", "").replace("$", "")
    return re.sub(r"\s+", " ", s).strip()


def first_author(f: dict) -> str:
    names = f.get("author") or f.get("editor") or ""
    if not names:
        return "?"
    first = names.split(" and ")[0].strip().strip("{}")
    last = first.split(",")[0] if "," in first else first.split()[-1]
    more = " dkk." if " and " in names else ""
    return f"{last}{more} ({f.get('year', '?')})"


def main():
    # refs-kandidat.bib ditutup 8 Des 2026; arsipnya di docs/literatur/arsip/.
    kand = TH / "refs-kandidat.bib"
    bib_c, bib_r = (parse_bib(kand) if kand.exists() else {}), parse_bib(TH / "refs.bib")
    bib = {**bib_c, **bib_r}
    uses: "OrderedDict[str, list]" = OrderedDict()
    ceks = []
    for fn in FILES:
        ch = {"abstrakind.tex": "Intisari", "lampiran-a.tex": "Lampiran A", "lampiran-b.tex": "Lampiran B"}.get(fn)
        sec = sub = 0
        chap = 0
        for n, line in enumerate((TH / fn).read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("\\chapter"):
                chap += 1; sec = sub = 0
            elif line.lstrip().startswith("\\section"):
                sec += 1; sub = 0
            elif line.lstrip().startswith("\\subsection"):
                sub += 1
            if ch:
                loc = ch
            else:
                b = ROMAN[int(fn[3]) - 1]
                loc = b + (f".{sec}" if sec else "") + (f".{sub}" if sub else "")
            # A comment starts at the first % that is not escaped as \% (e.g. "63\%" is text, not a comment).
            cm = re.search(r"(?<!\\)%", line)
            code, comment = (line[:cm.start()], line[cm.start() + 1:]) if cm else (line, "")
            if "CEK" in comment:
                note = re.sub(r"^\s*\(mahasiswa[^)]*\)\s*:?\s*", "", comment.split("CEK", 1)[1])
                ceks.append((loc, f"{fn}:{n}", clean(note)))
            for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", code):
                for m in re.finditer(r"\\cite\{([^}]*)\}", sent):
                    for key in [k.strip() for k in m.group(1).split(",")]:
                        uses.setdefault(key, []).append((loc, f"{fn}:{n}", clean(sent)))
    L = ["# Daftar Periksa Pustaka", "",
         "> Dibuat otomatis oleh `scripts/pustaka_checklist.py` dari `thesis/*.tex` dan `thesis/refs*.bib` (jalankan ulang setelah",
         "> naskah berubah). **Cara memakai:** untuk setiap baris, buka sumbernya (DOI/URL atau PDF lokal), pastikan kalimat di kolom",
         "> \"Dipakai untuk\" memang didukung sumber (catat halaman/gambar). Sejak 8 Des 2026 verifikasi sudah selesai:",
         "> `refs-kandidat.bib` ditutup (arsip di `docs/literatur/arsip/`) dan seluruh pustaka yang dipakai ada di `refs.bib`,",
         "> sehingga kolom \"Di refs.bib\" seharusnya ✅ semua. Bukti per kalimat ada di `docs/literatur/VERIFIKASI-SITASI-BAB*.md`.",
         "> Prioritas: **T** = mendukung angka, metode, atau klaim inti; **S** = latar/definisi umum.", ""]
    n_ref = sum(1 for k in uses if k in bib_r)
    L += [f"**Ringkasan:** {len(uses)} pustaka dikutip · {n_ref} sudah di `refs.bib` · {len(uses) - n_ref} masih kandidat · "
          f"{sum(1 for k in uses if (PDF_DIR / f'{k}.pdf').exists())} PDF tersedia di `docs/literatur/pdf/` · "
          f"{len(ceks)} komentar `% CEK`.", ""]
    L += ["**Urutan kerja yang disarankan (waktu terbatas sebelum 9 Des):**",
          "1. Bagian A (`% CEK`): kalimatnya sudah ditandai karena angka/kutipan spesifik perlu dicocokkan ke sumber.",
          "2. Bagian B prioritas **T** yang PDF-nya sudah ada (✅) → tinggal dibuka dan dicari kalimatnya.",
          "3. Prioritas **T** lainnya (buka DOI; akses jurnal UGM bila berbayar).",
          "4. Prioritas **S** (definisi umum/buku teks): cukup pastikan topiknya dibahas di sumber.",
          "Laporkan ke Kai dalam bentuk: `kunci → OK (hlm …)` atau `kunci → tidak sesuai: …`; Kai memindahkan entri dan memperbaiki kalimat.", ""]
    missing = [k for k in uses if k not in bib]
    if missing:
        L += ["**Kunci tanpa entri bib:** " + ", ".join(f"`{k}`" for k in missing), ""]
    L += ["## A. Komentar `% CEK` di naskah (periksa lebih dulu)", "", "| # | Lokasi | Berkas:baris | Yang dicek |", "|---|---|---|---|"]
    L += [f"| {i} | {loc} | `{fl}` | {txt} |" for i, (loc, fl, txt) in enumerate(ceks, 1)]
    L += ["", "## B. Daftar pustaka (urut kemunculan pertama)", "",
          "| # | Kunci | Penulis (tahun) · terbitan | DOI / URL | Jenis | PDF lokal | Prioritas | Dipakai untuk (lokasi: kalimat) | Di refs.bib | Dibaca (hlm/gbr) |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for i, (key, us) in enumerate(uses.items(), 1):
        f = bib.get(key, {})
        venue = f.get("journal") or f.get("publisher") or f.get("howpublished", "").replace("\\url{", "").rstrip("}") or ""
        venue = clean(venue)[:60]
        doi = f.get("doi")
        url = re.sub(r"\\url\{([^}]*)\}", r"\1", f.get("url", "") or f.get("howpublished", ""))
        link = f"[{doi}](https://doi.org/{doi})" if doi else (f"[web]({url})" if url.startswith("http") else "–")
        kind = {"article": "artikel", "book": "buku", "misc": "dataset/web", "inproceedings": "prosiding"}.get(f.get("_type"), f.get("_type", "?"))
        if f.get("_type") == "misc" and "data" not in (f.get("publisher", "") + f.get("title", "")).lower() and "Dryad" not in f.get("publisher", "") and "heiDATA" not in f.get("publisher", ""):
            kind = "web"
        pdf = "✅" if (PDF_DIR / f"{key}.pdf").exists() else ""
        core = any(l.startswith(("III", "IV", "Lampiran")) for l, _, _ in us) or any(c[1].split(":")[0] == u[1].split(":")[0]
                   and abs(int(c[1].split(":")[1]) - int(u[1].split(":")[1])) <= 1 for c in ceks for u in us)
        seen, parts = set(), []
        for loc, _, s in us:
            if (loc, s) in seen:
                continue
            seen.add((loc, s))
            parts.append(f"**{loc}**: {s[:230]}{'…' if len(s) > 230 else ''}")
        used = "<br>".join(parts[:4]) + (f"<br>(+{len(parts) - 4} lagi)" if len(parts) > 4 else "")
        L.append(f"| {i} | `{key}` | {first_author(f)} · {venue} | {link} | {kind} | {pdf} | {'T' if core else 'S'} | "
                 f"{used.replace('|', '/')} | {'✅' if key in bib_r else '[ ]'} | [ ] |")
    out = ROOT / "docs" / "literatur" / "DAFTAR-PERIKSA-PUSTAKA.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(out, f"{len(uses)} pustaka, {len(ceks)} CEK")


if __name__ == "__main__":
    main()
