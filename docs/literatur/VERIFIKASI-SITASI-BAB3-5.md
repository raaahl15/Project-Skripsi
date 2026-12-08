# Verifikasi Sitasi Bab III–V (Pelaksanaan, Hasil, Kesimpulan, Lampiran)

Diperiksa Kai, 8 Des 2026, terhadap `thesis/bab3-pelaksanaan-penelitian.tex`, `bab4-hasil-pembahasan.tex`, `bab5-kesimpulan-saran.tex`, `lampiran-a.tex`, dan `lampiran-b.tex` (versi 8 Des).

**Cara pemeriksaan** sama dengan Bab I dan II: metadata dicocokkan ke Crossref atau laman resmi, isi dicocokkan ke PDF (hlm = halaman PDF), abstrak, atau laman resmi. Khusus angka hasil penelitian sendiri, isi naskah dicocokkan ke berkas hasil di `results/`.

**Status:** ✅ didukung sumber · 📘 isi baku makalah asal metode atau buku ajar · 📖 perlu dibaca · ⚠️ perlu diubah.

## A. Ringkasan

| | Jumlah |
|---|---|
| Kunci dipakai di Bab III | 17 (16 lama + 1 baru) |
| Kunci dipakai di Bab IV | 1 (`razooky2015latency`) |
| Kunci dipakai di Bab V | 0 |
| Kunci dipakai di Lampiran A | 0 |
| Kunci dipakai di Lampiran B | 3 (ketiga dataset) |
| **Total unik Bab III–V + lampiran** | **18** |
| Baru, belum pernah diverifikasi | 2 (`pedregosa2011sklearn`, `hamamatsu2026flash4`) |

Enam belas kunci lainnya sudah lolos verifikasi di Bab I atau Bab II, tetapi **klaimnya di Bab III–V diperiksa ulang** karena berbeda dari klaim di bab sebelumnya. Hasilnya: **18 ✅/📘, 0 ⚠️**. Seluruhnya kini ada di `refs.bib`.

Setelah bab ini, **`% CEK` di seluruh naskah tinggal 0**.

## B. Kunci baru

| Kunci | Metadata | Klaim di naskah | Bukti | Status |
|---|---|---|---|---|
| `pedregosa2011sklearn` | Pedregosa dkk., *Journal of Machine Learning Research* 12 (2011) 2825–2830. Tanpa DOI | scikit-learn dipakai untuk *machine learning* | PDF resmi JMLR, hlm 1: judul "Scikit-learn: Machine Learning in Python"; kepala halaman "Journal of Machine Learning Research 12 (2011) 2825-2830". Metadata cocok dengan entri bib | ✅ |
| `hamamatsu2026flash4` | Hamamatsu Photonics, laman produk ORCA-Flash4.0 V3 C13440-20CU, diakses 8 Des 2026 | Ukuran piksel sensor kamera Flash4.0 sekitar 6,5 µm | Laman resmi: *cell size* 6,5 µm × 6,5 µm, 2048 × 2048 piksel efektif, luas efektif 13,312 mm × 13,312 mm. Konsisten secara aritmetika: 2048 × 6,5 µm = 13,312 mm | ✅ |

Catatan: makalah Lu dkk. tidak menyebut merek kamera, jadi identitas kamera Flash4.0 berasal dari metadata ND2 dataset, sedangkan ukuran pikselnya dari laman pabrikan. Keduanya sudah dinyatakan di naskah.

## C. Klaim baru pada kunci yang sudah lolos

| Kunci | Klaim di Bab III/IV | Bukti | Status |
|---|---|---|---|
| `vanderwalt2014skimage` | scikit-image untuk segmentasi dan ekstraksi fitur citra | PDF hlm 3: contoh pengambangan, maksimum lokal, deteksi tepi, pelabelan | ✅ |
| `shetab2023scifai` | Dataset Essig: sel T CD4 **memori** donor sehat, ImageStreamX Mark II, perbesaran **60×** | PDF hlm 10: "human memory CD4+ T cells were isolated from peripheral blood mononuclear cells (PBMCs) of nine healthy human donors"; "acquired on an Amnis ImageStreamX Mark II Imaging Flow Cytometer"; "around 55,000 images were collected per sample at 60x magnification" | ✅ |
| `ananth2024spatial` | heiDATA: sel T CD4 primer istirahat, konfokal, kondisi +Vpx/−Vpx/Mock | PDF hlm 4–5: mikrograf konfokal kondisi mock, Vpx, +Vpx; Lamin B1 sebagai penanda selubung inti | ✅ |
| `ananth2024spatial` | Pada percobaan **S3B**, efavirenz dipakai sebagai kontrol negatif transkripsi balik, tetapi selnya tetap kelas terinfeksi karena kapsid tetap masuk inti | PDF hlm 5: "Cells treated with efavirenz (EFV) lacked nuclear EdU signals irrespective of Vpx (Figures 3B and S3B)" dan "a complete block of reverse transcription by EFV did not alter HIV-1 nuclear import (Figure 3C)" | ✅ |
| `lu2021latency` | Dataset Illinois: sel Jurkat sirkuit HIV minimal reporter GFP; perlakuan TNF-α, tanpa perlakuan, alsterpaullone; Alp bukan obat antiretroviral klinis | PDF hlm 3: "Control drugs consist of tumor necrosis factor α [TNF-α, a potent LRA that activates the LTR promoter] as the positive control and alsterpaullone [Alp, a potent inhibitor of HIV through CDK2 inhibition] as the negative control" | ✅ |
| `roberts2017cv` + `kapoor2023leakage` | Pembagian per percobaan/donor/*plate* mencegah efek *batch* menaikkan kinerja | Roberts hlm 2: "non-independence of hold-out data from the training data erroneously makes models appear more reliable than they are"; hlm 3: "group dependence structures". Kapoor: kebocoran data pada penelitian berbasis ML (sudah diverifikasi di Bab I) | ✅ |
| `varma2006bias` | Hiperparameter dipilih hanya dari data latih, dengan lapisan validasi di dalam | PDF hlm 1: "a nested CV procedure, where an inner CV loop is used to perform the tuning of the parameters while an outer CV is used to compute an estimate of the error… The nested CV procedure reduces the bias considerably" | ✅ |
| `efron1993bootstrap` | Selang kepercayaan 95 % dengan *bootstrap* persentil 1.000 kali | Buku ajar, isi baku | 📘 |
| `chicco2020mcc` | Akurasi dan F1 dapat menyesatkan pada kelas timpang; F1 tidak mewakili FN secara langsung | Sudah diverifikasi di Bab II (F1 tidak memperhitungkan TN) | ✅ |
| `breiman2001rf` + `altmann2010permutation` | Kepentingan fitur dengan permutasi pada data uji | Breiman hlm 19: "the values of the mth variable in the out-of-bag examples are randomly permuted…". Altmann hlm 1: judul "Permutation importance: a corrected feature importance measure", nilai-P PIMP | ✅ |
| `cytek2026imagestream` | Sumber informasi instrumen ImageStream | Laman resmi (sudah diverifikasi di Bab II) | ✅ |
| `razooky2015latency` (Bab IV) | Ekspresi gen HIV bersifat stokastik, sehingga sel laten dapat naik ekspresinya secara spontan dan sel yang diberi perlakuan dapat tidak merespons | PDF hlm 2 dan 5 (sudah diverifikasi di Bab II) | ✅ |
| `ananth2024dataset`, `lu2022dataset`, `essig2022dataset` | DOI dataset di Bab III dan Lampiran B | DOI DataCite sudah diverifikasi di Bab I; tertulis sama di Lampiran B: `10.11588/DATA/MUXYRY`, `10.13012/B2IDB-8103861_V1`, `10.5061/dryad.ht76hdrk7` | ✅ |

## D. Komentar `% CEK` di Bab III dan IV yang diselesaikan

| Semula | Hasil |
|---|---|
| Bab III: "sel T CD4 memori" dan ImageStreamX Mark II 60× dicocokkan ke Shetab | Terbukti di Shetab hlm 10 (lihat bagian C). Komentar dihapus |
| Bab III: ukuran piksel 6,5 µm perlu rujukan pabrikan | Ditambahkan `\cite{hamamatsu2026flash4}` dan frasa "menurut spesifikasi pabrikan" |
| Bab IV: cocokkan tafsiran tekstur dengan Gambar 4.3 | **Angka diverifikasi ke berkas hasil sendiri** `results/b6/B_effect_size_bf.csv`: gradien RMS 1,54–1,84, simpangan baku 1,38–1,59, intensitas maksimum 1,27–1,58 (naskah: 1,3–1,8); energi GLCM 1,33–1,44 dan homogenitas 0,90–1,02 (naskah: 0,9–1,4); kontras GLCM −0,69 sampai −0,50 (naskah: −0,5 sampai −0,7). Gambar IV-3 juga diperiksa: sel hidup tampak bulat dengan bagian dalam cukup rata, sel mati berbercak dengan tepi tidak beraturan, sesuai tafsiran "bercak dan tepi berskala lebih besar daripada satu piksel". Komentar dihapus |
| Bab IV (opsional): tambahkan pembanding AUC per fitur dari Lu dkk. | **Tidak dapat dilakukan**: makalah Lu tidak melaporkan AUC sama sekali (penyisiran kata "AUC" pada PDF: 0 kecocokan). Komentar dihapus tanpa menambah pembanding |

## E. Catatan lain

- **`refs-kandidat.bib` sudah ditutup (8 Des 2026).** `main.tex` kini memakai `\bibliography{refs}` saja, dan berkas kandidat berisi dua entri tak terpakai (`ljosa2012bbbc`, `boland2001patterns`) dipindah ke `docs/literatur/arsip/refs-kandidat-arsip.bib` (Drive: `papers/arsip/`). Kompilasi bersih setelahnya: 110 halaman, 65 entri daftar pustaka, tanpa sitasi tak terdefinisi. Pustaka baru sesudah ini langsung masuk `refs.bib`.
- Jumlah pustaka seluruh naskah turun dari 67 ke **65** pada 8 Des (Chandrasekaran 2021 dan Cox 1958 dihapus karena mubazir; lihat `VERIFIKASI-SITASI-BAB2.md` bagian L). Bab III–V tidak terpengaruh.
- Bab V dan Lampiran A tidak memuat sitasi; keduanya merangkum hasil dan definisi fitur yang rumusnya sudah disitasi di Bab II.
