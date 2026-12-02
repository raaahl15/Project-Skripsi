# STATUS (update di akhir setiap sesi)
Terakhir diperbarui: 2026-12-01

## Posisi saat ini
- **Run Colab baru `20261201-0836-a147350`** (1 Des): algoritma dipilih di lapisan validasi. A 0,898/0,955 · B 0,820/0,828 ·
  C 0,773/0,907 (bAcc/ROC AUC), p < 0,01. Bab III.2.6, IV, V, Intisari, Abstract, Lampiran B sudah memakai angka ini (PDF 107 hlm).
- Tahap: **draf skripsi lengkap di LaTeX** (`thesis/main.pdf`, **107 hlm**, 0 error) — revisi B8 sudah masuk (1 Des): II.2.2 sensor &
  rantai citra, II.2.6 peran latih/validasi/uji, II.2.7 metrik dari FP/FN, Tabel 3.2 akuisisi, III.2.7 + Tabel 3.4 keputusan rekayasa,
  III.3, IV.2.2, IV.2.6, V.2. Peta jawaban: Bahan B9 §0a. Drive `draf-pdf/Draf Skripsi - 2026-12-01.pdf`.
- Minggu ke-14 dari ±16 minggu semester (asumsi mulai 1 Sep 2026).
- **Jadwal resmi** (`docs/JADWAL-UJIAN-2026.md`): draf PDF **9 Des** · hardcopy **11 Des** · ujian **21–23 Des 2026**;
  syarat **≥ 12 catatan SIMASTER dinilai pembimbing**.
- Bimbingan terlaksana: **8** (B1–B8; B8 = 1 Des, `docs/bimbingan/B8_2026-12-01/HASIL.md`). SIMASTER tercatat: B1, B2, B3, B5, B6, B7, B8 (7; B3 & B8 dilaporkan 2 Des);
  B4 isian siap, belum dimasukkan. **B9 Kamis 3 Des atau Jumat 4 Des** (slide & bahan siap). Agar 12 catatan tercapai sebelum 9 Des:
  B4 + B9–B12 (B10–B12 harus muat di 7–9 Des).
- B8: pembimbing meminta alasan keputusan rekayasa (akurasi/waktu/biaya) & rantai pembentukan citra di naskah; jawaban lisan
  latih/validasi/uji ("validasi pakai *random forest*") dan alasan metrik ("nilainya paling tinggi") **belum diterima**.

## Sudah selesai
- **Run ML final Colab** `20261201-0836-a147350` (algoritma dipilih di validasi), `results/final/README.md`; gambar hasil berlabel
  bahasa naskah (`src/final/figures.py`). Slide B9 `docs/bimbingan/B9_belum-dijadwalkan/slides/` (`scripts/build_slides.py`).
- **Naskah LaTeX** (30 Nov): Bab I–V ditinjau per bab lalu dikonversi; Intisari (188 kata), Abstract (185 kata), Lampiran A (rumus
  41 fitur), Lampiran B (kode & data), Daftar Lambang, draf Kata Pengantar/Persembahan/Motto. Tab Google Docs dibekukan.
- Audit Raven (Gemini) 30 Nov ditindaklanjuti: judul "Sel T CD4", path repo → Lampiran B, 4 sumur kontrol Illinois, uji permutasi,
  CI *bootstrap*, huruf miring.
- Gambar 3.1 & 3.2 (`thesis/figures/`), konverter `scripts/gdoc_tab_to_latex.py`; rapi-rapi repo/Drive 30 Nov (lihat RIWAYAT).

## Berikutnya (maks. 3)
1. **Untuk B9 (Kamis 3 / Jumat 4 Des):** mahasiswa hafal jawaban validasi (metode bersarang, bukan algoritma) & metrik dari FP/FN (`B8.../HASIL.md` §8);
   siapkan Bahan + Latihan B9.
2. **Mahasiswa:** baca bagian naskah yang baru (peta Bahan B9 §0a) dan 3 komentar `% CEK` baru (SNR sensor, TDI, piksel Flash4.0);
   B9: laporkan pemilihan algoritma di lapisan validasi (sudah dijalankan) dan minta persetujuan.
3. **Mahasiswa:** isi SIMASTER B4; verifikasi pustaka dengan `docs/literatur/DAFTAR-PERIKSA-PUSTAKA.md` (66 pustaka: 26 prioritas T,
   14 `% CEK`; Google Doc "Daftar Periksa Pustaka" di Drive `papers/`) → laporkan ke Kai → dipindah ke `refs.bib`.

## Blocker / pertanyaan terbuka
- Persetujuan pembimbing atas desain 3 model bertingkat, judul baru (surat ganti judul), dan Intisari (Abstract menyusul).
- Jumlah catatan SIMASTER: 7 tercatat; perlu 12 dinilai sebelum 9 Des.
- Uji kemiripan FT UGM sebelum unggah.
- rclone memakai *client ID* bersama Google Drive yang dihentikan selama 2026 → buat *client ID* sendiri bila sinkron gagal.
