# Bahan Bimbingan 9 — Kamis 3 / Jumat 4 Des 2026
Mahasiswa: **Rahul Ghulam Hidayatulloh** (23/519760/TK/57266) · Pembimbing: **Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM**

> Disusun 1 Des 2026 (Claude Code, wajib ditinjau dan dikuasai mahasiswa). Tanggal: Kamis 3 atau Jumat 4 Des (belum pasti).
> Setelah tanggal pasti: ganti nama folder menjadi `B9_<YYYY-MM-DD>` dan folder Drive menjadi `B9 - <YYYY-MM-DD>`.
> Fokus: **menjawab lancar tiga hal yang belum diterima di B8** (validasi, metrik dari FP/FN, pembentukan citra). Latihan: `LATIHAN.md`.
> Angka dari `results/final/model_*/metrics.json` (run `20261130-0727-05a877f`).

| Kolom | Isi |
|---|---|
| Bimbingan ke- | 9 |
| Tanggal | [Kamis 3 / Jumat 4 Des 2026] |
| Tercatat di SIMASTER | [ ] |

## 0. Keputusan yang diminta (urut prioritas)
| # | Pertanyaan | Usulan mahasiswa | Dasar |
|---|---|---|---|
| 1 | **Metrik utama dari FP/FN**: sensitivitas & spesifisitas per kelas (langsung mengukur FN dan FP), dirangkum *balanced accuracy*; ROC AUC pendukung | Ya; kelas paling kritis per model di §2 | B8 §2e, WO-15 |
| 2 | **Pemilihan algoritma lewat validasi, bukan data uji.** Saat ini "model terbaik" dipilih dari MCC pada lipatan uji (Bab III.2.6) | Algoritma ikut dipilih di **lapisan dalam (validasi)**, lalu run Colab diulang; ketiga algoritma tetap dilaporkan sebagai pembanding | Definisi validasi pembimbing B8 §2d |
| 3 | **Rantai pembentukan citra** (Gambar baru Bab II/III) sudah cukup sebagai sisi Teknik Fisika? | Ya (§3) | WO-19 |
| 4 | **Tabel keputusan rekayasa** (akurasi–waktu–biaya) di Bab III | Ya (contoh §4) | WO-20 |
| 5 | Yang belum terekam di B8: kerangka 3 model, judul + surat ganti judul, Intisari | Mohon konfirmasi | Bahan B8 §0 |
| 6 | **Jadwal B10–B12** (perlu 12 catatan SIMASTER dinilai sebelum 9 Des) | Usulan: Senin 7, Selasa 8, Rabu 9 Des pagi | Jadwal resmi DTNTF |

## 1. Laporan Work Order dari Bimbingan 8
| WO | Tugas | Status | Ringkasan |
|---|---|---|---|
| WO-15 | Latih/validasi/uji & metrik "di luar kepala" | 🔄 | Jawaban baru: validasi = metode (validasi silang bersarang per kelompok); metrik dipilih dari FP/FN (§2, LATIHAN A–B) |
| WO-19 | Rantai pembentukan citra | 🔄 | Kerangka §3; naskah Bab II (sensor) menyusul |
| WO-20 | Alasan keputusan rekayasa | 🔄 | Kerangka tabel §4; data waktu dari `metrics.json` |

## 2. Metrik dari sudut FP/FN (data uji, model terbaik saat ini)
| Model | Kelas positif | FN (terlewat) | FP (salah tuduh) | Mana lebih mahal | Hasil |
|---|---|---|---|---|---|
| A hidup/mati | mati | sel mati dianggap hidup → ikut diteruskan ke Model B/C dan mencemari analisis infeksi | sel hidup dibuang → data berkurang | **FN** | sensitivitas mati 0,855 (129 dari 891 terlewat); spesifisitas 0,944 (72 dari 1.282 hidup dibuang) |
| B terinfeksi/tidak | terinfeksi | sel terinfeksi dianggap sehat → tidak diteruskan ke Model C | sel sehat dianggap terinfeksi → masuk Model C | **FN** | spesifisitas 1,000 (0 FP dari 39 Mock); sensitivitas 0,738 (16 dari 61 terlewat; label = paparan, sebagian sel terpapar memang tanpa kapsid di inti) |
| C aktif/laten/ditekan | per kelas | sel **laten** (reservoir) salah dikira aktif/ditekan | kelas lain dikira laten | **FN laten** | sensitivitas laten 0,695 (terendah; 3.199 → aktif, 1.341 → ditekan), aktif 0,789, ditekan 0,845 |

Mengapa bukan akurasi: kelas timpang. Contoh Model C: model yang selalu menjawab "laten" mendapat akurasi 14.885/32.253 = 0,46
tetapi *balanced accuracy* 0,33 (setara tebak acak 3 kelas). *Balanced accuracy* = rata-rata sensitivitas tiap kelas, jadi FN setiap
kelas dihitung setara walau ukurannya berbeda. ROC AUC tidak bergantung ambang, sehingga ambang dapat digeser untuk menurunkan FN.

## 3. Rantai pembentukan citra (draf, untuk WO-19)
Objek (sel + penanda) → interaksi cahaya (*brightfield*: penyerapan & beda indeks bias; fluoresensi: eksitasi → emisi) → optik
(objektif, NA → PSF, batas Rayleigh) → filter → **sensor** (foton → muatan listrik; derau tembak & baca; saturasi) → digitalisasi
(ADC, 16 bit di heiDATA) → rekonstruksi/pengolahan (*z-stack* → MIP; pelacakan sel *time-lapse*) → citra → segmentasi → **fitur
fisis** → model ML.

| Dataset | Alat | Sumber kontras | Data akuisisi (Bab III.1) |
|---|---|---|---|
| Essig | *Imaging flow cytometry* ImageStreamX Mk II, 60× [cek ke paper] | *Brightfield* (serap + fase) | sel per berkas HDF5, multikanal |
| heiDATA | Mikroskop konfokal fluoresensi | Fluoresensi Lamin B1, kapsid CA | *z-stack* 16 bit, 512×512, 0,133 µm/piksel |
| Illinois | Mikroskop *widefield* fluoresensi *time-lapse* | GFP reporter | tiap 15 menit, 0,646 µm/piksel |

Jenis detektor tiap alat (kamera CCD/sCMOS, PMT konfokal) **belum diverifikasi** dari paper sumber → diisi setelah dicek (aturan 7).

## 4. Keputusan rekayasa — contoh isi tabel (WO-20)
| Keputusan | Alternatif | Pertimbangan | Bukti |
|---|---|---|---|
| Algoritma Model C | regresi logistik / SVM / *random forest* | RF *balanced accuracy* 0,776 vs logreg 0,736, tetapi waktu 1.466 s vs 146 s (±10×) | `model_C/metrics.json` |
| Uji permutasi Model C | RF ×100 | logreg dipakai: 100 pengulangan RF terlalu lama | Bab III.2.6 |
| ML klasik, bukan *deep learning* | CNN | data berlabel kecil (Model B 100 sel), fitur dapat ditafsirkan fisis, tanpa GPU | Bab I.3, arahan B3–B4 |
| Pembagian data per kelompok | acak per sel | mencegah efek *batch* (Lamin B1 0,73 → 0,45) | Bab IV |
| Colab + Drive | laptop | data Essig puluhan GB per percobaan | Bab III.1.1 |

## 5. Yang dibawa
- Bahan ini + `LATIHAN.md` (latihan lisan); PDF draf skripsi terbaru bila revisi WO-19/WO-20 sudah masuk.

## 6. Isian SIMASTER (draf, diisi setelah bimbingan)
[ISI setelah bimbingan: ringkasan satu paragraf dari HASIL.md]
