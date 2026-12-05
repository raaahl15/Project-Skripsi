# Bahan Bimbingan 9 — Kamis 3 / Jumat 4 Des 2026
Mahasiswa: **Rahul Ghulam Hidayatulloh** (23/519760/TK/57266) · Pembimbing: **Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM**

> Disusun 1 Des 2026 (Claude Code, wajib ditinjau dan dikuasai mahasiswa). Tanggal: Kamis 3 atau Jumat 4 Des (belum pasti).
> Setelah tanggal pasti: ganti nama folder menjadi `B9_<YYYY-MM-DD>` dan folder Drive menjadi `B9 - <YYYY-MM-DD>`.
> Fokus: **menjawab lancar tiga hal yang belum diterima di B8** (validasi, metrik dari FP/FN, pembentukan citra). Latihan: `LATIHAN.md`.
> Angka dari `results/final/model_*/metrics.json` (run `20261201-0836-a147350`, algoritma dipilih di lapisan validasi).

| Kolom | Isi |
|---|---|
| Bimbingan ke- | 9 |
| Tanggal | [Kamis 3 / Jumat 4 Des 2026] |
| Tercatat di SIMASTER | [ ] |

## 0. Keputusan yang diminta (urut prioritas)
| # | Pertanyaan | Usulan mahasiswa | Dasar |
|---|---|---|---|
| 1 | **Metrik utama dari FP/FN**: sensitivitas & spesifisitas per kelas (langsung mengukur FN dan FP), dirangkum *balanced accuracy*; ROC AUC pendukung | Ya; kelas paling kritis per model di §2 | B8 §2e, WO-15 |
| 2 | **Laporan: algoritma sekarang dipilih di lapisan validasi** (sudah dikerjakan 1 Des, run Colab `20261201-0836`). Hasil: A 0,898 / AUC 0,955; B 0,820 / 0,828; C 0,773 / 0,907 (semua AUC ≥ 0,80, p < 0,01). Selisih dengan cara lama (pilih dari data uji) = besar optimisme: A 0,002, B 0,049, C 0,003 | Mohon persetujuan cara ini | Definisi validasi pembimbing B8 §2d; Bab III.2.6, IV.2.3 |
| 3 | **Rantai pembentukan citra** (Gambar baru Bab II/III) sudah cukup sebagai sisi Teknik Fisika? | Ya (§3) | WO-19 |
| 4 | **Tabel keputusan rekayasa** (akurasi–waktu–biaya) di Bab III | Ya (contoh §4) | WO-20 |
| 5 | Yang belum terekam di B8: kerangka 3 model, judul + surat ganti judul, Intisari | Mohon konfirmasi | Bahan B8 §0 |
| 6 | **Jadwal B10–B12** (perlu 12 catatan SIMASTER dinilai sebelum 9 Des; sudah masuk 7: B1–B3, B5–B8) | Usulan: Senin 7, Selasa 8, Rabu 9 Des pagi | Jadwal resmi DTNTF |

## 0a. Peta jawaban B8 di naskah (draf PDF 1 Des 2026, 107 hlm)
Setiap pertanyaan/arahan B8 sekarang punya jawaban tertulis di naskah:

| Arahan / pertanyaan B8 | Lokasi di naskah | Isi singkat |
|---|---|---|
| Keputusan rekayasa (akurasi, waktu, biaya) harus ada di laporan | **III.2.7 Pertimbangan Rekayasa, Tabel 3.4** | 10 keputusan (termasuk pemilihan algoritma): sumber citra, fitur vs *deep learning*, model bertingkat, pembagian per kelompok, algoritma Model C (+0,040 bAcc vs 23–25 menit), subsampel SVM, permutasi logreg, lintasan Illinois, Colab |
| Bagaimana citra dihasilkan (pembeda dengan Informatika) | **II.2.2** (rantai, sensor & SNR Pers. baru, ADC, Δ = p_s/M_tot, Nyquist, TDI, *spinning disk*); **III.1.2, Tabel 3.2** (rantai per dataset) + analisis Nyquist | Spesifikasi terverifikasi dari paper + metadata |
| Beda latih, validasi, uji | **II.2.6** (peran tiap data, *overfitting*) | Latih = parameter; validasi = pilih model, cegah *overfitting*; uji = sekali di akhir |
| Validasinya pakai apa / kenapa metode itu | **II.2.6** (validasi silang = metode, bukan algoritma; alasan bisa dipakai); **III.2.6** (peran data di penelitian ini, lapisan dalam) | Validasi silang bersarang per kelompok |
| Kenapa metrik itu (FP vs FN) | **II.2.7** (pilih dari kesalahan paling merugikan, contoh akurasi menyesatkan); **III.3** (FP/FN per model); **IV.2.2** (angka FN/FP tiap model) | FN lebih merugikan → sensitivitas diutamakan; bAcc = rata-rata sensitivitas; ROC AUC |
| Model dipilih dengan data apa? | **III.2.6** (algoritma dipilih per lipatan dari skor validasi lapisan dalam); **IV.1.2–IV.1.4** (algoritma terpilih per lipatan); **IV.2.3** (selisih dengan cara lama = optimisme) | Data uji tidak ikut memilih model |

## 1. Laporan Work Order dari Bimbingan 8
| WO | Tugas | Status | Ringkasan |
|---|---|---|---|
| WO-15 | Latih/validasi/uji & metrik "di luar kepala" | ✅ naskah | II.2.6, II.2.7, III.2.6, III.3, IV.2.2 diperbarui; latihan lisan LATIHAN A–B |
| WO-19 | Rantai pembentukan citra | ✅ naskah | II.2.2 (sensor, SNR, Δ = p_s/M_tot, Nyquist, TDI) + Tabel 3.2 (rantai per dataset, terverifikasi) |
| WO-20 | Alasan keputusan rekayasa | ✅ naskah | III.2.7 + Tabel 3.4 |

## 2. Metrik dari sudut FP/FN (data uji, model utama = algoritma dipilih di validasi)
| Model | Kelas positif | FN (terlewat) | FP (salah tuduh) | Mana lebih mahal | Hasil |
|---|---|---|---|---|---|
| A hidup/mati | mati | sel mati dianggap hidup → ikut diteruskan ke Model B/C dan mencemari analisis infeksi | sel hidup dibuang → data berkurang | **FN** | sensitivitas mati 0,863 (122 dari 891 terlewat); spesifisitas 0,932 (87 dari 1.282 hidup dibuang) |
| B terinfeksi/tidak | terinfeksi | sel terinfeksi dianggap sehat → tidak diteruskan ke Model C | sel sehat dianggap terinfeksi → masuk Model C | **FN** | spesifisitas 1,000 (0 FP dari 39 Mock); sensitivitas 0,639 (22 dari 61 terlewat, semuanya di S3B: 15 tanpa kapsid sama sekali, 7 kapsid sedikit di bawah ambang hasil latih 1G) |
| C aktif/laten/ditekan | per kelas | sel **laten** (reservoir) salah dikira aktif/ditekan | kelas lain dikira laten | **FN laten** | sensitivitas laten 0,704 (terendah; 3.113 → aktif, 1.289 → ditekan), aktif 0,782, ditekan 0,833 |

Mengapa bukan akurasi: kelas timpang. Contoh Model C: model yang selalu menjawab "laten" mendapat akurasi 14.885/32.253 = 0,46
tetapi *balanced accuracy* 0,33 (setara tebak acak 3 kelas). *Balanced accuracy* = rata-rata sensitivitas tiap kelas, jadi FN setiap
kelas dihitung setara walau ukurannya berbeda. ROC AUC tidak bergantung ambang, sehingga ambang dapat digeser untuk menurunkan FN.

## 3. Rantai pembentukan citra (WO-19) — **terverifikasi 1 Des 2026**
Rantai umum: objek (sel + penanda) → interaksi cahaya (*brightfield*: serapan & beda indeks bias; fluoresensi: eksitasi → emisi) →
lensa objektif (NA → PSF, batas Rayleigh d = 0,61λ/NA) → filter (memisahkan panjang gelombang) → **sensor** (foton → fotoelektron;
derau tembak, derau baca, saturasi) → digitalisasi (ADC) → rekonstruksi (*z-stack* → MIP; *time-lapse* → lintasan per sel) → citra →
segmentasi → **fitur fisis** → model ML.

### 3a. Spesifikasi akuisisi per dataset
| Tahap rantai | **Essig** (Model A) | **heiDATA** (Model B) | **Illinois** (Model C) |
|---|---|---|---|
| Objek & penanda | Sel T CD4 memori + sel B-LCL; kanal *brightfield* tanpa pewarna (pewarna lain hanya untuk cek label) | Sel T CD4 primer istirahat, difiksasi; antibodi anti-kapsid (CA) & anti-Lamin B1 + antibodi sekunder Alexa Fluor | Sel Jurkat hidup dengan sirkuit gen HIV minimal + reporter **GFP** |
| Instrumen | Amnis **ImageStreamX Mark II** (*imaging flow cytometer*): sel mengalir satu per satu | PerkinElmer **UltraVIEW VoX** 3D ***spinning disk confocal*** | **Nikon Ti** (*widefield* fluoresensi), fokus dijaga *Perfect Focus System* |
| Sumber cahaya | 5 laser: 405, 488, 561, 592, 640 nm; *brightfield* = cahaya transmisi | Laser kanal 405, 488, 568, 640 nm | Spectra/Aura multi-garis; yang aktif **470 nm** (daya 22%); emisi GFP **530 nm** |
| Objektif | **60×, NA 0,9** | **100× imersi minyak** (NA tidak disebut di paper) | **Plan Apo λ 10×, NA 0,45**, udara (n = 1) |
| Sensor | **CCD mode TDI** (*time-delay integration*), 2 kamera, hingga 12 kanal | Kamera (jenis tidak disebut di paper) | Kamera **Flash4.0** (sCMOS), *binning* 1×1, eksposur **100 ms** |
| Digitalisasi & ukuran piksel | **0,3 µm/piksel** | 16 bit, 512×512, **0,133 µm/piksel** | 16 bit, 2048×2044, **0,646 µm/piksel** |
| Rekonstruksi | Satu citra per sel per kanal (HDF5) | *z-stack* 31–36 irisan, jarak **0,2 µm** → MIP (Pers. 2.1) | 192 bingkai selama 48 jam (**tiap 15 menit**) → pelacakan sel → lintasan intensitas GFP |
| Fitur fisis (Lampiran A) | Bentuk, tekstur, gradien *brightfield* (batas indeks bias) | Jumlah titik kapsid (deteksi LoG σ 1–3 piksel ≈ ukuran PSF) di inti & tepi inti | Kemiringan & fluktuasi intensitas GFP (dI/dt = k_p − γI) |
| Sumber | Shetab Boushehri dkk. 2023 (Methods); situs Cytek (TDI-CCD, NA, piksel) | Ananth dkk. 2024 (Methods); metadata TIFF dataset | **Metadata berkas ND2** sumur demo (`WellK16`, direkam 29 Okt 2017) |

### 3b. Analisis fisis (bahan jawaban "di mana Teknik Fisikanya")
- **Kecocokan sensor–optik (Illinois):** piksel kamera Flash4.0 6,5 µm ÷ perbesaran 10× = 0,65 µm, sama dengan kalibrasi metadata
  0,646 µm → ukuran piksel di sampel = ukuran piksel sensor / perbesaran. [6,5 µm = spesifikasi umum ORCA-Flash4.0, belum dirujuk]
- **Resolusi vs sampling (Illinois):** d = 0,61 × 530 nm / 0,45 ≈ **0,72 µm**; Nyquist menuntut piksel ≤ d/2 ≈ 0,36 µm, tetapi piksel
  0,646 µm → **di bawah Nyquist**. Tidak masalah untuk tujuan ini karena fiturnya intensitas rata-rata seluruh sel (diameter sel jauh
  lebih besar dari piksel), bukan detail di dalam sel. Pilihan 10× = keputusan rekayasa: medan pandang luas → banyak sel per sumur
  selama 48 jam (384 sumur × 7 *plate*).
- **Resolusi (heiDATA):** objektif 100× minyak; bila NA ≈ 1,4 (contoh di Bab II, NA asli tidak disebut) dan emisi ≈ 600 nm, d ≈ 0,26 µm
  → piksel 0,133 µm ≈ d/2, **memenuhi Nyquist**. Kapsid HIV (~0,1 µm) < d → tampak sebagai bercak PSF; jumlah titik = batas bawah jumlah
  kapsid. *Spinning disk* = banyak lubang jarum berputar → menolak cahaya di luar fokus seperti konfokal tetapi lebih cepat; irisan
  0,2 µm lalu MIP.
- **TDI-CCD (Essig):** sel bergerak dalam aliran; muatan di CCD digeser sinkron dengan kecepatan sel, sehingga sinyal terkumpul lebih
  lama **tanpa kabur gerak**. *Brightfield* tanpa pewarna → kontras dari serapan dan beda indeks bias (sel mati: membran rusak,
  struktur internal berubah → tekstur/gradien berbeda).
- **Derau & efek *batch*:** intensitas bergantung daya laser/LED, eksposur, dan efisiensi deteksi → antar-percobaan berbeda → alasan
  validasi per percobaan/*plate* dan alasan fitur intensitas Lamin B1 bocor (0,73 → 0,45).

### 3c. Yang masih perlu dirujuk sebelum masuk naskah
- Spesifikasi Cytek (TDI-CCD, NA 0,9, 0,3 µm/piksel) → tambahkan sebagai pustaka web (situs pabrikan), atau cukup "60×" sesuai paper.
- Jenis kamera & NA heiDATA tidak disebut di paper → **jangan disebut**; tulis "objektif 100× imersi minyak".
- Metadata ND2 Illinois = data primer dari dataset [@lu2022dataset] → boleh dikutip sebagai "metadata berkas citra".

## 4. Keputusan rekayasa — contoh isi tabel (WO-20)
| Keputusan | Alternatif | Pertimbangan | Bukti |
|---|---|---|---|
| Algoritma Model C | regresi logistik / SVM / *random forest* | RF *balanced accuracy* 0,776 vs logreg 0,736, tetapi waktu 1.466 s vs 146 s (±10×) | `model_C/metrics.json` |
| Uji permutasi Model C | RF ×100 | logreg dipakai: 100 pengulangan RF terlalu lama | Bab III.2.6 |
| ML klasik, bukan *deep learning* | CNN | data berlabel kecil (Model B 100 sel), fitur dapat ditafsirkan fisis, tanpa GPU | Bab I.3, arahan B3–B4 |
| Pembagian data per kelompok | acak per sel | mencegah efek *batch* (Lamin B1 0,73 → 0,45) | Bab IV |
| Colab + Drive | laptop | data Essig puluhan GB per percobaan | Bab III.1.1 |

## 5. Yang dibawa
- Bahan ini + `LATIHAN.md` (latihan lisan); **PDF draf skripsi 1 Des 2026** (107 hlm) dengan revisi B8 (peta §0a).
- **Slide B9** (13 hlm, gaya UGM): `slides/Bimbingan9_Skripsi_Rahul.pdf` (245 KB, juga untuk unggahan SIMASTER), sumber `slides/project/`,
  disusun dengan `scripts/build_slides.py`; Drive `bimbingan/B9 - 2026-12-04/`.

## 6. Isian SIMASTER (draf, diisi setelah bimbingan)
> Draf 4 Des 2026 (sebelum bimbingan). Bagian `[...]` WAJIB disesuaikan dengan yang benar-benar dikatakan pembimbing; hapus kalimat
> yang tidak terjadi. Setelah ada rekaman, versi final dipindah ke `HASIL.md` §7.

| Kolom form | Isi |
|---|---|
| Dosen Pembimbing | Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM |
| Tanggal | [3 / 4] Desember 2026 |
| Topik Bimbingan | Penjelasan alur latih, validasi, dan uji, pemilihan metrik berdasarkan false positive dan false negative, rantai pembentukan citra, serta hasil klasifikasi dengan pemilihan model di tahap validasi |
| Dokumen | `docs/bimbingan/B9_2026-12-04/slides/Bimbingan9_Skripsi_Rahul.pdf` (245 KB, ≤ 2 MB) |

**Catatan Bimbingan** (teks polos, satu paragraf):
```
Mahasiswa memaparkan tindak lanjut bimbingan sebelumnya. Pertama, alur latih, validasi, dan uji dijelaskan sesuai yang diterapkan: data uji adalah satu percobaan, donor, atau plate yang tidak dipakai melatih (leave-one-group-out), data latih dipakai untuk menaksir parameter model, dan data validasi diambil dari data latih melalui validasi silang tiga lipatan untuk memilih hiperparameter dan algoritma, sehingga data uji hanya dipakai sekali di akhir. Setelah pemilihan algoritma dipindahkan ke tahap validasi, balanced accuracy menjadi 0,898 untuk model hidup dan mati, 0,820 untuk model terinfeksi dan tidak terinfeksi, dan 0,773 untuk model aktif, laten, dan ditekan, dengan ROC AUC ketiganya di atas 0,80. Kedua, metrik dipilih berdasarkan kesalahan yang paling merugikan: pada model hidup dan mati serta model terinfeksi, false negative lebih merugikan sehingga sensitivitas dan spesifisitas per kelas dijadikan metrik utama dan dirangkum dengan balanced accuracy. Ketiga, mahasiswa menjelaskan rantai pembentukan citra setiap dataset dari objek, optik, sensor, digitalisasi, hingga fitur, serta tabel keputusan rekayasa dalam naskah. [Tanggapan pembimbing: ...]. Tindak lanjut: [revisi naskah sesuai masukan pembimbing], melengkapi draf skripsi untuk pengumpulan 9 Desember, dan bimbingan berikutnya pada [tanggal].
```
