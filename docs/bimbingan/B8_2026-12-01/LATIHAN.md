# Latihan Tanya-Jawab B8 (dan ujian)
> Disusun 30 Nov 2026 dari pola *drill* pembimbing di B7 dan audit Raven. Jawaban = **kerangka**; latih mengucapkannya dengan kalimat
> sendiri, tanpa membaca. Angka dari `results/final/` (sama dengan Bab IV). Nomor halaman merujuk ke PDF draf 30 Nov.

## A. Alur cerita (wajib lancar, B7)
**1. Ceritakan latar belakang dari awal, seperti kepada orang awam.**
HIV menyerang sel T CD4 → jumlahnya turun → AIDS. Setelah terpapar, kondisi sel berbeda-beda: mati, terinfeksi aktif, laten (reservoir
yang tahan obat), atau ekspresinya ditekan. Selama ini kondisi sel diukur dengan *flow cytometry*: sel diberi **pewarna/antibodi berlabel
fluoresen** (tanpa pewarna, sel tampak sama saja), dilewatkan laser, lalu intensitas fluoresensinya digambar sebagai **histogram**
(sumbu x = intensitas, y = jumlah sel) atau **diagram titik** (x, y = intensitas dua penanda); populasi dipisah dengan **ambang** manual.
**Masalah**: tidak ada citra (bentuk dan letak sinyal tidak terlihat); bila memakai citra, penilaian masih manual → lambat, subjektif,
bergantung pengamat. **Usulan**: ukur besaran fisis dari citra mikroskopi optik, klasifikasikan dengan *machine learning*.

**2. Penelitian terdahulu sampai mana, kekurangannya apa, kamu masuk di mana?** (Tabel 2.1)
- Fitur citra + ML sudah mapan **di luar HIV** (Blasi: siklus sel; Hennig; Shetab Boushehri/scifAI: sinaps imunologis) → bukan kondisi sel pada HIV.
- Riset HIV berbasis citra memakai **aturan/kurasi manual** (Elfimov: perangkat IDEAS; Ananth: kurasi titik kapsid manual) atau
  *deep learning* untuk **tugas lain** (Shao: menghitung sel; Rey: virion di mikroskop elektron).
- **Celah**: klasifikasi otomatis kondisi sel T CD4 pada HIV dari citra optik, dengan fitur yang bisa dijelaskan secara fisis dan
  validasi pada kelompok yang tidak dipakai melatih. Tidak mengklaim "lebih akurat" karena tidak ada pembanding pada dataset yang sama.

**3. Kelasnya ada berapa?**
Tiga model bertingkat: A hidup/mati (2 kelas) → B tidak terinfeksi/terinfeksi (2) → C aktif/laten/ditekan (3). Keluaran akhir **5
kondisi**: mati, tidak terinfeksi, aktif, laten, ditekan — empat kondisi arahan B7 + mati.

**4. Kenapa tidak satu model 4 kelas?**
Tidak ada dataset yang punya semua label. Kalau digabung, asal dataset tertebak 0,99–1,00, dan model gabungan tetap 0,44–0,45 walau
label kondisinya diacak (peluang 0,20–0,25) → model belajar mengenali alat/dataset, bukan kondisi sel (`results/b8`).

**5. Datanya apa saja?** (Tabel 3.1)
Essig: IFC *brightfield*, 2.173 sel berlabel ahli, 4 percobaan, 8 donor. heiDATA: fluoresensi konfokal sel T CD4 primer, 100 sel, 2
percobaan (1G, S3B). Illinois: *time-lapse* GFP sel Jurkat, 32.253 sel, 7 *plate*. Semua data publik sekunder.

## B. Metode (B7: "di luar kepala")
**6. Latih, validasi, uji dalam penelitianmu?**
Validasi **bersarang**. Lapisan luar: satu kelompok (percobaan/donor/*plate*) dijadikan **data uji**, sisanya data latih; diulang sampai
semua kelompok pernah diuji. Lapisan dalam: data latih dibagi 3 lipatan untuk **validasi** = memilih hiperparameter (mis. C, γ SVM).
**Latih** = menentukan parameter model; **validasi** = memilih pengaturan terbaik; **uji** = mengukur kinerja akhir pada data yang tidak
pernah dilihat.

**7. Kenapa dibagi per kelompok, bukan acak per sel?**
Sel dari percobaan yang sama berbagi kondisi pewarnaan/akuisisi (efek *batch*). Kalau diacak per sel, model bisa menghafal ciri
percobaan. Bukti: fitur inti Lamin B1 0,73 (per sel) → 0,45 (lintas percobaan), ROC AUC per lipatan 0,08–0,33 (terbalik).

**8. Metrik apa dan kenapa?**
Utama: *balanced accuracy* (rata-rata sensitivitas tiap kelas; tidak tertipu kelas timpang) dan ROC AUC (tidak bergantung ambang;
target ≥ 0,80). Pendukung: MCC (memakai keempat sel matriks konfusi), sensitivitas (berapa yang terlewat), spesifisitas (berapa yang salah
tuduh). Akurasi dan F1 menyesatkan pada kelas timpang (WO-15: F1 0,72–0,77 padahal ROC AUC 0,27–0,46).

**9. Hasilnya?** A 0,900 / AUC 0,955 (SVM) · B 0,869 / 0,838 (RF) · C 0,776 / 0,910 (RF); permutasi p < 0,01. Target tercapai.

**10. Apa arti ROC AUC 0,838?** Peluang sel terinfeksi acak diberi skor lebih tinggi daripada sel Mock acak adalah 83,8%; 0,5 = tebak acak.

**11. Apa uji permutasi, kenapa p = 0,0099?** Label diacak di dalam kelompok, model dilatih-uji ulang 100 kali; tidak satu pun
pengacakan menyamai hasil asli → p = 1/(100+1) ≈ 0,0099, batas terkecil untuk 100 pengacakan (Model B: 200 → 1/201).

## C. Sisi Teknik Fisika
**12. Di mana fisikanya?**
Citra = hasil pengukuran optik. *Brightfield*: kontras dari beda **indeks bias** (fase → intensitas). Fluoresensi: eksitasi-emisi,
intensitas sebanding jumlah fluorofor (rezim linear). Kapsid ≪ batas Rayleigh d = 0,61λ/NA ≈ 0,23 µm → tampak sebagai bercak **PSF**,
jadi jumlah titik = batas bawah jumlah kapsid. GFP: dI/dt = k_p − γI → kemiringan = produksi − degradasi.

**13. Kenapa bukan *deep learning*?** Arahan pembimbing (B3–B4); fitur eksplisit bisa ditafsirkan fisis; data berlabel terbatas
(Model B hanya 100 sel).

## D. Pertanyaan tajam (audit Raven) — siapkan jawaban lisan
**14. Model B kan sama saja dengan aturan "≥ 1 titik kapsid = terinfeksi"? Lalu ML-nya untuk apa?**
Benar, hasilnya hampir sama (aturan: 1,00 di 1G, 0,81 di S3B; model: 1,00 dan 0,80). Itu temuan, bukan kelemahan: menunjukkan
informasi pembeda ada pada **satu besaran fisis** (titik kapsid), dan batas kinerjanya ditentukan **detektor** (rasio sinyal-derau),
bukan pengklasifikasi. ML dipakai dengan protokol yang sama di ketiga tahap dan membuktikan bahwa fitur inti Lamin B1 justru menyesatkan.

**15. Kenapa hasil uji permutasi Model A 0,898, bukan 0,900?** Uji permutasi memakai hiperparameter tetap (yang paling sering terpilih)
tanpa pencarian ulang, dan SVM memakai fungsi keputusan tanpa kalibrasi Platt, supaya 100 pengulangan selesai dalam waktu wajar (III.2.6).

**16. Sel mati: gradien dan simpangan baku lebih tinggi, tetapi energi/homogenitas GLCM juga lebih tinggi — kok bisa?**
Gradien/simpangan baku mengukur perubahan intensitas berskala besar (bercak, tepi tajam); GLCM dihitung pada jarak **1 piksel** dengan 32
tingkat keabuan → mengukur kemiripan antarpiksel bertetangga. Jadi sel mati: bercak dan tepi besar lebih kuat, butiran halus antarpiksel
lebih seragam (IV.2.1, dugaan yang konsisten dengan data).

**17. CI Model C sangat sempit (0,77–0,78) padahal antar-plate bervariasi?** CI *bootstrap* mengambil ulang **sel**, bukan *plate*,
jadi menggambarkan ketidakpastian sampel sel. Variasi antar-*plate* dilaporkan terpisah: 0,734–0,798, simpangan baku 0,022 (Tabel 4.8;
keterbatasan keenam).

**18. Data Illinois bukan sel primer dan lintasannya buatan penulis — bisa dipercaya?** Jurkat = lini sel T CD4 dengan sirkuit gen HIV
minimal (batasan I.3). Lintasan penulis divalidasi dengan ekstraksi sendiri: sumur demo r = 0,985; 4 sumur kontrol (1.185 sel) korelasi
daya beda fitur 0,97; model dari fitur penulis diuji pada fitur sendiri ROC AUC 0,86–0,92.

## E. Penutup
**19. Keterbatasan utama?** Model B kecil (100 sel, 2 percobaan, label = paparan bukan infeksi per sel); Illinois = Jurkat; rantai utuh
belum teruji pada satu citra; CI per sel.
**20. Saran?** Dataset dengan semua label pada sel yang sama; konfirmasi infeksi per sel; uji pada sel primer; fitur 3D/dekonvolusi;
penyaringan kualitas objek; validasi lintas laboratorium.
