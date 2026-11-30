# Model C: laten vs aktif vs ditekan (Illinois, 7 plate)

Run `20261130-0727-05a877f` · commit `05a877f` · Python 3.13.18 · scikit-learn 1.9.1 · 61.5 menit

Config: `configs/final/model_C.yaml`. Dibuat otomatis oleh `src/final/run.py`; angka di tabel ini boleh dikutip di naskah.

## Data
- Jumlah sel: **32253** · per kelas: laten 14885, aktif 9610, ditekan 7758
- Rincian: `{"per_plate_condition": {"DiversitySet3Plate1/Alp": 675, "DiversitySet3Plate1/TNF": 1196, "DiversitySet3Plate1/untreated": 2199, "DiversitySet3Plate1_Repeat/Alp": 1154, "DiversitySet3Plate1_Repeat/TNF": 1784, "DiversitySet3Plate1_Repeat/untreated": 2143, "DiversitySet3Plate2/Alp": 626, "DiversitySet3Plate2/TNF": 794, "DiversitySet3Plate2/untreated": 1759, "DiversitySet3Plate3/Alp": 1780, "DiversitySet3Plate3/TNF": 1861, "DiversitySet3Plate3/untreated": 2330, "DiversitySet3Plate4/Alp": 956, "DiversitySet3Plate4/TNF": 1469, "DiversitySet3Plate4/untreated": 2162, "DiversitySet3Plate5/Alp": 1205, `

## Hasil utama: lintasan_gfp · per_plate
Gabungan semua lipatan uji (kelompok yang tidak dipakai melatih); kurung siku = selang kepercayaan 95% *bootstrap*.

| Model | Balanced accuracy | MCC | ROC AUC |
|---|---|---|---|
| logreg | 0,736 [0,73–0,74] | 0,553 [0,55–0,56] | 0,879 [0,88–0,88] |
| rf (terbaik) | 0,776 [0,77–0,78] | 0,630 [0,62–0,64] | 0,910 [0,91–0,91] |
| svm | 0,765 [0,76–0,77] | 0,624 [0,62–0,63] | 0,903 [0,90–0,91] |

Per kelas (rf): laten: sensitivitas 0,695, spesifisitas 0,820; aktif: sensitivitas 0,789, spesifisitas 0,855; ditekan: sensitivitas 0,845, spesifisitas 0,944

**Uji permutasi label** (logreg, 100 kali, label diacak di dalam kelompok): balanced accuracy teramati 0,736, rata-rata nol 0,321, **p = 0.0099**.

## Semua skema dan set fitur
| Set fitur | Skema | Lipatan | Model | bAcc gabungan | MCC | ROC AUC | bAcc per lipatan (rerata ± sd) |
|---|---|---|---|---|---|---|---|
| lintasan_gfp | per_plate | 7 | logreg | 0,736 | 0,553 | 0,879 | 0,732 ± 0,023 |
| lintasan_gfp | per_plate | 7 | rf | 0,776 | 0,630 | 0,910 | 0,775 ± 0,022 |
| lintasan_gfp | per_plate | 7 | svm | 0,765 | 0,624 | 0,903 | 0,764 ± 0,017 |
| lintasan_gfp | kfold5_per_sel | 5 | logreg | 0,743 | 0,565 | 0,884 | 0,743 ± 0,004 |
| lintasan_gfp | kfold5_per_sel | 5 | rf | 0,793 | 0,657 | 0,923 | 0,793 ± 0,003 |
| lintasan_gfp | kfold5_per_sel | 5 | svm | 0,781 | 0,649 | 0,915 | 0,781 ± 0,005 |

Selisih antara skema per kelompok dan *k-fold* per sel menunjukkan besar kebocoran efek *batch*.

## Berkas
- `confusion_matrix.png`, `roc.png`, `importance.png` / `importance.csv`
- `summary.csv` (semua baris), `metrics.json` (lengkap, termasuk per lipatan), `oof_predictions_best.csv`, `log.txt`

## Catatan protokol
- Semua sel sumur kontrol dari ke-7 plate (pilot B8 dibatasi 20 sel per sumur).
- Lintasan intensitas berasal dari analisis citra penulis (NIS Elements); ekstraksi sendiri dari citra mentah sumur demo K16 (DiversitySet3 Plate2, 404 lintasan) cocok dengan rata-rata sumur penulis (r = 0,985, results/pilot-illinois/demo).
- Fitur N_* (lintasan noise penulis) tidak dipakai karena membawa rata-rata sumur (kebocoran).
- SVM dilatih pada subsampel 6.000 sel per lipatan; uji permutasi memakai regresi logistik.
- Lapisan dalam: GridSearchCV (skor balanced accuracy), berkelompok bila data latih memuat ≥ 3 kelompok.
- Prediksi kelas = argmax peluang; SVM dilatih ulang dengan `probability=True` setelah pencarian parameter.
- Seed 42.
