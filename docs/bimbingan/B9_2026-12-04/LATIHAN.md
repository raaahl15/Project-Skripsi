# Latihan Tanya-Jawab B9 (dan ujian)
> Disusun 1 Des 2026 dari pertanyaan pembimbing di B8 yang **belum terjawab dengan benar**. Jawaban = **kerangka**: ucapkan dengan
> kalimat sendiri, tanpa membaca, ±1 menit per jawaban. Angka dari `results/final/model_*/metrics.json`.
> Cara latihan: tutup jawaban → jawab keras-keras → cocokkan → ulangi sampai lancar 3 kali berturut-turut.

## A. Latih, validasi, uji (B8: "validasinya pakai *random forest*" → keliru)
**1. Apa beda latih, validasi, dan uji?**
- **Latih**: data dipakai untuk mencari **parameter** model matematis (mis. bobot regresi logistik, pemisahan pohon *random forest*).
- **Validasi**: data **lain** untuk **memilih model/pengaturan yang paling tepat** (hiperparameter, algoritma) dan mendeteksi
  *overfitting* — skor latih tinggi tetapi skor validasi rendah berarti model menghafal.
- **Uji**: data yang **tidak pernah dipakai** latih maupun validasi, hanya untuk mengukur kinerja akhir sekali.
- Ketiganya **datanya berbeda**.

**2. Validasinya pakai apa?**
"Metodenya **validasi silang bersarang** (*nested cross-validation*), dibagi **per kelompok**." *Random forest*, SVM, dan regresi
logistik adalah **model yang divalidasi**, bukan metode validasinya.
- Lapisan luar: *leave-one-group-out* — satu percobaan/donor/*plate* menjadi data uji, sisanya data latih; diulang sampai semua kelompok
  pernah jadi data uji (A 4 lipatan, B 2, C 7).
- Lapisan dalam: **hanya di data latih**, validasi silang 3 lipatan untuk memilih hiperparameter (pencarian grid, dinilai *balanced
  accuracy*).

**3. Kenapa metode itu bisa dipakai untuk validasi?**
1. Setiap data bergiliran menjadi data validasi, jadi penilaian tidak bergantung pada satu pembagian yang kebetulan.
2. Bersarang → pemilihan pengaturan tidak pernah melihat data uji, jadi nilai uji tidak bias optimistis.
3. Per kelompok → sel dari percobaan yang sama tidak ada di latih dan uji sekaligus, jadi model tidak bisa menang dengan menghafal ciri
   percobaan (efek *batch*). Bukti: fitur Lamin B1 0,73 bila dibagi per sel → 0,45 bila dibagi per percobaan.

**4. Apa itu *overfitting* dan bagaimana kamu mencegahnya?**
Model terlalu menyesuaikan data latih (termasuk deraunya) sehingga gagal pada data baru. Dicegah dengan memilih pengaturan berdasarkan
skor **validasi**, membatasi kerumitan model (mis. kedalaman pohon, parameter C SVM), dan menguji pada kelompok yang tidak dilihat.

**5. Model (algoritma) kamu pilih pakai data apa?**
"Pakai **data validasi**, bukan data uji. Di setiap lipatan luar, ketiga algoritma dicari hiperparameternya di lapisan dalam; algoritma dengan
*balanced accuracy* validasi tertinggi dipilih, lalu baru diuji sekali pada kelompok uji. Kalau skornya sama, dipilih yang lebih sederhana."
Hasilnya: Model A SVM 2 + RF 2 lipatan; Model B RF (uji 1G) + regresi logistik (uji S3B, skor validasi ketiganya sama 0,976); Model C RF 6 + SVM 1.
Sebelumnya (sampai 30 Nov) algoritma dipilih dari data uji; setelah diperbaiki angkanya turun sedikit (A 0,900 → 0,898; B 0,869 → 0,820;
C 0,776 → 0,773). Selisih itu = optimisme kalau memilih pakai data uji — bukti kenapa data uji tidak boleh ikut memilih.

**5a. Kenapa Model B turun paling banyak?** Data latih tiap lipatan sangat kecil (32 sel 1G). Validasi tidak bisa membedakan algoritma
(skor sama), dipilih regresi logistik; ambang yang dipelajari dari 1G (sel terpapar punya banyak titik, median 11–18) terlalu tinggi untuk
S3B (median 2,5–3) → sensitivitas S3B 0,45. ROC AUC ketiga algoritma tetap sama (0,812) — masalahnya letak ambang, bukan urutan skor.

## B. Metrik (B8: "karena nilainya paling tinggi" → ditolak)
**6. Apa itu FP dan FN?** Kelas positif = kondisi yang ingin dideteksi.
- **FN** (negatif palsu): sel yang sebenarnya positif dinyatakan negatif → **terlewat**.
- **FP** (positif palsu): sel yang sebenarnya negatif dinyatakan positif → **salah tuduh**.

**7. Hubungan FP/FN dengan metrik?**
- Sensitivitas = TP/(TP+FN) → turun bila banyak **FN**.
- Spesifisitas = TN/(TN+FP) → turun bila banyak **FP**.
- Presisi = TP/(TP+FP) → dipengaruhi FP dan **proporsi kelas**.
- Akurasi = (TP+TN)/semua → bisa tinggi walau satu kelas terlewat semua bila kelasnya timpang.
- *Balanced accuracy* = rata-rata sensitivitas tiap kelas → FN tiap kelas dihitung setara.

**8. Di kasusmu, mana yang lebih berbahaya, FP atau FN?** (pegang satu contoh per model)
- **A (positif = mati)**: FN lebih mahal — sel mati yang lolos sebagai hidup ikut dianalisis infeksinya. Sensitivitas mati 0,863 (122 dari
  891 terlewat), spesifisitas 0,932 (87 dari 1.282).
- **B (positif = terinfeksi)**: FN lebih mahal — sel terinfeksi terlewat tidak diteruskan ke tahap berikutnya. Spesifisitas 1,000 (tidak ada
  FP), sensitivitas 0,639 (22 dari 61 terlewat; 15 di antaranya sama sekali tanpa kapsid → label paparan, bukan infeksi per sel).
- **C**: yang paling penting adalah sel **laten** (reservoir yang tidak terlihat obat); sensitivitas laten 0,704 — terendah, ini kelemahan
  yang diakui.

**9. Jadi metrik utamamu apa dan kenapa?**
"Sensitivitas dan spesifisitas per kelas, karena keduanya langsung mengukur FN dan FP, dan di kasus ini FN lebih kritis. Untuk satu
angka ringkas dipakai *balanced accuracy* karena kelasnya timpang. ROC AUC sebagai pendukung karena tidak bergantung ambang."
**Jangan** mengatakan "karena nilainya paling tinggi" — itu memilih metrik setelah melihat hasil.

**10. Contoh akurasi menyesatkan?** Model C: menjawab "laten" untuk semua sel → akurasi 0,46 (14.885 dari 32.253) tetapi *balanced
accuracy* 0,33 = tebak acak tiga kelas.

## C. Pembentukan citra (B8: pembeda dengan Informatika)
**11. Bagaimana citramu dihasilkan?** (ucapkan rantainya)
Sel diberi penanda (fluoresensi) atau disinari langsung (*brightfield*) → cahaya berinteraksi dengan sel (serapan, beda indeks bias,
eksitasi–emisi) → dikumpulkan lensa objektif (NA menentukan PSF dan batas resolusi d = 0,61λ/NA) → filter memisahkan panjang gelombang
emisi → **sensor** mengubah foton menjadi muatan listrik (ada derau dan batas saturasi) → didigitalkan (heiDATA 16 bit) → direkonstruksi
(*z-stack* → MIP; *time-lapse* → lintasan per sel) → citra → segmentasi → fitur fisis → model.

**12. Lalu apa bedanya dengan Informatika?**
Fitur dipilih dan ditafsirkan dari **fisika pengukurannya**: titik kapsid lebih kecil dari batas Rayleigh sehingga tampak sebagai bercak
PSF → jumlah titik = batas bawah jumlah kapsid; intensitas fluoresensi sebanding jumlah fluorofor hanya dalam rezim linear dan
bergantung kondisi akuisisi → fitur intensitas rentan efek *batch*, sehingga validasi dibagi per percobaan; kemiringan GFP = laju produksi
− degradasi (dI/dt = k_p − γI).

**13. Alatnya apa saja?** (terverifikasi; rincian Bahan B9 §3a)
- **Essig**: ImageStreamX Mark II, *imaging flow cytometer*, objektif 60× (NA 0,9), 5 laser, sensor **CCD mode TDI**, 0,3 µm/piksel.
- **heiDATA**: *spinning disk confocal* PerkinElmer UltraVIEW VoX, objektif 100× minyak, *z-stack* jarak 0,2 µm, 16 bit, 0,133 µm/piksel.
  Jenis kamera tidak disebut di paper — kalau ditanya, jawab "tidak dilaporkan di paper sumber".
- **Illinois**: Nikon Ti *widefield*, Plan Apo 10× NA 0,45, eksitasi 470 nm, emisi GFP 530 nm, kamera sCMOS Flash4.0, eksposur 100 ms,
  16 bit, 0,646 µm/piksel, 192 bingkai selama 48 jam (tiap 15 menit).

**13a. Kenapa ukuran piksel Illinois 0,646 µm?** Piksel sensor (6,5 µm) dibagi perbesaran objektif (10×) ≈ 0,65 µm.

**13b. Apakah citranya cukup tajam? (Nyquist)** Illinois: d = 0,61 × 530 / 0,45 ≈ 0,72 µm; Nyquist perlu piksel ≤ 0,36 µm, padahal
0,646 µm → di bawah Nyquist. Tidak masalah karena fiturnya intensitas rata-rata **seluruh sel**, bukan detail dalam sel; 10× dipilih agar
medan pandang luas dan banyak sel terpantau 48 jam. heiDATA: piksel 0,133 µm ≈ setengah batas resolusi objektif minyak 100× → cukup untuk
titik kapsid (bercak PSF).

**13c. Apa itu TDI?** Pada *imaging flow cytometry* sel bergerak; CCD menggeser muatan sinkron dengan kecepatan sel, jadi cahaya dari sel
yang sama terus dijumlahkan → sinyal lebih kuat tanpa kabur gerak.

**13d. Kenapa *spinning disk*?** Banyak lubang jarum berputar → cahaya di luar bidang fokus ditolak (seperti konfokal) tetapi seluruh medan
tercitra cepat oleh kamera; irisan 0,2 µm lalu digabung dengan proyeksi intensitas maksimum.

## D. Keputusan rekayasa (B8: akurasi, waktu, biaya)
**14. Kenapa *random forest* di Model C?** *Balanced accuracy* 0,776 vs regresi logistik 0,736, tetapi butuh ±10× lebih lama (1.466 s vs
146 s). Untuk uji permutasi 100 kali, regresi logistik dipakai karena waktunya.
**15. Kenapa bukan *deep learning*?** Data berlabel kecil (Model B 100 sel), fitur harus dapat ditafsirkan secara fisis, tidak perlu GPU.
**16. Kenapa di Colab?** Data Essig puluhan gigabita per percobaan, melebihi kapasitas laptop; run dapat diulang dari kode yang sama.
