# Hasil final machine learning (tiga model bertingkat)

Dibuat otomatis oleh `src/final/report.py` dari `results/final/model_*/metrics.json`. Semua angka berasal dari data uji
kelompok yang tidak dipakai melatih (skema utama tiap model). Rincian, gambar, dan protokol: README tiap model.
Sejak 1 Des 2026 algoritma dipilih di setiap lipatan dari skor validasi lapisan dalam, bukan dari data uji.

| Model | Kelas | Data (sel) | Skema uji | Algoritma | Balanced accuracy [CI 95%] | MCC [CI 95%] | ROC AUC [CI 95%] | Uji permutasi p | Run |
|---|---|---|---|---|---|---|---|---|---|
| A | hidup / mati | 2173 | per_percobaan (4 lipatan) | dipilih di validasi: svm 2/4, rf 2/4 | 0,898 [0,88–0,91] | 0,800 [0,77–0,83] | 0,955 [0,95–0,96] | 0.0099 | `20261201-0836-a147350` |
| B | tidak_terinfeksi / terinfeksi | 100 | per_percobaan (2 lipatan) | dipilih di validasi: logreg 1/2, rf 1/2 | 0,820 [0,76–0,88] | 0,639 [0,53–0,75] | 0,828 [0,75–0,90] | 0.005 | `20261201-0836-a147350` |
| C | laten / aktif / ditekan | 32253 | per_plate (7 lipatan) | dipilih di validasi: rf 6/7, svm 1/7 | 0,773 [0,77–0,78] | 0,627 [0,62–0,63] | 0,907 [0,91–0,91] | 0.0099 | `20261201-0836-a147350` |

Keluaran akhir kerangka bertingkat: mati, tidak terinfeksi, aktif, laten, ditekan (Gambar III.2). Tiap model dilatih
dan diuji pada datasetnya sendiri; rantai utuh tidak dapat diuji karena tidak ada dataset yang memuat semua label.
