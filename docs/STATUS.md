# STATUS (update di akhir setiap sesi)
Terakhir diperbarui: 2026-12-01

## Posisi saat ini
- Tahap: **draf skripsi lengkap di LaTeX** (`thesis/main.pdf`, 97 hlm, 0 error) — menunggu tinjauan mahasiswa lalu pembimbing (B8).
- Minggu ke-13 dari ±16 minggu semester (asumsi mulai 1 Sep 2026).
- **Jadwal resmi** (`docs/JADWAL-UJIAN-2026.md`): draf PDF **9 Des** · hardcopy **11 Des** · ujian **21–23 Des 2026**;
  syarat **≥ 12 catatan SIMASTER dinilai pembimbing**.
- Bimbingan terlaksana: **7** (B1–B7). SIMASTER tercatat: B1, B2, B5, B6, B7 (5); B3 & B4 isian siap, belum dimasukkan.
  **B8 diundur** (semula 30 Nov). Folder B8–B12 disiapkan (`docs/bimbingan/B<n>_belum-dijadwalkan/`, Drive `bimbingan/`),
  usulan: B8 1 Des · B9 2 Des · B10 4 Des · B11 7 Des · B12 8 Des.

## Sudah selesai
- Isian SIMASTER B3 (topik draf Bab 3, formalitas) dan draf isian B8 dari Bahan B8, format paragraf tanpa lampiran (`B8_belum-dijadwalkan/BAHAN.md` §6; sesuaikan setelah bimbingan)
- **Run ML final Colab** `20261130-0059-d6d0b24` (diulang identik `20261130-0727-05a877f`), `results/final/README.md`:
  A ROC AUC 0,955 · B 0,838 · C 0,910; semua uji permutasi p < 0,01.
- **Naskah LaTeX** (30 Nov): Bab I–V ditinjau per bab lalu dikonversi; Intisari (188 kata), Abstract (185 kata), Lampiran A (rumus
  41 fitur), Lampiran B (kode & data), Daftar Lambang, draf Kata Pengantar/Persembahan/Motto. Tab Google Docs dibekukan.
- Audit Raven (Gemini) 30 Nov ditindaklanjuti: judul "Sel T CD4", path repo → Lampiran B, 4 sumur kontrol Illinois, uji permutasi,
  CI *bootstrap*, huruf miring.
- Gambar 3.1 & 3.2 (`thesis/figures/`), konverter `scripts/gdoc_tab_to_latex.py`; rapi-rapi repo/Drive 30 Nov (lihat RIWAYAT).

## Berikutnya (maks. 3)
1. **Mahasiswa:** baca seluruh PDF; sesuaikan bagian pribadi (kata pengantar, persembahan, motto); cek 11 komentar `% CEK`.
2. **Mahasiswa:** masukkan B3 & B4 ke SIMASTER; jadwalkan B8–B12 dengan pembimbing (perlu 12 dinilai sebelum 9 Des).
3. **Mahasiswa:** verifikasi pustaka → pindahkan dari `refs-kandidat.bib` ke `refs.bib` (masih kosong); cari NIP pembimbing.

## Blocker / pertanyaan terbuka
- Persetujuan pembimbing atas desain 3 model bertingkat, judul baru (surat ganti judul), dan Intisari (Abstract menyusul).
- Jumlah catatan SIMASTER: 5 tercatat; perlu 12 dinilai sebelum 9 Des.
- Uji kemiripan FT UGM sebelum unggah.
- rclone memakai *client ID* bersama Google Drive yang dihentikan selama 2026 → buat *client ID* sendiri bila sinkron gagal.
