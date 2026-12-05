# Hasil Bimbingan 9 — 4 Des 2026
Mahasiswa: **Rahul Ghulam Hidayatulloh** (23/519760/TK/57266) · Pembimbing: **Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM**

> Disusun oleh Claude Code (5 Des) dari rekaman bimbingan (10 menit 34 detik, diunggah 5 Des 2026 ±10.21 WIB; transkrip otomatis
> Whisper *medium*, kualitas sedang). **Kutipan di bawah adalah parafrase**, bukan kata per kata. Hal yang tidak terdengar jelas ditandai
> **[perlu konfirmasi]**. Menit 00:05–03:02 tidak tertranskripsi (hening atau tidak terdengar). Seperti B7–B8, rekaman dan transkrip
> **tidak** disimpan di repo/Drive.

| Kolom | Isi |
|---|---|
| Bimbingan ke- | 9 |
| Tanggal | Jumat, 4 Des 2026 (dikonfirmasi mahasiswa 5 Des) |
| Bentuk | Tatap muka; mahasiswa menjelaskan ulang materi B8, lalu tanya-jawab |
| Tercatat di SIMASTER | [ ] |

## 1. Yang dibawa
- Bahan B9, Latihan B9, slide B9 (13 hlm), PDF draf skripsi 107 hlm.
- Yang **terekam dibahas**: latih/validasi/uji dan *cross-validation*, FP/FN, pemilihan metrik, sisi Teknik Fisika (pengambilan citra
  dan rumus fitur), kesiapan ujian, draf naskah, slide, jumlah pertemuan.

## 2. Pertanyaan & tanggapan pembimbing
**a. Latih, validasi, uji.** Mahasiswa menjelaskan bahwa data validasi memakai validasi silang (*cross-validation*): data dibagi menjadi
beberapa lipatan, misalnya 5, setiap lipatan bergiliran menjadi data penguji dan sisanya data latih. Tidak ada koreksi dari pembimbing di
bagian yang terekam.
- **Catatan Kai:** penjelasan itu adalah *k-fold* biasa per sel, padahal yang dipakai di naskah (III.2.6) adalah **validasi silang
  bersarang per kelompok**: lapisan luar *leave-one-group-out* (data uji), lapisan dalam 3 lipatan di data latih (validasi). *K-fold*
  5 lipatan per sel hanya pembanding. Saat ujian, jelaskan metode yang benar-benar dipakai.

**b. FP dan FN.** Mahasiswa: FN = sel positif yang terlewat, FP = sel negatif yang dinyatakan positif. Pembimbing merumuskan dengan contoh:
- **FP**: dinyatakan terjangkit, ternyata tidak.
- **FN**: dinyatakan sehat, ternyata terjangkit.

**c. Metrik — belum diterima.** Mahasiswa menyebut sensitivitas, spesifisitas, *balanced accuracy*. Pembimbing menyebut metrik standar:
akurasi, sensitivitas, presisi, F1 *score*, lalu bertanya **mana yang dipilih**, yang paling cocok dengan aplikasi ini. Mahasiswa memilih
*balanced accuracy* karena merupakan rata-rata sensitivitas setiap kelas dan nilainya paling tinggi [perlu konfirmasi]. Pembimbing:
- Tinggi atau rendahnya nilai **bukan alasan**; pilihan harus **sesuai kondisi penerapannya**.
- Ini bidang kesehatan — mana yang lebih berbahaya, FP atau FN? Mahasiswa: **FN**. Pembimbing: FN berbahaya.
- Maka cari metrik yang **paling mewakili dari rumusnya**, yaitu yang **rumusnya melibatkan FN**; "dari rumusnya bisa kelihatan".
  Pembimbing menyarankan mencari sendiri (atau bertanya ke ChatGPT) metrik yang paling cocok untuk aplikasi ini.
- **Catatan Kai:** jawaban yang dicari adalah **sensitivitas (*recall*) = TP / (TP + FN)** — satu-satunya metrik standar yang langsung
  turun bila FN bertambah dan tidak dipengaruhi FP. Presisi = TP/(TP+FP) tidak memuat FN; akurasi mencampur semua; F1 memuat FN dan FP.
  *Balanced accuracy* adalah rata-rata sensitivitas, tetapi pembimbing meminta satu metrik yang paling mewakili → lihat §3 dan §5.

**d. Sisi Teknik Fisika.** Pembimbing: Teknik Fisika harus mengerti proses pengambilan citra sampai rumus fitur-fitur yang dipakai, dan
bertanya apakah mahasiswa percaya diri bila ditanya. Mahasiswa: proses pengambilan citra dan arti serta rumus fitur sudah sebagian
dipelajari. Pembimbing sempat izin makan di tengah pembicaraan.

**e. Kesiapan ujian dan draf.** Pembimbing bertanya apakah sudah siap ujian dan draf sudah lengkap. Mahasiswa: insyaallah siap; draf
lengkap; pengumpulan *soft file* **9 Des**, *hard file* **11 Des**. Pembimbing meminta mahasiswa **membuat slide** dan **mengirimkannya
kepada pembimbing**, karena saat presentasi slide itu yang dipakai.

**f. Penulisan.** Mahasiswa bertanya apakah penulisan perlu koreksi. Format sudah mengikuti template [nama yang disebut tidak jelas di
transkrip]. Untuk isi, mahasiswa meminta tinjauan; pembimbing: **kirim lewat pesan**.

**g. Lain-lain.** Pembimbing menanyakan kesiapan mahasiswa bimbingan lain untuk ujian Desember (tidak dicatat di sini). Pembimbing
mengingatkan: **harus benar-benar paham**; bila belum paham, masih ada kesempatan ujian di periode berikutnya (disebut Maret atau April),
dan menunda tidak akan merugikan [maksud persis perlu konfirmasi].

**h. Jumlah pertemuan.** Pembimbing: "Ini baru delapan pertemuan." Syarat 12 pertemuan. Disebut "dua kali lagi?" — "ya" [hitungan perlu
konfirmasi: menurut catatan repo, setelah B4 dan B9 masuk SIMASTER baru 9, jadi perlu 3 lagi]. Pembimbing bertanya apakah **besok** slide
sudah ada; mahasiswa: siap, slide akan dikirim.

## 3. Keputusan
| No | Hal | Keputusan |
|---|---|---|
| 1 | Metrik utama | **Belum diterima.** Harus dipilih dari rumus yang memuat FN karena FN lebih berbahaya di bidang kesehatan → usulan Kai: **sensitivitas (*recall*)** kelas positif sebagai metrik utama |
| 2 | Latih/validasi/uji | Tidak dipersoalkan di bagian yang terekam |
| 3 | Draf naskah | Dikirim ke pembimbing lewat pesan untuk ditinjau isinya |
| 4 | Slide presentasi | Dibuat dan dikirim ke pembimbing; dibawa di pertemuan berikutnya |
| 5 | Kesiapan ujian | Mahasiswa menyatakan siap; pembimbing menekankan harus paham |

## 4. Penugasan baru (→ Work Order)
| WO | Tugas | Target |
|---|---|---|
| WO-21 | **Metrik utama dari rumus yang memuat FN**: tetapkan sensitivitas (*recall*) sebagai metrik utama, jelaskan dari rumusnya mengapa (FN di penyebut; presisi tidak memuat FN; F1 tercampur FP; akurasi bias kelas timpang); revisi naskah | B10 / sebelum 9 Des |
| WO-22 | **Slide presentasi ujian**, dikirim ke pembimbing | B10 ("besok") |
| WO-23 | **Kirim draf naskah** ke pembimbing lewat pesan untuk ditinjau isinya | Segera |

## 5. Revisi (→ naskah) — **dikerjakan 5 Des 2026** (PDF 109 hlm, 0 error); rincian di RIWAYAT
- **Bab II.2.7**: tabel rumus metrik ditambah kolom "memuat FN? memuat FP?" → dasar pemilihan sensitivitas.
- **Bab III.3**: metrik utama = **sensitivitas kelas positif** (A: sel mati, B: sel terinfeksi; C: sensitivitas per kelas, terutama laten);
  spesifisitas sebagai pendamping; *balanced accuracy*, ROC AUC, MCC sebagai ringkasan/pendukung.
- **Bab IV, Bab V, Intisari/Abstract, Tujuan 2 (Bab I)**: urutan pelaporan angka menyesuaikan (sensitivitas dulu).
  Angka sudah ada: A sensitivitas mati 0,863; B sensitivitas terinfeksi 0,639; C sensitivitas laten 0,704 / aktif 0,782 / ditekan 0,833.
- Catatan: dengan sensitivitas sebagai metrik utama, hasil Model B (0,639) menjadi kelemahan yang harus dibahas jujur (15 dari 22 sel
  terlewat tanpa titik kapsid; label paparan, bukan infeksi per sel).

## 6. Jadwal bimbingan berikutnya
- B10: **Senin, 7 Des 2026** (dikonfirmasi mahasiswa; di rekaman pembimbing menyebut "besok") — bawa slide presentasi ujian (sudah
  dikirim sebelumnya).
- Target catatan SIMASTER: 12 sebelum pendaftaran; draf *soft file* 9 Des, *hard file* 11 Des.

## 7. Isian SIMASTER — salin ke form
| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | 4 Desember 2026 |
| Topik Bimbingan | Penjelasan validasi silang, false positive dan false negative, pemilihan metrik evaluasi, serta persiapan draf dan slide ujian |
| Dokumen | `docs/bimbingan/B9_2026-12-04/slides/Bimbingan9_Skripsi_Rahul.pdf` (248 KB, ≤ 2 MB) |

**Catatan Bimbingan** (teks polos, satu paragraf):
```
Mahasiswa menjelaskan kembali pembagian data latih, validasi, dan uji serta metode validasi silang, yaitu data dibagi menjadi beberapa lipatan yang bergiliran menjadi data penguji sementara sisanya menjadi data latih. Mahasiswa juga menjelaskan false positive sebagai sel yang dinyatakan terinfeksi padahal tidak dan false negative sebagai sel yang dinyatakan sehat padahal terinfeksi. Pembimbing menegaskan bahwa pemilihan metrik evaluasi tidak didasarkan pada nilai yang paling tinggi, melainkan pada kebutuhan penerapannya. Karena pada bidang kesehatan false negative lebih berbahaya, mahasiswa diminta memilih metrik yang rumusnya paling mewakili false negative. Pembimbing juga mengingatkan bahwa sebagai mahasiswa Teknik Fisika, mahasiswa harus memahami proses pengambilan citra hingga rumus fitur yang digunakan. Terkait persiapan ujian, draf naskah sudah lengkap dengan batas pengumpulan soft file 9 Desember dan hard file 11 Desember. Tindak lanjut: menetapkan metrik utama berdasarkan rumus yang memuat false negative dan merevisi naskah, mengirim draf naskah kepada pembimbing untuk ditinjau, serta membuat slide presentasi dan mengirimkannya kepada pembimbing sebelum pertemuan berikutnya.
```
