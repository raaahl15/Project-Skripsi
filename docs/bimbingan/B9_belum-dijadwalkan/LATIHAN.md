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

**5. (Jebakan) Model terbaik kamu pilih pakai data apa?**
Jawaban jujur saat ini: algoritma terbaik dipilih dari MCC pada gabungan lipatan uji — ini **sedang diperbaiki** menjadi dipilih di lapisan
dalam (validasi), sesuai definisi Bapak (Bahan B9 §0.2). Jangan dijawab seolah sudah benar.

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
- **A (positif = mati)**: FN lebih mahal — sel mati yang lolos sebagai hidup ikut dianalisis infeksinya. Sensitivitas mati 0,855 (129 dari
  891 terlewat), spesifisitas 0,944.
- **B (positif = terinfeksi)**: FN lebih mahal — sel terinfeksi terlewat tidak diteruskan ke tahap berikutnya. Spesifisitas 1,000 (tidak ada
  FP), sensitivitas 0,738 (16 dari 61 terlewat; sebagian sel terpapar memang tidak membawa kapsid di inti, karena labelnya paparan).
- **C**: yang paling penting adalah sel **laten** (reservoir yang tidak terlihat obat); sensitivitas laten 0,695 — terendah, ini kelemahan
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

**13. Alatnya apa saja?** Essig: *imaging flow cytometry* (ImageStreamX Mk II, 60×), heiDATA: konfokal fluoresensi (0,133 µm/piksel),
Illinois: *widefield* fluoresensi *time-lapse* (0,646 µm/piksel, tiap 15 menit). Jenis sensor tiap alat: **cek dulu di paper** sebelum
diucapkan.

## D. Keputusan rekayasa (B8: akurasi, waktu, biaya)
**14. Kenapa *random forest* di Model C?** *Balanced accuracy* 0,776 vs regresi logistik 0,736, tetapi butuh ±10× lebih lama (1.466 s vs
146 s). Untuk uji permutasi 100 kali, regresi logistik dipakai karena waktunya.
**15. Kenapa bukan *deep learning*?** Data berlabel kecil (Model B 100 sel), fitur harus dapat ditafsirkan secara fisis, tidak perlu GPU.
**16. Kenapa di Colab?** Data Essig puluhan gigabita per percobaan, melebihi kapasitas laptop; run dapat diulang dari kode yang sama.
