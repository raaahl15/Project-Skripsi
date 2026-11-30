# Indeks folder hasil (`results/`)
Diperbarui 30 Nov 2026. Angka di naskah hanya boleh berasal dari folder bertanda **naskah** (aturan 6 AGENTS.md); peta lengkap
angka Bab IV → berkas ada di Lampiran B (Tabel B.2) naskah.

| Folder | Peran | Dipakai di naskah | Asal |
|---|---|---|---|
| `final/` | **Hasil ML final** tiga model (metrik, CI, permutasi, gambar, prediksi lipatan uji) | **naskah** (Bab IV–V, Intisari) | Colab, `src/final/`, `configs/final/` |
| `b6/` | Uji pendahuluan B6: normalisasi kapsid, aturan ≥ 1 titik, uji ketahanan, ukuran efek & galeri Essig | **naskah** (Bab IV) | `src/b6_*.py` |
| `b8/` | Uji pendahuluan B8: Model C 8.259 sel, model gabungan & penebakan asal dataset | **naskah** (Bab III–IV) | `src/b8_gabung_vs_terpisah.py` |
| `pilot-illinois/` | Pilot Illinois; `demo/` = ekstraksi sendiri sumur demo K16 (r = 0,985) | **naskah** (`demo/`) | `src/pilot_illinois.py`, `src/illinois_*_demo.py` |
| `skenario-b7/` | Skenario B7; `illinois-own/` = analisis 4 sumur kontrol Plate2 (1.185 sel) | **naskah** (`illinois-own/`) | `src/illinois_own_analysis.py` |
| `illinois-own/` | Fitur per sel hasil ekstraksi sendiri 4 sumur kontrol Plate2 (masukan `skenario-b7/illinois-own/`) | tidak langsung | `src/illinois_zip_parts.py` |
| `b7/` | Gambar skema pembagian per sel vs berkelompok (bahan B7) | tidak | `src/b7_figures.py` |
| `essig-exps/` | Fitur & validasi lintas percobaan Essig exp2 (sebelum run final) | tidak | `src/essig_cross_exp.py` |
| `wo14-kfold/`, `wo15-metrics/` | Bahan WO-14 (k-fold) dan WO-15 (metrik) | tidak | `src/wo14_*.py`, `src/wo15_*.py` |
| `pilot-heidata/`, `pilot-essig/` | Pilot awal heiDATA dan Essig (sebelum perbaikan kanal kapsid 7 Nov) | tidak (riwayat) | `src/pilot_*.py` |
| `eksplorasi-heidata/`, `eksplorasi-essig/` | Eksplorasi metadata awal | tidak (riwayat) | `notebooks/_arsip/` |
| `colab-runs/`, `pilot-luo/` | Run Colab pilot 3–4 Nov dan pilot CyTOF Luo (dataset ditinggalkan) | tidak (riwayat) | `src/_arsip/` |

Folder riwayat tidak dipindah karena dirujuk dokumen bimbingan dan Work Order lama.
