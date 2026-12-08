# Konteks Skripsi (diperbarui 30 Nov 2026)
- Judul naskah (ID): Klasifikasi Kondisi Sel T CD4 pada Infeksi HIV Berdasarkan Citra Mikroskopi Optik Menggunakan *Machine Learning*
- Judul naskah (EN): Classification of CD4 T Cell Conditions in HIV Infection Based on Optical Microscopy Images Using Machine Learning
- Judul SIMASTER masih judul lama (*… Citra Imaging Flow Cytometry …*) sampai surat ganti judul ditandatangani pembimbing (WO-06).
- Bidang: Instrumentasi (Implementasi Kecerdasan Buatan) & Multifisika (Implementasi Sistem Optika)
- Kata kunci: sel T CD4, infeksi HIV, mikroskopi optik, fitur fisis citra, machine learning, validasi berkelompok
- Desain akhir (B7, 26 Nov): **kerangka bertingkat 3 model**, setiap model dilatih dan diuji di datasetnya sendiri:
  Model A hidup/mati (Essig, IFC *brightfield*, 19 fitur) → Model B terinfeksi/tidak (heiDATA, titik kapsid, 2 fitur utama) →
  Model C aktif/laten/ditekan (Illinois, lintasan GFP, 9 fitur). Rantai utuh belum dapat diuji (tidak ada dataset dengan semua label).
- Metode: fitur fisis yang dapat ditafsirkan + ML klasik (regresi logistik, *random forest*, SVM); validasi bersarang per kelompok
  (percobaan/donor/*plate*) + pembanding *k-fold* per sel; uji permutasi label; CI *bootstrap*. Bukan *deep learning* (aturan 18).
- Metrik utama: *balanced accuracy* dan ROC AUC (target ≥ 0,80); pendukung: MCC, sensitivitas, spesifisitas per kelas.
- Hasil final (run Colab `20261201-0836-a147350`; **algoritma dipilih per lipatan di lapisan validasi**, kunci hasil `pilih`;
  metrik per algoritma identik dengan run `20261130-0059-d6d0b24` dan `20261130-0727-05a877f`): `results/final/README.md`.
  A 0,898/AUC 0,955 · B 0,820/0,828 · C 0,773/0,907 (bAcc/ROC AUC), semua permutasi p < 0,01.
- Mahasiswa: Rahul Ghulam Hidayatulloh — NIM 23/519760/TK/57266
- Dosen pembimbing: Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM (NIP 197311192002121002; NIDN 0019117304) | mengizinkan penggunaan AI di semua tahapan (aturan 15). Pembimbing pendamping: tidak ada (`-`).
- Naskah: **LaTeX** di `thesis/` (template resmi DTNTF `skripsidtntf.cls` + `skripsi.bst`; salinan asli `thesis/template-kampus/`).
  Sejak 30 Nov 2026 Bab I–V, Intisari, Abstract, Lampiran A–B sudah di LaTeX; tab Google Docs dibekukan (hanya arsip).
  Compile manual: pdflatex → bibtex → makeindex (nomencl) → pdflatex ×2 (`latexmk` butuh Perl yang tidak terpasang).
- Panduan kampus: docs/PANDUAN-KAMPUS.md. Jadwal resmi: docs/JADWAL-UJIAN-2026.md (draf PDF 9 Des, hardcopy 11 Des, ujian 21–23 Des 2026;
  syarat ≥ 12 catatan bimbingan SIMASTER dinilai pembimbing).
- GitHub: https://github.com/raaahl15/Project-Skripsi (**publik** sejak 8 Nov 2026). Folder lokal: `D:\rahul\Project Skripsi\skripsi-ml\`
- Pengolahan data dan ML final hanya di Google Colab + Drive + GitHub (bukan di laptop); laptop untuk kode, naskah, gambar, compile.
- Google Drive: folder `Project-Skripsi/`; folder `naskah/` dibagikan ke Pak Nopriadi (akses komentar) — jangan taruh berkas pribadi di sana.
# Aturan Kerja (berlaku untuk semua agent)
1. Awal sesi: baca docs/STATUS.md dan docs/REVISI.md.
2. Akhir sesi: update docs/STATUS.md, lalu commit.
3. Naskah: Indonesia formal akademik. Kode dan komentar: Inggris.
4. Jangan ubah data mentah. Semua eksperimen reproducible (seed tetap, config di configs/).
5. Setiap eksperimen: config disimpan di configs/, hasil di results/.
6. Angka di naskah HARUS berasal dari file di results/. Jangan mengetik angka dari ingatan.
7. Jangan mengarang sitasi. Sejak 8 Des 2026 `refs-kandidat.bib` **ditutup** (arsip: `docs/literatur/arsip/refs-kandidat-arsip.bib`) dan `main.tex` hanya memakai `\bibliography{refs}`. Pustaka baru langsung masuk `thesis/refs.bib` setelah metadata diverifikasi (Crossref/DataCite/laman resmi) **dan** isinya dicocokkan ke sumber; catat buktinya di `docs/literatur/VERIFIKASI-SITASI-BAB*.md`.
    PDF pustaka: di laptop `docs/literatur/pdf/<kunci>.pdf` (nama polos, dipakai `scripts/pustaka_checklist.py`; folder di-*gitignore*);
    di Drive **satu** folder `Project-Skripsi/papers/pdf/` dengan nama `NN - <kunci>.pdf`, NN = nomor daftar pustaka naskah (folder
    per bab dihapus 8 Des 2026). Sesudah nomor bergeser (kompilasi ulang dengan pustaka baru/dihapus), jalankan
    `scripts/daftar_pdf_pustaka.py` untuk menyegarkan tabelnya di `docs/literatur/DAFTAR-REFERENSI.md`, lalu ganti nama berkas di Drive.
8. Jangan commit data besar, checkpoint, atau rahasia.
9. Jika tidak yakin, tanya pengguna; jangan berasumsi.
10. Pengguna harus bisa memahami dan membela semua isi: jelaskan alasan di balik setiap keputusan teknis penting.
11. Naskah: semua bab sudah dikonversi (30 Nov 2026) → edit hanya di thesis/*.tex; pastikan tetap ter-compile tanpa error.
12. Di Google Docs ikuti konvensi docs/PANDUAN-GDOCS.md (Heading bawaan, sitasi `[@kunci]`, persamaan `$...$`, sumber angka dari results/).
13. **Akhir setiap sesi: tambahkan entri di docs/RIWAYAT-PENGERJAAN.md** (entri terbaru di atas).
14. **Setiap perubahan sistem** (struktur, alur kerja, alat, lokasi file): perbarui MASTER-SKRIPSI-SETUP.md dan catat di bagian 10-nya.
17. **Dokumen bimbingan & Work Order (struktur sejak 4 Nov 2026):**
    - Setiap bimbingan ke-n punya folder `docs/bimbingan/B<n>_<YYYY-MM-DD>/` berisi **BAHAN.md** (disiapkan sebelum bimbingan:
      laporan WO, yang dibawa, pertanyaan) dan **HASIL.md** (notulensi sesudah bimbingan: tanggapan, keputusan, penugasan baru).
      Template: `docs/bimbingan/TEMPLATE-BAHAN.md`, `TEMPLATE-HASIL.md`.
    - **1 penugasan = 1 dokumen** `docs/work-order/WO-<nn>.md` (template `TEMPLATE-WO.md`): sumber, status, arahan, definisi selesai,
      langkah, log eksekusi, kendala, tanggapan pembimbing. `docs/WORK-ORDER.md` = dashboard ringkas semua WO.
    - Setiap dokumen di atas punya kembaran Google Doc di Drive `Project-Skripsi/bimbingan/` (per folder B<n>, `Work Order/`,
      `00 Template/`). Peta ID: **docs/DRIVE-DOCS.md**. Perbarui Google Doc yang sama (jangan buat file baru).
    - Setelah bimbingan: isi HASIL, buat WO baru, perbarui dashboard & Google Docs. Sebelum bimbingan: buat BAHAN dari laporan WO.
    Sumber utama = file di repo; versi Google Docs (Drive `bimbingan/`) disalin ulang dari repo menjelang setiap bimbingan:
    [Work Order Skripsi](https://docs.google.com/document/d/1g44jOiptFFLlyWT23MJbjdQCIzIcuGF7E2Ov2e4Ltsc/edit) ·
    [Bahan Bimbingan 5](https://docs.google.com/document/d/1pO0eVly4ouybx3KnTrH25khN3zutY_9NTK0XP3wEyyU/edit) ·
    [Materi Persiapan B5 (WO-02/03/05)](https://docs.google.com/document/d/1LJr7OYx56ouTIlyGJgfq5LuLz1JYFqk0Ku3RCMIINkE/edit)
18. **Arah penelitian dari pembimbing (B3 9 Sep, B4 23 Sep):** fokus = **ekstraksi fitur fisik/bio-optik** yang membedakan sel
    normal / terinfeksi / mati, lalu klasifikasi dengan **machine learning (bukan deep learning)**. Jangan menjadikan CNN/deep learning
    sebagai metode utama tanpa persetujuan pembimbing.
15. **Penggunaan AI:** mengikuti arahan pembimbing (Nopriadi, S.T., M.Sc.) — AI **boleh dipakai untuk semua tahapan**
    (kode, analisis, penulisan naskah). Keputusan pengguna (2026-11-03): ikuti arahan pembimbing.
    Aturan 6 dan 7 tetap berlaku (angka hanya dari results/, sitasi hanya dari refs.bib yang terverifikasi — tidak ada
    referensi/data fiktif). Pengguna tetap harus memahami isi karena akan diuji di sidang.
16. Ikuti tata tulis kampus (docs/PANDUAN-KAMPUS.md): PUEBI, istilah asing miring, kalimat pasif tanpa "saya/penulis",
    persamaan bernomor dengan variabel & satuan SI didefinisikan, grafik bersatuan & berlegenda, intisari ≤ 200 kata/3 alinea.
19. **Cek koneksi iPad ↔ laptop (sejak 4 Nov 2026).** Bila pengguna bertanya apakah sesi ini terhubung ke komputer/laptop,
    **jangan menjawab dari ingatan**. Jalankan pengecekan ini lalu laporkan hasilnya apa adanya:
    `$env:COMPUTERNAME`, folder kerja, `Test-Path data\raw\heidata-MUXYRY`, `git log -1`, `git status -sb`.
    - **Terhubung ke laptop** bila host = `DESKTOP-2I1K2HA`, folder = `D:\rahul\Project Skripsi\skripsi-ml`, dan data mentah ada.
    - Bila perintah PowerShell/Windows tidak ada, host berbeda, atau `data/raw` kosong, ini **sesi cloud** (claude.ai/code).
      Katakan terus terang bahwa sesi ini tidak bisa mengolah data mentah, lalu sarankan Remote Control (`/remote-control` di laptop).

# Lokasi Google Drive
- Folder utama: [Project-Skripsi](https://drive.google.com/drive/folders/1L5EdiZuWsGFqOQ64QzMGHmxBUs63yKJ6)
- Naskah (Google Docs): [naskah/](https://drive.google.com/drive/folders/1B0gIkugJe1yVZWEBZaS62jG9fA5LRTU7)
  - [Naskah Skripsi - Rahul Ghulam Hidayatulloh](https://docs.google.com/document/d/1p69-U7fzbd2Ydz3FTPpsLzeso2VxKKuop7Wu87yZU_c/edit)
    — **satu Google Doc, 7 tab** (sejak 25 Nov 2026; **dibekukan 30 Nov 2026**, naskah aktif di LaTeX). Tab ID untuk API (`tabId`):
    Bab I `t.0` · Bab II `t.52i0hsyuxxgi` · Bab III `t.8pos2clou1fl` · Bab IV `t.w77pao7iakxk` · Bab V `t.ihlxybk2s3x1` ·
    Lampiran `t.e5fgmrsho4q9` (sejak 28 Nov) · Skripsi Final `t.mo26i9azzwm5` | status 28 Nov: Bab I LaTeX + Docs; Bab II–III draf
    paragraf; Bab IV kerangka; Bab V kerangka lama; Lampiran A draf. Format: lihat docs/PANDUAN-GDOCS.md §Format.
  - Doc lama per bab (Bab 2–5, ID 1LrQ97…, 1PXJV…, 1ACWGz…, 1VnkG…) **tidak dipakai lagi**; isinya sudah dipindah ke tab.
- Template skripsi resmi (asli, jangan diubah): [template skripsi teknik fisika 2026](https://drive.google.com/drive/folders/1B6cKBuUzV7s64e6OHGQzxSq73vBb5Vo0)
- Data: [data/](https://drive.google.com/drive/folders/1wcYNg3EGv3t-Ney1ob-lIiztwekcxFx6) (raw/, processed/)
- [models/](https://drive.google.com/drive/folders/1OSlB-5_Z0mu2WMVoLba3eFAAt44nV-DG) · [papers/](https://drive.google.com/drive/folders/19mvT-mO8oCPxfcoPliSO_SveokBSHWnB) · [backup/](https://drive.google.com/drive/folders/1pPGir4R7OWcgDM2mCi5qs9fsSlCJj5Dl) · [bimbingan/](https://drive.google.com/drive/folders/1YjipHgDX7Wvb2MeyM5nzaiJFYCCO_vSe) · [00-BOOTSTRAP/](https://drive.google.com/drive/folders/1j8f-ELyBuVCOGR1CGci8Y5r3LvNUwRiJ)

# Struktur
Lihat README.md. Dasar sistem: MASTER-SKRIPSI-SETUP.md. Data besar dan model ada di Google Drive (link di atas).
