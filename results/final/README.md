# Hasil final machine learning (tiga model bertingkat)

Dibuat otomatis oleh `src/final/report.py` dari `results/final/model_*/metrics.json`. Semua angka berasal dari data uji
kelompok yang tidak dipakai melatih (skema utama tiap model). Rincian, gambar, dan protokol: README tiap model.

| Model | Kelas | Data (sel) | Skema uji | Model terbaik | Balanced accuracy [CI 95%] | MCC [CI 95%] | ROC AUC [CI 95%] | Uji permutasi p | Run |
|---|---|---|---|---|---|---|---|---|---|
| A | hidup / mati | 2173 | per_percobaan (4 lipatan) | svm | 0,900 [0,89–0,91] | 0,808 [0,78–0,83] | 0,955 [0,94–0,96] | 0.0099 | `20261130-0727-05a877f` |
| B | tidak_terinfeksi / terinfeksi | 100 | per_percobaan (2 lipatan) | rf | 0,869 [0,81–0,92] | 0,723 [0,61–0,83] | 0,838 [0,76–0,90] | 0.005 | `20261130-0727-05a877f` |
| C | laten / aktif / ditekan | 32253 | per_plate (7 lipatan) | rf | 0,776 [0,77–0,78] | 0,630 [0,62–0,64] | 0,910 [0,91–0,91] | 0.0099 | `20261130-0727-05a877f` |

Keluaran akhir kerangka bertingkat: mati, tidak terinfeksi, aktif, laten, ditekan (Gambar III.2). Tiap model dilatih
dan diuji pada datasetnya sendiri; rantai utuh tidak dapat diuji karena tidak ada dataset yang memuat semua label.
