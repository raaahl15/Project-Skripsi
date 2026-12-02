# Hasil Bimbingan 8 — 1 Des 2026
Mahasiswa: **Rahul Ghulam Hidayatulloh** (23/519760/TK/57266) · Pembimbing: **Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM**

> Disusun oleh Claude Code (1 Des) dari rekaman bimbingan (7 menit 16 detik, Voice Memos iPhone, dibuat 1 Des 2026 ±12.38 WIB;
> transkrip otomatis Whisper *medium*, kualitas sedang). **Kutipan di bawah adalah parafrase**, bukan kata per kata.
> Hal yang tidak terdengar jelas ditandai **[perlu konfirmasi]**. Rekaman **dimulai di tengah pembicaraan**, jadi bagian awal bimbingan
> tidak terekam. Seperti B7, rekaman dan transkrip **tidak** disimpan di repo/Drive.

| Kolom | Isi |
|---|---|
| Bimbingan ke- | 8 (SIMASTER: entri berikutnya setelah B1, B2, B5, B6, B7) |
| Tanggal | Selasa, 1 Des 2026 |
| Bentuk | Tatap muka; tanya-jawab gaya ujian ("*drill*" lanjutan B7) |
| Tercatat di SIMASTER | [x] dimasukkan mahasiswa (dilaporkan 2 Des 2026) |

## 1. Yang dibawa
- Bahan B8 (keputusan §0, laporan WO-14–18, hasil ML final), slide B8, PDF draf skripsi 97 hlm.
- Yang **terekam dibahas**: alasan keputusan rekayasa, identitas Teknik Fisika (rantai pembentukan citra), progres/masalah, dataset,
  latih–validasi–uji, dan metrik. Keputusan Bahan §0 (kelas bertingkat, judul, intisari, format, administrasi) **tidak terdengar di
  rekaman** → isi §3 bila dibahas sebelum rekaman dimulai.

## 2. Pertanyaan & tanggapan pembimbing
**a. Keputusan rekayasa harus ditulis di laporan.** (Awal rekaman, terpotong.) Pembimbing menyebut pertimbangan akurasi, **waktu**, dan
**biaya**: setiap *engineering decision* — kenapa sesuatu dilakukan dengan cara itu — **harus dimasukkan di laporan**.

**b. Pembeda dengan Informatika/Elektro: tahu bagaimana citra dihasilkan.** Bila pekerjaannya hanya pengolahan citra lalu pengambilan
keputusan dengan *machine learning* [kata "machine learning" perlu konfirmasi], itu juga dikerjakan Informatika (dan Elektro) — lalu
apa pembedanya? Di laporan, mahasiswa harus menunjukkan bahwa ia **tahu sistemnya dari awal**: kejadian/objek → **masuk sensor** →
**pengolahan sinyal** → pengolahan/rekonstruksi citra → citra jadi → baru citra dimasukkan ke model. "Kamu tahu gambar besarnya."

**c. Masalah saat ini.** Mahasiswa: tidak ada masalah besar; tinggal menyusun draf per bab karena **data sudah selesai semua**.
Ditanya datanya dari mana: dataset publik; dua tentang sel T CD4 berupa citra, satu berupa citra *time-lapse* (video).

**d. Latih, validasi, uji.** Ditanya apakah sudah melalui *training*, validasi, *testing* dan bedanya. Jawaban mahasiswa kurang tepat
(latih dengan data uji, lalu divalidasi dengan "data uji yang lain"). Pembimbing meluruskan:
- **Latih** = mencari **parameter model matematis**.
- **Validasi** = **memilih model matematis mana yang paling tepat**, antara lain agar tidak terjadi ***overfitting***.
- **Uji** = setelah memilih, model diuji; **datanya berbeda-beda** untuk ketiga tahap.

Ditanya "validasinya menggunakan apa?", mahasiswa menjawab *random forest*. Pembimbing: **validasi bukan *random forest***; validasi
punya **metode** sendiri, dan mahasiswa harus paham **kenapa metode itu bisa dipakai untuk validasi**. "Jangan sampai tidak paham" —
di ujian, tidak memahami validasi bisa berakibat dicoret/diulang [kalimat persis perlu konfirmasi].

**e. Metrik.** Mahasiswa: metrik utama *balanced accuracy*, alasannya "paling cocok" dan **hasilnya paling tinggi**. Pembimbing:
**bukan itu alasannya**. Informatika boleh mengukur semua metrik, tetapi mahasiswa harus memilih satu atau dua yang **paling cocok
untuk kebutuhannya**, berdasarkan mana yang lebih kritis: ***false positive* atau *false negative*** pada kasus identifikasi apakah sel
rusak/terinfeksi atau tidak. Harus paham arti FP/FN dan **hubungannya dengan tiap metrik**.

**f. Penutup.** "Ini saya sekilas saja"; saat ujian harus paham dan **lancar menjelaskan**. Jangan sampai tulisannya ada tetapi hal-hal
dasar ini tidak dipahami — penguji akan langsung tahu bahwa naskahnya dibuat ChatGPT ("teci piti" di transkrip) [perlu konfirmasi].
Pembimbing sengaja mengulang-ulang hal ini; **saat bertemu lagi besok** mahasiswa harus sudah paham jelas. Pembimbing menyebut "sudah saya
tulis" [konteks perlu konfirmasi: catatan pembimbing?]. Ditutup dengan "apakah sudah paham?" — "siap".

## 3. Keputusan
| No | Pertanyaan (Bahan B8 §0) | Keputusan |
|---|---|---|
| 1 | Kerangka bertingkat 3 model | Tidak terekam [perlu konfirmasi mahasiswa]. Pembimbing tidak mempersoalkan dataset/kelas di bagian yang terekam |
| 2 | Judul + surat ganti judul | Tidak terekam [perlu konfirmasi] |
| 3 | Intisari | Tidak terekam [perlu konfirmasi] |
| 4 | Metrik utama | **Belum diterima**: alasan "nilainya paling tinggi" ditolak; alasan harus dari biaya FP vs FN |
| 5–6 | Format, administrasi | Tidak terekam [perlu konfirmasi] |
| — | Laporan | Alasan setiap keputusan rekayasa (akurasi, waktu, biaya) dan rantai pembentukan citra **wajib ada di naskah** |

## 4. Penugasan baru (→ Work Order)
| WO | Tugas | Target |
|---|---|---|
| WO-19 | **Rantai pembentukan citra** (objek → optik → sensor → sinyal → rekonstruksi → citra → fitur → ML) untuk ketiga dataset, di naskah dan "di luar kepala"; inilah pembeda Teknik Fisika | B9 / ujian |
| WO-20 | **Alasan keputusan rekayasa** (akurasi, waktu, biaya) ditulis eksplisit di naskah: ML klasik vs *deep learning*, fitur fisis, skema validasi, algoritma, metrik | B9 |
| (WO-15) | Lanjutan: (1) validasi = **metode** (validasi silang bersarang), bukan algoritma; (2) alasan metrik dari **FP vs FN**, bukan nilai tertinggi | B9 / ujian |

## 5. Revisi (→ naskah) — **sudah dimasukkan 1 Des 2026**; peta lokasi jawaban: Bahan B9 §0a
- **Bab II.2 (Pembentukan Citra Optik Sel)**: sudah ada fluoresensi, PSF, batas Rayleigh, linearitas intensitas; **belum ada sensor/kamera**
  (foton → elektron, derau, digitalisasi) dan rantai akuisisi per alat (IFC Essig, konfokal heiDATA, *time-lapse* Illinois) → WO-19.
- **Bab III**: subbab/tabel "pertimbangan rekayasa" (alternatif, kriteria akurasi–waktu–biaya, pilihan) → WO-20. Contoh yang sudah ada:
  uji permutasi Model C memakai regresi logistik karena alasan waktu (Bab III.2.6) — diangkat menjadi pola untuk keputusan lain.
- **Bab III.2.6 (perlu diperiksa)**: algoritma terbaik saat ini dipilih dengan MCC tertinggi pada **gabungan lipatan uji**. Menurut definisi
  pembimbing, pemilihan model adalah tugas **validasi**, dan data uji tidak boleh ikut memilih. Opsi: pilih algoritma di lapisan dalam,
  atau sajikan ketiga algoritma sebagai pembanding (tanpa "terbaik" dari data uji). Diputuskan mahasiswa bersama Kai di sesi berikut.
- **Bab II.2.7 / III.3**: alasan metrik ditulis dari sudut FP/FN pada tiap model (lihat §8).

## 6. Jadwal bimbingan berikutnya
- B9: **Kamis 3 Des atau Jumat 4 Des 2026** (dikonfirmasi mahasiswa 1 Des; di rekaman pembimbing menyebut "besok") — materi: latih/validasi/uji, metode validasi, metrik dari FP/FN,
  rantai pembentukan citra, harus dijawab lancar. Target ≥ 12 catatan SIMASTER dinilai sebelum 9 Des.

## 7. Isian SIMASTER — salin ke form
| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | 1 Desember 2026 |
| Topik Bimbingan | Pemahaman alur latih, validasi, dan uji, pemilihan metrik evaluasi, serta pembentukan citra dan alasan keputusan rekayasa dalam laporan |
| Dokumen | `docs/bimbingan/B8_2026-12-01/slides/Bimbingan8_Skripsi_Rahul.pdf` (394 KB, ≤ 2 MB) |

**Catatan Bimbingan** (teks polos, satu paragraf):
```
Mahasiswa menyampaikan bahwa pengolahan data dari dataset publik citra sel T CD4, termasuk citra time-lapse, telah selesai dan saat ini sedang menyusun draf naskah per bab. Pembimbing menekankan bahwa setiap keputusan rekayasa, misalnya pertimbangan akurasi, waktu, dan biaya, harus dijelaskan alasannya di dalam laporan. Sebagai pembeda dengan bidang informatika, mahasiswa diminta menunjukkan pemahaman tentang bagaimana citra dihasilkan, mulai dari objek yang ditangkap sensor, pengolahan sinyal, hingga terbentuk citra yang kemudian diolah oleh model. Pembimbing juga meluruskan perbedaan tahap latih, validasi, dan uji: tahap latih untuk menentukan parameter model matematis, tahap validasi untuk memilih model yang paling tepat dan mencegah overfitting, dan tahap uji untuk mengukur kinerja dengan data yang berbeda, serta menegaskan bahwa validasi merupakan metode tersendiri, bukan algoritma klasifikasi. Untuk metrik evaluasi, mahasiswa diminta memilih metrik berdasarkan kebutuhan kasus, yaitu pertimbangan false positive dan false negative pada identifikasi kondisi sel, bukan berdasarkan nilai yang paling tinggi. Tindak lanjut: menambahkan rantai pembentukan citra dan alasan keputusan rekayasa ke naskah, serta menguasai konsep validasi dan alasan pemilihan metrik sehingga dapat dijelaskan dengan lancar pada pertemuan berikutnya dan saat ujian.
```

## 8. Catatan untuk mahasiswa (dari Kai — siapkan sebelum B9/ujian)
- **Jawaban "validasinya pakai apa?"** (sesuai yang benar-benar dikerjakan, Bab III.2.6): "Validasi silang bersarang. Lapisan luar
  *leave-one-group-out*: satu percobaan/donor/*plate* menjadi data uji. Lapisan dalam: dari data latih saja, validasi silang 3 lipatan
  untuk memilih hiperparameter (pencarian grid, dinilai *balanced accuracy*). *Random forest*, SVM, regresi logistik adalah **model**
  yang divalidasi, bukan metode validasinya." Alasan metode ini bisa dipakai: setiap data uji tidak pernah dilihat saat latih/validasi,
  dan pembagian per kelompok mencegah efek *batch* ikut menaikkan nilai.
- **Jawaban "kenapa metrik itu?"** jangan pernah "karena nilainya paling tinggi" (itu memilih metrik setelah melihat hasil). Susun dari
  FP/FN: misalnya pada Model B, FN = sel terinfeksi terlewat (lebih mahal jika tujuannya menemukan sel terinfeksi/reservoir), FP = sel
  sehat dituduh terinfeksi. Karena kelas timpang, akurasi bisa tinggi walau satu kelas terlewat semua → dipakai **sensitivitas &
  spesifisitas** per kelas (langsung mengukur FN dan FP), dirangkum *balanced accuracy* (rata-rata sensitivitas tiap kelas) dan ROC AUC
  (tanpa ambang). Tentukan sendiri mana yang paling kritis per model (A: sel mati lolos sebagai hidup? C: laten salah dikira aktif?).
- **Bila ditanya "beda dengan Informatika?"**: Teknik Fisika memahami citra sebagai hasil pengukuran fisis — PSF/batas difraksi
  menentukan bahwa titik kapsid = batas bawah jumlah kapsid; intensitas fluoresensi hanya sebanding jumlah fluorofor dalam rezim linear,
  sehingga fitur intensitas rentan efek *batch*; fitur dipilih karena arti fisisnya (Lampiran A).
