# Model B: tidak terinfeksi vs terinfeksi (heiDATA)

Run `20261201-0836-a147350` · commit `a147350` · Python 3.13.18 · scikit-learn 1.9.1 · 5.8 menit

Config: `configs/final/model_B.yaml`. Dibuat otomatis oleh `src/final/run.py`; angka di tabel ini boleh dikutip di naskah.

## Data
- Jumlah sel: **100** · per kelas: tidak_terinfeksi 39, terinfeksi 61
- Rincian: `{"per_figure_condition": {"1G/+Vpx": 7, "1G/-Vpx": 14, "1G/Mock": 11, "S3B/+Vpx": 20, "S3B/-Vpx": 20, "S3B/Mock": 28}}`

## Hasil utama: kapsid · per_percobaan
Gabungan semua lipatan uji (kelompok yang tidak dipakai melatih); kurung siku = selang kepercayaan 95% *bootstrap*.

| Model | Balanced accuracy | MCC | ROC AUC | Sensitivitas | Spesifisitas |
|---|---|---|---|---|---|
| logreg | 0,820 [0,76–0,88] | 0,639 [0,53–0,75] | 0,819 [0,74–0,89] | 0,639 | 1,000 |
| rf | 0,869 [0,81–0,92] | 0,723 [0,61–0,83] | 0,838 [0,76–0,90] | 0,738 | 1,000 |
| svm | 0,828 [0,77–0,88] | 0,653 [0,54–0,75] | 0,819 [0,74–0,89] | 0,656 | 1,000 |
| pilih (terbaik) | 0,820 [0,76–0,88] | 0,639 [0,53–0,75] | 0,828 [0,75–0,90] | 0,639 | 1,000 |

**pilih** = algoritma dipilih di setiap lipatan luar berdasarkan skor validasi lapisan dalam (bukan data uji); terpilih per lipatan: rf, logreg (jumlah: logreg 1, rf 1). Baris lain = tiap algoritma sebagai pembanding.

Per kelas (pilih): tidak_terinfeksi: sensitivitas 1,000, spesifisitas 0,639; terinfeksi: sensitivitas 0,639, spesifisitas 1,000

**Uji permutasi label** (logreg, 200 kali, label diacak di dalam kelompok): balanced accuracy teramati 0,787, rata-rata nol 0,499, **p = 0.005**.

## Semua skema dan set fitur
| Set fitur | Skema | Lipatan | Model | bAcc gabungan | MCC | ROC AUC | bAcc per lipatan (rerata ± sd) |
|---|---|---|---|---|---|---|---|
| kapsid | per_percobaan | 2 | logreg | 0,820 | 0,639 | 0,819 | 0,863 ± 0,194 |
| kapsid | per_percobaan | 2 | rf | 0,869 | 0,723 | 0,838 | 0,900 ± 0,141 |
| kapsid | per_percobaan | 2 | svm | 0,828 | 0,653 | 0,819 | 0,869 ± 0,186 |
| kapsid | per_percobaan | 2 | pilih | 0,820 | 0,639 | 0,828 | 0,863 ± 0,194 |
| kapsid | kfold5_per_sel | 5 | logreg | 0,869 | 0,723 | 0,843 | 0,868 ± 0,070 |
| kapsid | kfold5_per_sel | 5 | rf | 0,877 | 0,738 | 0,843 | 0,876 ± 0,079 |
| kapsid | kfold5_per_sel | 5 | svm | 0,869 | 0,723 | 0,843 | 0,868 ± 0,070 |
| kapsid | kfold5_per_sel | 5 | pilih | 0,869 | 0,723 | 0,843 | 0,868 ± 0,070 |
| kapsid_lamin | per_percobaan | 2 | logreg | 0,489 | -0,024 | 0,567 | 0,576 ± 0,266 |
| kapsid_lamin | per_percobaan | 2 | rf | 0,658 | 0,331 | 0,706 | 0,604 ± 0,146 |
| kapsid_lamin | per_percobaan | 2 | svm | 0,459 | -0,183 | 0,534 | 0,469 ± 0,044 |
| kapsid_lamin | per_percobaan | 2 | pilih | 0,522 | 0,050 | 0,562 | 0,601 ± 0,231 |
| kapsid_lamin | kfold5_per_sel | 5 | logreg | 0,909 | 0,802 | 0,952 | 0,907 ± 0,048 |
| kapsid_lamin | kfold5_per_sel | 5 | rf | 0,904 | 0,796 | 0,949 | 0,902 ± 0,055 |
| kapsid_lamin | kfold5_per_sel | 5 | svm | 0,828 | 0,649 | 0,905 | 0,824 ± 0,049 |
| kapsid_lamin | kfold5_per_sel | 5 | pilih | 0,904 | 0,796 | 0,949 | 0,902 ± 0,055 |
| lamin | per_percobaan | 2 | logreg | 0,352 | -0,375 | 0,230 | 0,359 ± 0,031 |
| lamin | per_percobaan | 2 | rf | 0,451 | -0,202 | 0,390 | 0,446 ± 0,024 |
| lamin | per_percobaan | 2 | svm | 0,443 | -0,219 | 0,241 | 0,456 ± 0,062 |
| lamin | per_percobaan | 2 | pilih | 0,418 | -0,267 | 0,282 | 0,421 ± 0,011 |
| lamin | kfold5_per_sel | 5 | logreg | 0,541 | 0,080 | 0,610 | 0,540 ± 0,058 |
| lamin | kfold5_per_sel | 5 | rf | 0,732 | 0,455 | 0,784 | 0,728 ± 0,120 |
| lamin | kfold5_per_sel | 5 | svm | 0,714 | 0,430 | 0,790 | 0,713 ± 0,107 |
| lamin | kfold5_per_sel | 5 | pilih | 0,731 | 0,459 | 0,785 | 0,729 ± 0,075 |

Selisih antara skema per kelompok dan *k-fold* per sel menunjukkan besar kebocoran efek *batch*.

## Berkas
- `confusion_matrix.png`, `roc.png`, `importance.png` / `importance.csv`
- `summary.csv` (semua baris), `metrics.json` (lengkap, termasuk per lipatan), `oof_predictions_best.csv`, `log.txt`

## Catatan protokol
- Label = kondisi paparan (terpapar HIV-1 vs Mock), bukan konfirmasi infeksi per sel; S3B +EFV tetap kelas terpapar (WO-18 §5).
- Hanya 2 percobaan berisi Mock dan kanal kapsid, sehingga lapisan dalam memakai StratifiedKFold(3) di dalam satu percobaan latih.
- Lapisan dalam: GridSearchCV (skor balanced accuracy), berkelompok bila data latih memuat ≥ 3 kelompok.
- Pemilihan algoritma: validasi (validasi = skor validasi lapisan dalam per lipatan; bila sama, dipilih model yang lebih sederhana: regresi logistik, SVM, random forest).
- Uji permutasi dan model akhir memakai algoritma yang paling sering terpilih dengan hiperparameter yang paling sering terpilih.
- Prediksi kelas = argmax peluang; SVM dilatih ulang dengan `probability=True` setelah pencarian parameter.
- Seed 42.
