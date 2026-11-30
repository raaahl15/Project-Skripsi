# Model A: hidup vs mati (Essig, brightfield)

Run `20261130-0059-d6d0b24` · commit `d6d0b24` · Python 3.13.18 · scikit-learn 1.9.1 · 11.0 menit

Config: `configs/final/model_A.yaml`. Dibuat otomatis oleh `src/final/run.py`; angka di tabel ini boleh dikutip di naskah.

## Data
- Jumlah sel: **2173** · per kelas: hidup 1282, mati 891
- Rincian: `{"exp1": {"rows": 5826, "expert_live": 354, "expert_dead": 348, "stain_threshold_log1p": 3.03, "stain_vs_expert_auc": 0.994, "stain_vs_expert_kappa": 0.92, "label_source": "ahli", "n_used": 702, "n_dead_used": 348}, "exp2": {"rows": 3996, "expert_live": 137, "expert_dead": 79, "stain_threshold_log1p": 2.84, "stain_vs_expert_auc": 1.0, "stain_vs_expert_kappa": 1.0, "label_source": "ahli", "n_used": 216, "n_dead_used": 79}, "exp3": {"rows": 10949, "expert_live": 518, "expert_dead": 305, "stain_threshold_log1p": 2.151, "stain_vs_expert_auc": 0.994, "stain_vs_expert_kappa": 0.974, "label_source": `

## Hasil utama: brightfield · per_percobaan
Gabungan semua lipatan uji (kelompok yang tidak dipakai melatih); kurung siku = selang kepercayaan 95% *bootstrap*.

| Model | Balanced accuracy | MCC | ROC AUC | Sensitivitas | Spesifisitas |
|---|---|---|---|---|---|
| logreg | 0,895 [0,88–0,91] | 0,794 [0,77–0,82] | 0,942 [0,93–0,95] | 0,862 | 0,927 |
| rf | 0,900 [0,89–0,91] | 0,804 [0,78–0,83] | 0,957 [0,95–0,97] | 0,866 | 0,933 |
| svm (terbaik) | 0,900 [0,89–0,91] | 0,808 [0,78–0,83] | 0,955 [0,94–0,96] | 0,855 | 0,944 |

Per kelas (svm): hidup: sensitivitas 0,944, spesifisitas 0,855; mati: sensitivitas 0,855, spesifisitas 0,944

**Uji permutasi label** (svm, 100 kali, label diacak di dalam kelompok): balanced accuracy teramati 0,898, rata-rata nol 0,502, **p = 0.0099**.

## Semua skema dan set fitur
| Set fitur | Skema | Lipatan | Model | bAcc gabungan | MCC | ROC AUC | bAcc per lipatan (rerata ± sd) |
|---|---|---|---|---|---|---|---|
| brightfield | per_percobaan | 4 | logreg | 0,895 | 0,794 | 0,942 | 0,907 ± 0,047 |
| brightfield | per_percobaan | 4 | rf | 0,900 | 0,804 | 0,957 | 0,910 ± 0,034 |
| brightfield | per_percobaan | 4 | svm | 0,900 | 0,808 | 0,955 | 0,906 ± 0,046 |
| brightfield | per_donor | 8 | logreg | 0,892 | 0,790 | 0,942 | 0,891 ± 0,037 |
| brightfield | per_donor | 8 | rf | 0,906 | 0,820 | 0,961 | 0,905 ± 0,026 |
| brightfield | per_donor | 8 | svm | 0,896 | 0,805 | 0,951 | 0,894 ± 0,037 |
| brightfield | kfold5_per_sel | 5 | logreg | 0,899 | 0,807 | 0,950 | 0,899 ± 0,015 |
| brightfield | kfold5_per_sel | 5 | rf | 0,910 | 0,827 | 0,964 | 0,910 ± 0,018 |
| brightfield | kfold5_per_sel | 5 | svm | 0,907 | 0,825 | 0,962 | 0,906 ± 0,015 |

Selisih antara skema per kelompok dan *k-fold* per sel menunjukkan besar kebocoran efek *batch*.

## Berkas
- `confusion_matrix.png`, `roc.png`, `importance.png` / `importance.csv`
- `summary.csv` (semua baris), `metrics.json` (lengkap, termasuk per lipatan), `oof_predictions_best.csv`, `log.txt`

## Catatan protokol
- Label per percobaan: label ahli (h5 'label') bila tiap kelas >= 50 sel, selain itu label pewarna Live-Dead (ambang Otsu).
- Sel berlabel ahli semuanya dipakai; sel tanpa label diambil acak 400 per donor x kondisi (seed 42).
- Lapisan dalam: GridSearchCV (skor balanced accuracy), berkelompok bila data latih memuat ≥ 3 kelompok.
- Prediksi kelas = argmax peluang; SVM dilatih ulang dengan `probability=True` setelah pencarian parameter.
- Seed 42.
