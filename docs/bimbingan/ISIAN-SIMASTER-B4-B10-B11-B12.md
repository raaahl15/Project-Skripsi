# Isian SIMASTER — B4, B10, B11, B12
Mahasiswa: **Rahul Ghulam Hidayatulloh** (23/519760/TK/57266) · Pembimbing: **Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM**

> Disusun 8 Des 2026 (Claude Code) atas keputusan mahasiswa: **B4 = pembuatan draf Bab 4** (dicatat sebagai formalitas, mengikuti
> pola B1 → draf Bab 1 dan B2 → draf Bab 2), **B10 = slide dan naskah lewat WhatsApp**, **B11 = pembuatan draf Bab 5**, **B12 = fiksasi
> naskah siap ujian**. Isian B4 yang lama (judul, DL → ML, dataset) tetap tersimpan di `B4_2026-09-23/HASIL.md` sebagai arsip.
> Semua lampiran ≤ 2 MB ada di `docs/bimbingan/_lampiran-simaster/` (juga di Drive, folder bimbingan masing-masing).
> Catatan hanya memuat apa yang dikerjakan dan dikirim mahasiswa. **Jika pembimbing membalas di WA**, tambahkan satu kalimat
> tanggapannya sebelum "Tindak lanjut" (salin apa adanya).

| Bimbingan | Tanggal | Topik | Lampiran |
|---|---|---|---|
| B4 | 8 Des 2026 (tanggal pengisian) | Pembuatan draf Bab 4 | `Draf_Bab_IV_Rahul.pdf` (24 hlm, 1,14 MB) |
| B10 | 7 Des 2026 | Slide ujian dan draf naskah (WA) | `docs/sidang/slides/Slide_Sidang_Rahul.pdf` (15 hlm, 0,96 MB) |
| B11 | 8 Des 2026 | Pembuatan draf Bab 5 | `Draf_Bab_V_Intisari_Rahul.pdf` (7 hlm, 0,12 MB) |
| B12 | 9 Des 2026 | Fiksasi naskah siap ujian | `Draf_Skripsi_Lengkap_Rahul.pdf` (109 hlm, 1,48 MB; gambar dikompres) |

---

## B4 — Pembuatan draf Bab 4
| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | 8 Desember 2026 |
| Topik Bimbingan | Pembuatan draf Bab 4 (Hasil dan Pembahasan) |
| Dokumen | `Draf_Bab_IV_Rahul.pdf` |

**Catatan Bimbingan:**
```
Mahasiswa memaparkan draf Bab 4 (Hasil dan Pembahasan) yang disusun mengikuti template skripsi DTNTF. Subbab Hasil menyajikan 41 fitur hasil ekstraksi dari tiga dataset, yaitu 13 fitur citra fluoresensi heiDATA, 19 fitur citra brightfield Essig, dan 9 fitur lintasan intensitas GFP Illinois, serta kinerja tiga model klasifikasi bertingkat yang diuji pada percobaan, donor, atau plate yang tidak dipakai melatih. Model A (sel hidup dan mati) mencapai sensitivitas kelas mati 0,863 dengan spesifisitas 0,932, Model B (sel tidak terinfeksi dan terinfeksi) mencapai sensitivitas kelas terinfeksi 0,639 dengan spesifisitas 1,000, dan Model C (ekspresi gen HIV aktif, laten, dan ditekan) mencapai sensitivitas kelas laten 0,704, aktif 0,782, dan ditekan 0,833. Subbab Hasil juga menyajikan pengaruh skema validasi per sel dan per percobaan, uji permutasi label yang menunjukkan bahwa kinerja ketiga model tidak disebabkan kebetulan (p < 0,01), serta uji ketahanan. Subbab Pembahasan memuat tafsiran fisis fitur yang membedakan kondisi sel, analisis kesalahan klasifikasi, perbandingan algoritma regresi logistik, random forest, dan SVM, efek batch dan kebocoran data, kerangka klasifikasi bertingkat, keterbatasan penelitian, serta posisi penelitian terhadap penelitian terdahulu. Tindak lanjut: menyelaraskan Bab 4 dengan metrik utama sensitivitas dan menyusun Bab 5 berdasarkan hasil dan pembahasan.
```

---

## B10 — Slide ujian dan draf naskah (WhatsApp)
| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | 7 Desember 2026 |
| Topik Bimbingan | Peninjauan slide presentasi ujian dan draf naskah skripsi lengkap |
| Dokumen | `Slide_Sidang_Rahul.pdf` |

**Catatan Bimbingan:**
```
Bimbingan dilakukan secara daring melalui WhatsApp. Mahasiswa mengirimkan slide presentasi ujian skripsi sebanyak 15 halaman dan draf naskah skripsi lengkap (Bab I sampai Bab V beserta lampiran) yang telah direvisi sesuai arahan bimbingan sebelumnya, yaitu sensitivitas ditetapkan sebagai metrik utama karena rumusnya memuat false negative yang lebih berbahaya pada bidang kesehatan. Slide disusun untuk presentasi 15 menit, meliputi latar belakang, masalah, tujuan, data dan rantai pembentukan citra, fitur dan rumusnya, pembagian data latih, validasi, dan uji, pemilihan metrik, hasil ketiga model, tafsiran fisis, keputusan rekayasa, serta kesimpulan dan saran. Tindak lanjut: menindaklanjuti masukan pembimbing atas slide dan naskah, kemudian menyelesaikan Bab 5 serta fiksasi naskah sebelum batas unggah 9 Desember.
```

---

## B11 — Pembuatan draf Bab 5
| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | 8 Desember 2026 |
| Topik Bimbingan | Pembuatan draf Bab 5 (Kesimpulan dan Saran) serta Intisari dan Abstract |
| Dokumen | `Draf_Bab_V_Intisari_Rahul.pdf` |

**Catatan Bimbingan:**
```
Mahasiswa memaparkan draf Bab 5 (Kesimpulan dan Saran) beserta Intisari dan Abstract yang disusun berdasarkan hasil dan pembahasan pada Bab 4. Kesimpulan pertama menyatakan bahwa fitur fisis yang dapat ditafsirkan dapat diekstraksi secara otomatis dari tiga jenis citra mikroskopi optik, dengan kualitas ekstraksi ditunjukkan oleh kesesuaian label pewarna Live-Dead dengan label ahli (ROC AUC 0,994-1,000) dan kesesuaian intensitas hasil ekstraksi sendiri dengan data penulis Illinois (r = 0,985). Kesimpulan kedua menyatakan bahwa dengan sensitivitas sebagai metrik utama, Model A mencapai sensitivitas kelas mati 0,863, Model B mencapai sensitivitas kelas terinfeksi 0,639, dan Model C mencapai sensitivitas kelas laten 0,704, dengan target ROC AUC minimal 0,80 tercapai untuk ketiga model dan uji permutasi menunjukkan p < 0,01. Kesimpulan ketiga menyatakan bahwa fitur yang paling membedakan kondisi sel berkaitan dengan mekanisme pembentukan kontras optik, yaitu tekstur GLCM dan gradien citra brightfield pada Model A, jumlah titik kapsid perinuklear dan di dalam inti pada Model B, serta kemiringan lintasan intensitas GFP pada Model C. Saran mencakup dataset dengan seluruh label pada sel yang sama, konfirmasi label infeksi per sel, pengujian pada sel T CD4 primer, fitur dari z-stack tiga dimensi, penyaringan kualitas objek, validasi pada alat pencitraan lain, serta penyesuaian ambang keputusan terhadap jenis kesalahan yang paling merugikan. Tindak lanjut: memfiksasi seluruh naskah untuk diunggah sebagai berkas pendaftaran ujian skripsi.
```

---

## B12 — Fiksasi naskah siap ujian
| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | 9 Desember 2026 |
| Topik Bimbingan | Fiksasi naskah skripsi dan kesiapan ujian skripsi |
| Dokumen | `Draf_Skripsi_Lengkap_Rahul.pdf` |

**Catatan Bimbingan:**
```
Mahasiswa mengirimkan naskah skripsi lengkap sebanyak 109 halaman untuk difiksasi sebelum diunggah sebagai berkas pendaftaran ujian. Naskah terdiri atas halaman muka, Intisari dan Abstract, Bab I Pendahuluan, Bab II Tinjauan Pustaka, Bab III Pelaksanaan Penelitian, Bab IV Hasil dan Pembahasan, Bab V Kesimpulan dan Saran, Daftar Pustaka, serta Lampiran A tentang definisi, rumus, dan arti fisis fitur citra dan Lampiran B tentang ketersediaan kode program dan data. Naskah telah memuat seluruh arahan bimbingan sebelumnya, yaitu ekstraksi fitur fisis pembeda kondisi sel, pembagian data latih, validasi, dan uji dengan validasi per percobaan, sensitivitas sebagai metrik utama karena memuat false negative, rantai pembentukan citra dari objek hingga fitur, serta alasan setiap keputusan rekayasa. Slide presentasi ujian sebanyak 15 halaman untuk presentasi 15 menit juga telah disiapkan sesuai isi naskah. Mahasiswa memohon penilaian catatan bimbingan di SIMASTER sebagai syarat pendaftaran ujian. Tindak lanjut: mengunggah draf skripsi dan slide presentasi paling lambat 9 Desember, menyerahkan hardcopy dua eksemplar paling lambat 11 Desember, dan mempersiapkan ujian skripsi pada 21-23 Desember 2026.
```
