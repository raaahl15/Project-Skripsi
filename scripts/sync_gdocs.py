"""Sync repo Markdown -> Google Docs in Drive `Project-Skripsi/bimbingan/` (same document, same ID, same link).

How: Markdown -> HTML (python-markdown, tables), then
    rclone copyto <file.html> "gdrive:Project-Skripsi/bimbingan/<folder>/<Doc title>.html" \
        --drive-import-formats html --drive-export-formats html
With the html export format an existing Google Doc is listed as "<title>.html", so rclone UPDATES it in place
(files.update -> ID unchanged; tested 8 Nov 2026 on _uji/Uji Konversi). A title that does not exist yet is created
as a new Google Doc -> record its ID in docs/DRIVE-DOCS.md.

Usage: python scripts/sync_gdocs.py [--only <md path> ...] [--dry-run]
Edit SYNC below when a document is added (keep it in line with docs/DRIVE-DOCS.md).
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

REMOTE = "gdrive:Project-Skripsi/bimbingan"
SYNC = [  # (repo markdown, Drive folder, Google Doc title)
    ("docs/RIWAYAT-PENGERJAAN.md", "", "Riwayat Pengerjaan"),
    ("docs/PEMROSESAN-DATA.md", "", "Dokumentasi Pemrosesan Data dan Fitur"),
    ("docs/materi/SKENARIO-DATASET-B7.md", "", "Skenario Dataset untuk Bimbingan 7"),
    ("docs/literatur/DAFTAR-REFERENSI.md", "/papers", "Daftar Referensi Kandidat"),
    ("docs/literatur/DAFTAR-PERIKSA-PUSTAKA.md", "/papers", "Daftar Periksa Pustaka"),
    ("docs/literatur/VERIFIKASI-SITASI-BAB1.md", "/papers", "Verifikasi Sitasi Bab I"),
    ("docs/literatur/VERIFIKASI-SITASI-BAB2.md", "/papers", "Verifikasi Sitasi Bab II"),
    ("docs/literatur/VERIFIKASI-SITASI-BAB3-5.md", "/papers", "Verifikasi Sitasi Bab III-V"),
    ("docs/bimbingan/B1_2026-09-02/HASIL.md", "B1 - 2026-09-02", "Hasil Bimbingan 1"),
    ("docs/WORK-ORDER.md", "Work Order", "00 Daftar Work Order"),
    ("docs/work-order/WO-09.md", "Work Order", "WO-09 Fiksasi dataset"),
    ("docs/work-order/WO-12.md", "Work Order", "WO-12 Permintaan data tambahan heiDATA"),
    ("docs/work-order/WO-14.md", "Work Order", "WO-14 Validasi k-fold dan arti fisis fitur"),
    ("docs/bimbingan/B5_2026-11-04/BAHAN.md", "B5 - 2026-11-04", "Bahan Bimbingan 5"),
    ("docs/bimbingan/B5_2026-11-04/HASIL.md", "B5 - 2026-11-04", "Hasil Bimbingan 5"),
    ("docs/bimbingan/B6_2026-11-09/BAHAN.md", "B6 - 2026-11-09", "Bahan Bimbingan 6"),
    ("docs/materi/WO-14-fitur-heidata.md", "B6 - 2026-11-09", "Materi WO-14 Fitur heiDATA"),
    ("docs/bimbingan/B6_2026-11-09/HASIL.md", "B6 - 2026-11-09", "Hasil Bimbingan 6"),
    ("docs/work-order/WO-15.md", "Work Order", "WO-15 Pemilihan metrik evaluasi"),
    ("docs/materi/WO-15-metrik-evaluasi.md", "B6 - 2026-11-09", "Materi WO-15 Metrik Evaluasi"),
    ("docs/bimbingan/B7_2026-11-26/BAHAN.md", "B7 - 2026-11-26", "Bahan Bimbingan 7"),
    ("docs/bimbingan/B7_2026-11-26/HASIL.md", "B7 - 2026-11-26", "Hasil Bimbingan 7"),
    ("docs/work-order/WO-16.md", "Work Order", "WO-16 Latar belakang sebagai cerita utuh"),
    ("docs/work-order/WO-17.md", "Work Order", "WO-17 Tinjauan metode terdahulu"),
    ("docs/work-order/WO-18.md", "Work Order", "WO-18 Kelas kondisi sel"),
    ("docs/work-order/WO-19.md", "Work Order", "WO-19 Rantai pembentukan citra"),
    ("docs/work-order/WO-20.md", "Work Order", "WO-20 Alasan keputusan rekayasa"),
    *[(f"docs/bimbingan/B8_2026-12-01/{f}.md", "B8 - 2026-12-01", t)
      for f, t in (("BAHAN", "Bahan Bimbingan 8"), ("HASIL", "Hasil Bimbingan 8"), ("LATIHAN", "Latihan Tanya-Jawab B8"))],
    # B9-B12 (prepared 30 Nov 2026; rename folder "B<n> - belum dijadwalkan" -> "B<n> - <YYYY-MM-DD>" once the date is set)
    *[(f"docs/bimbingan/B{n}_{d}/{f}.md", f"B{n} - {d.replace('-dijadwalkan', ' dijadwalkan')}", f"{t} Bimbingan {n}")
      for n, d in ((9, "2026-12-04"), (10, "2026-12-07"), (11, "belum-dijadwalkan"), (12, "belum-dijadwalkan"))
      for f, t in (("BAHAN", "Bahan"), ("HASIL", "Hasil"))],
    ("docs/bimbingan/B9_2026-12-04/LATIHAN.md", "B9 - 2026-12-04", "Latihan Tanya-Jawab B9"),
    ("docs/bimbingan/B4_2026-09-23/HASIL.md", "B4 - 2026-09-23", "Hasil Bimbingan 4"),
    ("docs/bimbingan/ISIAN-SIMASTER-B4-B10-B11-B12.md", "", "Isian SIMASTER B4 B10 B11 B12"),
]
CSS = ("body{font-family:Arial,sans-serif;font-size:11pt;line-height:1.4}table{border-collapse:collapse}"
       "th,td{border:1px solid #9FB3CF;padding:4px 6px;vertical-align:top}th{background:#E6F0FA}"
       "code{font-family:Consolas,monospace}")


def to_html(md_path: Path) -> str:
    body = markdown.markdown(md_path.read_text(encoding="utf-8"), extensions=["tables", "sane_lists", "fenced_code"])
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--only", nargs="*"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    items = [s for s in SYNC if not a.only or s[0] in a.only]
    with tempfile.TemporaryDirectory() as tmp:
        for md, folder, title in items:
            h = Path(tmp) / f"{abs(hash(md))}.html"
            h.write_text(to_html(Path(md)), encoding="utf-8")
            # folder starting with "/" = path from Project-Skripsi/ (outside bimbingan/), e.g. "/papers"
            base = "gdrive:Project-Skripsi" + folder if folder.startswith("/") else f"{REMOTE}/{folder}" if folder else REMOTE
            dest = f"{base}/{title}.html"
            print(f"{md} -> {dest}", flush=True)
            if a.dry_run:
                continue
            r = subprocess.run(["rclone", "copyto", str(h), dest, "--drive-import-formats", "html",
                                "--drive-export-formats", "html", "--drive-allow-import-name-change", "-q"], capture_output=True, text=True)
            if r.returncode:
                print("  GAGAL:", r.stderr.strip().splitlines()[-1] if r.stderr.strip() else r.returncode, file=sys.stderr)


if __name__ == "__main__":
    main()
