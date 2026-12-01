# Bahan Bimbingan 8 — [tanggal]
Mahasiswa: **Rahul Ghulam Hidayatulloh** (23/519760/TK/57266) · Pembimbing: **Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM**

> Disusun 30 Nov 2026 (berbantuan AI, wajib ditinjau dan dikuasai mahasiswa). Usulan jadwal: **Selasa, 1 Des 2026** (belum dikonfirmasi).
> Setelah tanggal pasti: ganti nama folder menjadi `B8_<YYYY-MM-DD>` dan folder Drive menjadi `B8 - <YYYY-MM-DD>`.
> Prinsip: **keputusan yang dibutuhkan ditaruh di awal**. Latihan tanya-jawab: `LATIHAN.md` di folder ini.

| Kolom | Isi |
|---|---|
| Bimbingan ke- | 8 |
| Tanggal | [tanggal] |
| Tercatat di SIMASTER | [ ] |

## 0. Keputusan yang diminta (urut prioritas)
| # | Pertanyaan | Usulan mahasiswa | Dasar |
|---|---|---|---|
| 1 | **Kelas (arahan B7: 4 kondisi).** Disetujui sebagai **kerangka bertingkat 3 model** dengan 5 keluaran akhir: mati, tidak terinfeksi, aktif, laten, ditekan? | Ya. Keempat kondisi B7 tercakup, ditambah "mati". Satu model 4 kelas tidak dapat dilatih karena tidak ada dataset yang memuat semua label, dan menggabungkan dataset membuat model mengenali **asal dataset**, bukan kondisi sel (§2) | Gambar 3.2, Tabel 3.2, `results/b8` |
| 2 | **Judul**: *Klasifikasi Kondisi **Sel T CD4** pada Infeksi HIV Berdasarkan Citra **Mikroskopi Optik** Menggunakan Machine Learning* — disetujui dan dibuatkan surat ganti judul? | Ya (berlaku untuk ketiga dataset; "Sel T CD4" sesuai istilah biologi) | WO-06 |
| 3 | **Intisari** (188 kata, 3 alinea) disetujui? Abstract (185 kata) adalah terjemahannya | Ya | PDF hlm. xiii–xv |
| 4 | **Metrik utama**: *balanced accuracy* dan ROC AUC (target ≥ 0,80), pendukung MCC, sensitivitas, spesifisitas per kelas | Ya (alasan di §3) | WO-15, Bab II.2.7 |
| 5 | **Format**: spasi 1,5 (template `satusetengahspasi`); judul Bab 3 "Pelaksanaan Penelitian" (template) | Ikuti template | Template DTNTF |
| 6 | **Administrasi**: NIP Bapak (halaman pengesahan); jadwal B9–B12 sebelum 9 Des; surat persetujuan maju sidang; cek kemiripan FT | — | Jadwal resmi DTNTF |

## 1. Laporan Work Order dari Bimbingan 7
| WO | Tugas | Status | Ringkasan eksekusi / bukti |
|---|---|---|---|
| WO-16 | Latar belakang sebagai cerita utuh | ✅ naskah | Bab I.1: praktik saat ini (*flow cytometry*: pewarna/antibodi berlabel fluoresen → histogram/diagram titik, ambang intensitas) → masalah (tanpa citra; penilaian citra manual, lambat, subjektif) → penelitian terdahulu → usulan fitur fisis + ML. Mahasiswa menguasai alurnya (lihat LATIHAN.md) |
| WO-17 | Tinjauan metode terdahulu + kekurangannya | ✅ naskah | Bab II.1 + **Tabel 2.1** (10 penelitian: objek, metode, hasil, **keterbatasan terhadap penelitian ini**). Posisi: belum ada klasifikasi kondisi sel T CD4 pada HIV dengan fitur fisis + validasi per kelompok. Tidak mengklaim "lebih akurat" karena tidak ada penelitian dengan tugas & dataset yang sama |
| WO-18 | Kelas 4 kondisi + sumber data | ✅ (bertingkat) | Tabel 3.2: definisi biologis & operasional 7 kelas di 3 model; 5 keluaran akhir. Lihat keputusan 1 |
| WO-15 | Latih/validasi/uji & metrik "di luar kepala" | ✅ naskah | Bab II.2.6–2.7, III.2.6, III.3: validasi bersarang (lapisan luar = uji, lapisan dalam = latih/validasi); metrik utama + alasannya |
| WO-14 | Rumus & arti fisis fitur | ✅ naskah | Lampiran A (41 fitur: rumus, satuan, arti fisis); Bab II.2.4 |

## 2. Mengapa kerangka bertingkat, bukan satu model 4 kelas
- **Tidak ada satu dataset** yang memuat label hidup/mati, terinfeksi/tidak, dan aktif/laten/ditekan sekaligus:
  Essig = hidup/mati (IFC *brightfield*), heiDATA = terpapar HIV-1/Mock (fluoresensi kapsid), Illinois = aktif/laten/ditekan (*time-lapse* GFP).
- **Uji B8 (gabung vs terpisah, `results/b8`)**: dari fitur yang sama, **asal dataset tertebak 0,99–1,00**; model gabungan tetap
  mencapai *balanced accuracy* 0,44–0,45 walaupun label kondisi **diacak** (peluang 0,20–0,25) → "kinerja" model gabungan berasal dari
  mengenali alat/dataset, bukan kondisi sel.
- **Solusi**: setiap tahap dilatih di datasetnya sendiri dan disusun berjenjang (hanya sel hidup dapat terinfeksi; hanya sel terinfeksi
  punya keadaan ekspresi). Batasan jujur: rantai utuh belum dapat diuji pada satu citra yang sama (Bab IV.2.5).

## 3. Hasil ML final (run Colab `20261130-0059-d6d0b24`, diulang identik `20261130-0727-05a877f`)
Diuji pada kelompok yang **tidak dipakai melatih** (percobaan / donor / *plate*):

| Model | Kelas | Sel | Model terbaik | *Balanced accuracy* [CI 95%] | ROC AUC | Permutasi |
|---|---|---|---|---|---|---|
| A | hidup / mati (Essig) | 2.173 | SVM | 0,900 [0,89–0,91] | **0,955** | p < 0,01 |
| B | tidak terinfeksi / terinfeksi (heiDATA) | 100 | *random forest* | 0,869 [0,81–0,92] | **0,838** | p < 0,01 |
| C | laten / aktif / ditekan (Illinois) | 32.253 | *random forest* | 0,776 [0,77–0,78] | **0,910** | p < 0,01 |

- **Target ROC AUC ≥ 0,80 tercapai** untuk ketiga model. Selisih skema per kelompok vs *k-fold* per sel < 0,02 (tidak bocor),
  sedangkan fitur inti Lamin B1 bocor besar (per sel 0,73 → lintas percobaan 0,45).
- **Fitur terpenting & arti fisis**: A = tekstur/gradien *brightfield* (batas indeks bias); B = jumlah titik kapsid di inti (bercak PSF,
  batas bawah jumlah kapsid); C = kemiringan intensitas GFP (produksi − degradasi reporter, dI/dt = k_p − γI).
- **Mengapa metrik ini**: kelas timpang → akurasi dan F1 menyesatkan (contoh WO-15: F1 0,72–0,77 padahal ROC AUC 0,27–0,46);
  *balanced accuracy* merata-ratakan sensitivitas tiap kelas; ROC AUC tidak bergantung pada ambang; sensitivitas/spesifisitas menunjukkan
  sel yang terlewat dan salah tuduh.

## 4. Yang dibawa / dipresentasikan
- **PDF draf skripsi lengkap** (97 hlm): Drive `Project-Skripsi/draf-pdf/Draf Skripsi - 2026-11-30.pdf` — Bab I–V, Intisari, Abstract,
  Lampiran A (rumus fitur), Lampiran B (kode & data), Daftar Lambang.
- Slide B8 (13 slide, gaya UGM seperti B5–B7): `slides/Bimbingan8_Skripsi_Rahul.pdf` (394 KB, juga untuk unggahan SIMASTER), sumber `slides/project/`; Drive `bimbingan/B8 - belum dijadwalkan/`.
- Yang **belum** lengkap di draf: verifikasi seluruh pustaka oleh mahasiswa (refs-kandidat → refs.bib), NIP pembimbing, data sidang.

## 5. Pertanyaan tambahan (bila waktu cukup)
1. Apakah pembahasan perbandingan algoritma (IV.2.3) dan analisis kesalahan (IV.2.2) sudah cukup untuk sisi Teknik Fisika?
2. Apakah keterbatasan (Model B hanya 100 sel/2 percobaan; Illinois = Jurkat, bukan sel primer) perlu ditambah eksperimen, atau cukup dibahas?

## 6. Isian SIMASTER (draf 1 Des 2026, dari bahan ini) — salin ke form
> Disusun dari Bahan B8 sebelum bimbingan berlangsung, jadi butir 1–5 hanya berisi yang **dipaparkan mahasiswa**.
> **Setelah bimbingan:** ganti kalimat "Diajukan persetujuan…" dengan tanggapan/keputusan pembimbing yang sebenarnya, lalu sesuaikan tindak lanjut.

| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | [tanggal B8] |
| Topik Bimbingan | Hasil machine learning final dan draf skripsi lengkap: kerangka klasifikasi bertingkat, metrik evaluasi, judul, dan Intisari |
| Dokumen | `docs/bimbingan/B8_belum-dijadwalkan/slides/Bimbingan8_Skripsi_Rahul.pdf` (394 KB) |

**Catatan Bimbingan** (teks polos):
```
1. Mahasiswa melaporkan tindak lanjut bimbingan 7: latar belakang disusun sebagai alur utuh (praktik flow cytometry saat ini, keterbatasan penilaian citra secara manual, penelitian terdahulu, usulan fitur fisis dan machine learning); tinjauan 10 penelitian terdahulu beserta keterbatasannya terhadap penelitian ini; serta definisi kelas kondisi sel.
2. Kondisi sel diklasifikasikan dengan kerangka bertingkat tiga model: Model A hidup/mati (dataset Essig), Model B terinfeksi/tidak terinfeksi (heiDATA), dan Model C ekspresi HIV aktif/laten/ditekan (Illinois). Satu model gabungan tidak digunakan karena tidak ada dataset yang memuat semua label, dan pengujian menunjukkan model gabungan mengenali asal dataset, bukan kondisi sel.
3. Hasil machine learning final yang diuji pada kelompok percobaan yang tidak dipakai melatih: Model A (SVM) ROC AUC 0,955; Model B (random forest) ROC AUC 0,838; Model C (random forest) ROC AUC 0,910; ketiganya memenuhi target ROC AUC >= 0,80 dan signifikan pada uji permutasi (p < 0,01).
4. Metrik utama yang diusulkan adalah balanced accuracy dan ROC AUC, didukung MCC, sensitivitas, dan spesifisitas per kelas, karena kelas data tidak seimbang sehingga akurasi dan F1 dapat menyesatkan.
5. Mahasiswa menyerahkan draf skripsi lengkap (Bab I-V, Intisari, Abstract, Lampiran rumus dan arti fisis 41 fitur). Diajukan persetujuan atas kerangka kelas bertingkat, judul baru "Klasifikasi Kondisi Sel T CD4 pada Infeksi HIV Berdasarkan Citra Mikroskopi Optik Menggunakan Machine Learning", dan Intisari.
Tindak lanjut: merevisi draf sesuai masukan pembimbing, memverifikasi seluruh pustaka, dan menjadwalkan bimbingan berikutnya sebelum batas unggah draf 9 Desember 2026.
```
