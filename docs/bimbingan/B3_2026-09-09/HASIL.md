# Hasil Bimbingan 3 — 9 Sep 2026
Mahasiswa: **Rahul Ghulam Hidayatulloh** (23/519760/TK/57266) · Pembimbing: **Nopriadi, S.T., M.Sc.**

<!-- Dicatat ulang 2026-11-03 dari laporan mahasiswa. -->
- Pembimbing: Nopriadi, S.T., M.Sc.
- Tercatat di SIMASTER: [ ] isian disiapkan 26 Nov 2026 — lihat §Isian SIMASTER

## Yang dibawa
- Usulan judul: *PEMODELAN PEMROSESAN SINYAL BIO OPTIK DAN KLASIFIKASI SEL CD4+ AKIBAT INDUKSI PROTEIN HIV-1 MENGGUNAKAN
  DEEP LEARNING BERBASIS IMAGING FLOW CYTOMETRY*.

## Tanggapan dosen
- Judul **terlalu sulit**, lebih cocok untuk S2/S3, bukan S1.
- Saran judul: *KLASIFIKASI KONDISI SEL CD4⁺ PADA CITRA IMAGING FLOW CYTOMETRY MENGGUNAKAN DEEP LEARNING*.
- Arahan inti (kutipan pesan pembimbing):
  > "Tugasmu bukan sekedar membuat program deeplearning untuk menghasilkan akurasi terbaik, tapi mengetahui karakteristik
  > fisik/bio-optik apa yang membedakan sel normal, terinfeksi, dan mati. Karena ini penelitian, lakukan ekstraksi fitur
  > dan Deep Learning tidak bisa melakukan itu."

## Tugas (work order)
- WO-06 Ganti judul sesuai saran pembimbing.
- WO-07 **Ekstraksi fitur**: identifikasi karakteristik **fisik/bio-optik** yang membedakan sel **normal, terinfeksi, dan mati**
  (fokus penelitian = fitur pembeda, bukan akurasi tertinggi).

## Arahan berikutnya & jadwal
- Bimbingan berikutnya: 2026-09-23.

## Isian SIMASTER (formalitas, topik draf Bab 3) — salin ke form
> Bimbingan 3 (9 Sep) belum tercatat di SIMASTER. Atas permintaan pengguna (1 Des 2026) dicatat dengan topik pembuatan draf Bab 3,
> mengikuti pola B1 (draf Bab 1) dan B2 (draf Bab 2). Tanpa lampiran dokumen (keputusan pengguna).

| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | 1 Desember 2026 [sesuaikan] |
| Topik Bimbingan | Pembuatan draf Bab 3 (Pelaksanaan Penelitian) |
| Dokumen | — |

**Catatan Bimbingan** (teks polos):
```
Mahasiswa memaparkan draf Bab 3 (Pelaksanaan Penelitian) yang disusun mengikuti template skripsi DTNTF. Bagian alat dan bahan memuat lingkungan komputasi (Google Colab) dan perangkat lunak yang digunakan serta ringkasan tiga dataset citra publik, yaitu Essig (imaging flow cytometry brightfield sel hidup dan mati), heiDATA (mikroskopi fluoresensi sel T CD4 terpapar HIV-1), dan Illinois (time-lapse GFP ekspresi gen HIV). Bagian tata laksana memuat diagram alir penelitian, kerangka klasifikasi bertingkat kondisi sel T CD4, praproses dan segmentasi citra, ekstraksi fitur fisis citra, definisi kelas pada setiap model, model klasifikasi (regresi logistik, random forest, dan SVM), serta skema pelatihan dan validasi bersarang per kelompok percobaan yang dilengkapi uji permutasi dan selang kepercayaan bootstrap. Bab ini ditutup dengan rencana analisis hasil, termasuk metrik evaluasi yang digunakan. Tindak lanjutnya adalah melengkapi rincian metode sesuai hasil eksperimen final dan merevisi draf sesuai masukan pembimbing.
```
