# Verifikasi Sitasi Bab II (Tinjauan Pustaka dan Dasar Teori)

Diperiksa Kai, 8 Des 2026, terhadap `thesis/bab2-tinjauan-pustaka.tex` (versi 8 Des).

**Cara pemeriksaan** (sama dengan Bab I)
1. **Metadata.** DOI dicocokkan ke Crossref; sumber web diunduh langsung.
2. **Isi.** Setiap kalimat bersitasi dicocokkan ke:
   - **PDF** di `docs/literatur/pdf/` (hlm = halaman PDF);
   - **Abstrak** dari Europe PMC, Semantic Scholar, atau Crossref;
   - **Web**: halaman resmi.

**Status**
- ✅ didukung sumber (PDF/abstrak/web).
- 📘 isi baku dari makalah asal metode atau buku ajar. Isinya sesuai definisi standar, tetapi PDF/abstrak tidak tersedia untuk dicek per halaman.
- 📖 kemungkinan benar, tetapi detail spesifiknya tidak ada di abstrak; perlu dibaca di teks lengkap.
- ⚠️ tidak didukung atau berbeda dari sumber; kalimat atau sitasi perlu diubah.

**Hasil:** 66 kunci; 18 sudah lolos di Bab I dan 48 baru.
- **Metadata:** 66/66 DOI/URL aktif dan sesuai. Satu perbaikan kecil: halaman Brodersen ditambahkan.
- ~~Isi awal (abstrak): 40 ✅ · 18 📘 · 5 📖 · 3 ⚠️~~. **Diperbarui 8 Des malam** setelah 32 PDF diunggah mahasiswa (lihat bagian G).
- **Isi** (status terlemah per kunci): **50 ✅ · 10 📘 · 1 📖 · 5 ⚠️**.
  - ⚠️: Elfimov di Tabel II.1, Fawcett (rata-rata multikelas), Meijering ("pembelajaran mesin"), Altman 1994 (kalimat prioritas FN/FP), Brodersen (versi multikelas).
  - 📖: Murphy.
  - Pincus **naik ke ✅**, sehingga usulan C.2 ditarik.
- **PDF:** 50 dari 66 kunci punya PDF. Sisanya 3 dataset, 1 web, 8 buku, dan **4 artikel yang belum diunduh**: dechat2008lamins, otsu1979threshold, cohen1960kappa, lichtman2005fluorescence.

> **Status terkini (setelah bagian H dan I, 8 Des):** 61 kunci (Finzi, Born, Lichtman dihapus; Weinberger 2005 diganti Razooky dkk. 2015; Chandrasekaran dan Cox dihapus karena mubazir, lihat bagian L). Kelima ⚠️ sudah diperbaiki di naskah, jadi **0 ⚠️**, dan Murphy turun dari 📖 ke 📘. **61 lolos**, seluruh kunci Bab II sudah di `refs.bib`. **PDF lengkap**: ketiga artikel terakhir (Dechat, Otsu, Cohen 1960) diunggah pengguna 8 Des dan sudah diverifikasi per halaman (lihat bagian M), sehingga 50 dari 50 artikel punya PDF.

## A. Kunci yang sudah lolos di Bab I: klaim baru di Bab II

| Kunci | Klaim di Bab II | Bukti | Isi |
|---|---|---|---|
| blasi2016labelfree | Fase siklus sel dari brightfield + darkfield IFC tanpa pewarna | PDF hlm 1 | ✅ |
| hennig2017ifcml | Alur terbuka IFC: citra → fitur CellProfiler → klasifikasi ML | PDF hlm 1 | ✅ |
| shetab2023scifai | scifAI: praproses, rekayasa fitur, ML *explainable* pada IFC | PDF hlm 1, 3 ("feature engineering … explainable") | ✅ |
| essig2022dataset | Dataset sinaps imunologis > 2,8 juta citra | Shetab PDF hlm 1: "over 2.8 million images" | ✅ |
| lippeveld2020wbc | Klasifikasi sel darah putih tanpa pewarna | PDF hlm 1 | ✅ |
| caicedo2017profiling | Alur: segmentasi, ekstraksi fitur, normalisasi, efek *batch* | PDF hlm 2 (Segmentation), 3 (Feature extraction), 5 (Batch-effect correction), 6 (Normalization) | ✅ |
| elfimov2025ifchiv | (teks) meninjau IFC dalam riset HIV | PDF hlm 1 | ✅ |
| elfimov2025ifchiv | (Tabel II.1) "Perangkat berbasis aturan (IDEAS)"; "Belum ada pengklasifikasi kondisi sel berbasis ML" | IDEAS hlm 7 ✅. Hlm 4 membahas ML/DL untuk IFC secara umum dengan contoh non-HIV (Hennig: Jurkat; Nassar: sel darah putih). | ⚠️ rumusan (C.1) |
| shao2024hivtarget | StarDist menghitung sel CD3/CD4/CCR5 di jaringan kulup; setara hitung manual | PDF hlm 1 | ✅ |
| rey2021temnet | DL mengklasifikasi morfologi virion HIV-1 pada TEM | PDF hlm 1 | ✅ |
| ananth2024spatial | Mikroskopi fluoresensi: letak kapsid, CPSF6, EdU; kurasi manual di Fiji; "an arbitrary threshold of 35" | PDF hlm 2 (CPSF6), hlm 5 (EdU), hlm 16 (Fiji, kurasi per irisan-z, "An arbitrary threshold of 35 was set for a positive SNAP-SiR signal") | ✅ |
| ananth2024dataset, lu2022dataset | Data di heiDATA / Illinois Data Bank | DataCite | ✅ |
| kapoor2023leakage | Kebocoran → hasil terlalu optimistis; kelompok tersebar di latih/uji | PDF hlm 1, hlm 5 (L3.2) | ✅ |
| deeks2015hiv | CD4 berkurang bertahap → AIDS | PDF hlm 1 | ✅ |
| engelman2012structural | RNA ditranskripsi balik di dalam kapsid, masuk inti, terintegrasi sebagai provirus | PDF hlm 2, Gbr 1: *partial uncoating* → transkripsi balik → PIC → impor inti → provirus terintegrasi | ✅ (catatan C.4) |
| siliciano2011latency | Reservoir laten bertahan walau diterapi ARV | PDF hlm 1 | ✅ |
| doitsh2014pyroptosis | Sebagian besar sel T CD4 mati di jaringan limfoid tidak terinfeksi produktif, mati lewat piroptosis | PDF hlm 2: ">95% of quiescent lymphoid CD4 T-cells die by caspase-1-mediated pyroptosis triggered by abortive viral infection" | ✅ |
| barteneva2012ifc | IFC merekam brightfield, darkfield (hamburan samping), dan fluoresensi per sel | PDF hlm 6, tabel: IFC brightfield "Yes", light scatter "Yes (side scatter)", fluoresensi | ✅ |

## B. Kunci baru (48)

| # | Kunci | Tahun | Klaim di Bab II | Bukti | Isi |
|---|---|---|---|---|---|
| 1 | eulenberg2017deep | 2017 | CNN + reduksi dimensi nirlinear merekonstruksi siklus sel Jurkat; galat 6× lebih kecil dari *boosting* atas fitur; sel mati terpisah tanpa supervisi | Abstrak: "sixfold reduction in error rate compared to … boosting on image features"; "detect and separate a subpopulation of dead cells in an unsupervised manner" | ✅ |
| 2 | doan2020leukemia | 2020 | DL atas brightfield + darkfield mengenali sel ALL tanpa penanda, akurasi > 88% | Abstrak: "only features extracted from bright-field and dark-field … accuracy of >88%" | ✅ |
| 3 | chandrasekaran2021profiling | 2021 | Alur analisis berbasis citra (bersama Caicedo) | Abstrak: profil fitur berbasis citra untuk penemuan obat. Tahun: terbit daring 2020, vol. 20 tahun 2021, jadi bib benar | ✅ |
| 4 | lu2021latency | 2021 | Menapis 1.806 senyawa; ekspresi dipicu/ditekan senyawa; *time-lapse* reporter GFP dari promotor HIV | Abstrak: "We screened 1,806 drugs"; time-lapse fluorescence microscopy; LPA menekan reaktivasi. Kata "GFP" tidak ada di abstrak (ada di README dataset) | ✅ (GFP 📖) |
| 5 | roberts2017cv | 2017 | Data berstruktur → pembagian latih/uji mengikuti struktur; *leave-one-group-out* | Abstrak: "Block cross-validation, where data are split strategically rather than randomly" | ✅ |
| 6 | briggs2006core | 2006 | Kapsid HIV-1 dari protein CA, berbentuk kerucut | Abstrak: "characteristic cone-shaped core" | ✅ |
| 7 | finzi1997reservoir | 1997 | Reservoir laten bertahan walau diterapi ARV | PDF hlm 1 (pindai): abstrak, pasien HAART | ✅ |
| 8 | razooky2015latency | 2015 | Ekspresi dari LTR berfluktuasi stokastik; umpan balik positif Tat memperbesar fluktuasi sehingga sel bergenom sama dapat berbeda keadaan | Teks lengkap PMC4395878: "minimal Tat positive-feedback circuits can recapitulate latency and stochastic fluctuations between a transcriptionally on and off state in the Tat circuit are sufficient to drive a phenotypic bifurcation between active and latent expression, even in non-resting cells"; "allows the LTR promoter to stochastically toggle between a transcriptionally non-permissive state (LTR_OFF) and a transcriptionally permissive state (LTR_ON)" | ✅ |
| 9 | cummins2010apoptosis | 2010 | Mekanisme kematian lain: apoptosis | PDF hlm 1: penurunan sel T CD4 "due in large part to apoptosis" | ✅ |
| 10 | elmore2007apoptosis | 2007 | Morfologi apoptosis: sel mengecil, kromatin memadat, inti terfragmentasi, membran menggelembung, badan apoptotik | Abstrak menyebut tinjauan morfologi; rincian ada di bagian *Morphology of Apoptosis* | 📘 |
| 11 | kroemer2009classification | 2009 | Kriteria NCCD: hilangnya keutuhan membran plasma, fragmentasi sel | Abstrak: NCCD "proposes unified criteria for the definition of cell death". Tahun: daring 2008, vol. 16 tahun 2009, jadi bib benar | 📘 |
| 12 | dechat2008lamins | 2008 | Lamina inti = jaring lamin yang menopang bentuk dan sifat mekanis inti | PDF hlm 4: "it is now well established that the lamins provide shape and mechanical stability to the nucleus"; hlm 1: "provide a structural framework for the nucleus" | ✅ |
| 13 | lichtman2005fluorescence | 2005 | Fluorofor diikat spesifik (antibodi/GFP) → letak molekul, kontras tinggi | Abstrak: ulasan prinsip eksitasi/emisi dan cara kerja mikroskop fluoresensi | 📘 |
| 14 | pawley2006handbook | 2006 | Pinhole konfokal, Nyquist Δ ≤ d/2, *spinning disk*, SNR | Buku rujukan baku mikroskopi konfokal | 📘 |
| 15 | born1999principles | 1999 | Batas Rayleigh | Buku optik baku | 📘 |
| 16 | waters2009accuracy | 2009 | Intensitas hanya sebanding bila kondisi akuisisi sama; SNR | Abstrak: parameter akuisisi digital memengaruhi akurasi dan presisi kuantifikasi fluoresensi | ✅ |
| 17 | murphy2012microscopy | 2012 | Kontras brightfield berubah ketika struktur internal sel berubah (sel mati) | Buku mikroskopi umum; klaim tentang sel mati belum terlihat | 📖 (C.5) |
| 18 | basiji2007ifc | 2007 | IFC: sel dialirkan, beberapa kanal per sel | Abstrak: IFC "combines … flow cytometry with … digital microscopy" | ✅ |
| 19 | doan2018ifc | 2018 | IFC menghasilkan citra ribuan sel → cocok untuk analisis otomatis | Abstrak: "multichannel images of hundreds of thousands of single cells within minutes … deep learning" | ✅ |
| 20 | cytek2026imagestream | 2026 (web) | CCD mode TDI; muatan digeser mengikuti bayangan sel | Web Cytek: "uses a charge coupled device (CCD) operated in time delay integration (TDI) mode … the photon charge is transferred down each pi[xel]"; 60x NA 0,9, piksel 0,3 µm | ✅ |
| 21 | meijering2012segmentation | 2012 | Segmentasi berkembang dari pengambangan ke metode berbasis model dan ML | Judul "Cell segmentation: 50 years down the road"; tidak ada abstrak | 📘 |
| 22 | otsu1979threshold | 1979 | Ambang Otsu memaksimumkan varians antarkelas | PDF hlm 3: "the within-class variance, the between-class variance, and the total variance of levels... our problem is reduced to an optimization problem to search for a threshold k that maximizes one of the..." | ✅ |
| 23 | vincent1991watershed | 1991 | *Watershed* sebagai permukaan topografi | Makalah asal metode (Vincent & Soille) | 📘 |
| 24 | lindeberg1998scale | 1998 | LoG ternormalisasi skala (× σ²) | Makalah asal normalisasi skala | 📘 |
| 25 | smal2010spot | 2010 | Kinerja detektor titik bergantung SNR | Abstrak: SNR rendah membuat deteksi titik "very challenging"; evaluasi pada SNR ≈ 2 | ✅ |
| 26 | jaqaman2008tracking | 2008 | Objek antarbingkai dihubungkan → lintasan | Abstrak: "first links particles between consecutive frames … into complete trajectories" | ✅ |
| 27 | carpenter2006cellprofiler | 2006 | CellProfiler menghitung fitur | Abstrak: "cell count, size, per-cell protein levels … shape" | ✅ |
| 28 | vanderwalt2014skimage | 2014 | scikit-image menghitung fitur | Abstrak: pustaka pengolahan citra Python | ✅ |
| 29 | pincus2007shape | 2007 | Definisi soliditas dan *convex hull* | Abstrak: membandingkan representasi bentuk (mask, peta jarak, kontur; Fourier, Zernike, PCA). **Soliditas tidak disebut** | ⚠️ (C.2) |
| 30 | haralick1973textural | 1973 | GLCM: kontras, homogenitas, energi | Makalah asal fitur tekstur Haralick | 📘 |
| 31 | alon2019systems | 2019 | dI/dt = k_p − γI (produksi–degradasi/pengenceran) | Buku ajar biologi sistem (bab dinamika produksi–degradasi). Judul bib dengan subjudul benar | 📘 |
| 32 | hastie2009elements | 2009 | Bias–varians; regresi logistik; data latih/validasi/uji | Buku ajar baku | 📘 |
| 33 | james2013islr | 2013 | Bias–varians; tiga bagian data; *k-fold* | Buku ajar baku | 📘 |
| 34 | cox1958logistic | 1958 | Regresi logistik (sigmoid dari kombinasi linear) | Abstrak: peluang hasil biner bergantung pada variabel bebas | ✅ |
| 35 | breiman2001rf | 2001 | Suara terbanyak; kepentingan fitur dengan permutasi | Makalah asal *random forest* (bagian *variable importance* memakai permutasi/"noising up") | 📘 |
| 36 | cortes1995svm | 1995 | SVM margin lunak, penalti C | Makalah asal *soft margin* | 📘 |
| 37 | altmann2010permutation | 2010 | Permutasi label → distribusi nol kepentingan fitur | Abstrak: "repeated permutations of the outcome vector … distribution of measured importance … P-value" | ✅ |
| 38 | varma2006bias | 2006 | Validasi silang bersarang | Abstrak: "nested CV procedure … inner CV loop … outer CV" | ✅ |
| 39 | leek2010batch | 2010 | Definisi efek *batch* | Abstrak: batch effects "occur because measurements are affected by laboratory conditions, reagent lots and personnel" | ✅ |
| 40 | efron1993bootstrap | 1993 | Selang kepercayaan *bootstrap* | Buku asal metode | 📘 |
| 41 | altman1994sensitivity | 1994 | Definisi sensitivitas/spesifisitas; sensitivitas diutamakan bila FN lebih merugikan | Definisi: makalah baku (BMJ *Statistics Notes*). Kalimat prioritas FN/FP belum terlihat di sumber | 📘 / 📖 (C.5) |
| 42 | brodersen2010balanced | 2010 | *Balanced accuracy* = rata-rata sensitivitas dan spesifisitas; multikelas = rata-rata *recall* | Makalah asal *balanced accuracy* (biner). Perluasan multikelas belum terlihat | 📘 / 📖 (C.5) |
| 43 | chicco2020mcc | 2020 | MCC memakai keempat sel matriks konfusi, rentang −1..+1 | Abstrak: MCC "high score only if … all of the four confusion matrix categories" | ✅ |
| 44 | gorodkin2004mcc | 2004 | MCC umum K × K | Abstrak: "extended correlation coefficient that applies to K-categories" | ✅ |
| 45 | fawcett2006roc | 2006 | (a) ROC dan arti AUC; (b) AUC multikelas OvR **dirata-ratakan tanpa bobot** | (a) baku. (b) Fawcett menyajikan AUC per kelas yang **dibobot prevalensi kelas** (Provost & Domingos), bukan rata-rata tanpa bobot | (a) 📘 · (b) ⚠️ (C.3) |
| 46 | saito2015prc | 2015 | PRC lebih informatif pada kelas jarang; garis dasar = proporsi positif | Abstrak: ROC dapat menyesatkan pada data timpang. Garis dasar tidak ada di abstrak | ✅ / 📖 |
| 47 | cohen1960kappa | 1960 | Kappa mengoreksi kesesuaian kebetulan | PDF hlm 3: "A certain amount of agreement is to be expected by chance, which is readily determined by finding the joint probabilities of the marginals"; hlm 4: definisi po dan pc, "the 1 - pc of the units... will serve as the denominator" | ✅ |
| 48 | cohen2013power | 2013 | Cohen's d | Buku asal ukuran efek | 📘 |

## M. Tiga PDF terakhir masuk (8 Des 2026)

Pengguna mengunggah tiga PDF terakhir ke Drive `papers/pdf-bab2/`. Ketiganya diperiksa, diberi nama `<kunci>.pdf`, dan disalin ke laptop. **Semua artikel Bab II kini punya PDF: 50 dari 50.**

| Nama unggahan | Dikenali sebagai | Bukti isi (naik dari 📘/abstrak ke ✅ per halaman) |
|---|---|---|
| `001316446002000104.pdf` | `cohen1960kappa` — Jacob Cohen, "A Coefficient of Agreement for Nominal Scales", *Educational and Psychological Measurement* 20(1):37, DOI cocok | hlm 3: "A certain amount of agreement is to be expected by chance, which is readily determined by finding the joint probabilities of the marginals"; hlm 4: definisi $p_o$ dan $p_c$ serta "the $1 - p_c$ of the units… will serve as the denominator" |
| `832.pdf` | `dechat2008lamins` — Dechat dkk., "Nuclear lamins: major factors in the structural organization and function of the nucleus and chromatin" | hlm 4: "it is now well established that the lamins provide shape and mechanical stability to the nucleus" — persis klaim di II.2.1 |
| `document-download.pdf` | `otsu1979threshold` — Otsu, "A Threshold Selection Method from Gray-Level Histograms" | hlm 3: "…the within-class variance, the between-class variance, and the total variance of levels… our problem is reduced to an optimization problem to search for a threshold $k$ that maximizes one of the…" |

**Dua catatan tentang salinan Otsu:**

1. **Asal salinan.** Berkasnya bukan dari IEEE, melainkan unggahan ulang di Studocu/Studeersnel (halaman 1 memuat tulisan "Studocu is not sponsored or endorsed by any college or university"). Isinya cocok dengan makalah aslinya, jadi cukup untuk verifikasi, tetapi untuk arsip sebaiknya diganti versi resmi IEEE lewat akses perpustakaan UGM. Sitasi di naskah tetap menunjuk DOI resmi 10.1109/TSMC.1979.4310076, bukan Studocu.
2. **Data pribadi.** Setiap halaman salinan itu dicap "Downloaded by … (alamat surel pengguna)". Berkas ini hanya ada di Drive pribadi dan di folder lokal yang **tidak ikut di-commit** (`docs/literatur/pdf/` ada di `.gitignore`), jadi tidak bocor ke repo publik. Jangan melampirkannya ke SIMASTER atau membagikannya apa adanya.

## L. Pemangkasan sitasi mubazir (8 Des 2026)

Atas permintaan pengguna, jumlah pustaka seluruh naskah diturunkan dari 67 ke **65** dengan membuang dua sitasi yang **selalu berdampingan dengan sumber lain untuk klaim yang sama**, sehingga tidak ada kalimat yang perlu diubah:

| Dihapus | Klaim | Sumber yang tetap menopang |
|---|---|---|
| `chandrasekaran2021profiling` | Alur analisis sel berbasis citra: segmentasi → ekstraksi fitur → normalisasi → penanganan efek *batch* (II.1.1) | `caicedo2017profiling` |
| `cox1958logistic` | Regresi logistik sebagai fungsi sigmoid dari kombinasi linear fitur (II.4.1, Persamaan II-13) | `hastie2009elements` |

Efek sampingan yang menguntungkan: pustaka terbitan lebih dari 20 tahun turun dari 11 ke **10** (Cox 1958 adalah yang tertua).

Dipertimbangkan tetapi **tidak** dihapus: `basiji2007ifc` (makalah asal instrumen ImageStream, yaitu alat perekam dataset Essig), serta `carpenter2006cellprofiler`, `cummins2010apoptosis`, `doan2018ifc`, dan `jaqaman2008tracking` yang masing-masing butuh penyuntingan kalimat. Delapan penelitian terdahulu di II.1 dan seluruh makalah asal metode dipertahankan karena menopang argumen kebaruan dan atribusi metode.

PDF keduanya dipindah ke `docs/literatur/pdf/dihapus/` dan dihapus dari Drive `papers/pdf-bab2/`.

## K. Pembersihan komentar `% CEK` di Bab II (8 Des 2026)

Kesembilan `% CEK` di `bab2-tinjauan-pustaka.tex` sudah dihapus. **Sisa `% CEK` di Bab II: 0.** Bukti per klaim:

| Semula `% CEK` | Klaim di naskah | Bukti |
|---|---|---|
| Eulenberg, "enam kali" | Galat prediksi enam kali lebih kecil daripada *boosting* atas fitur citra | PDF hlm 1: "we reach a sixfold reduction in error rate compared to a recent approach based on boosting on image features"; hlm 3: akurasi 98,73 % ± 0,16 % terhadap 92,35 % pada tugas dan data yang sama |
| Doan 2020, "88 %" | Akurasi lebih dari 88 % tanpa penanda dari *brightfield* dan *darkfield* | PDF hlm 1: "using only features extracted from bright-field and dark-field cell images, a deep learning model was able to identify ALL cells at an accuracy of >88%. This antibody-free…" |
| Lippeveld dan Chandrasekaran "belum dibaca" | (a) Klasifikasi jenis sel darah putih tanpa pewarna; (b) alur segmentasi → fitur → normalisasi → efek *batch* | (a) Lippeveld hlm 1, kata kunci: "label-free, stain-free, deep learning, machine learning, classification, white blood cells, leukocytes, eosinophils". (b) Chandrasekaran hlm 9: "Using the program CellProfiler to perform classical image segmentation and feature extraction"; hlm 6: "Technical artefacts such as batch effects and plate layout effects…" |
| Rey 2021 "belum dibaca" | Klasifikasi morfologi virion HIV-1 pada citra TEM dengan *deep learning*; objeknya virion, bukan sel | PDF hlm 1 (abstrak): TEM, HIV-1, *deep learning*. Hlm 7: "three for our virion classifications (eccentric, mature, immature) and one for background" |
| Ananth, "threshold of 35" | Penulis menyebut salah satu ambang sebagai *an arbitrary threshold of 35* | PDF hlm 16: "An arbitrary threshold of 35 was set for a positive SNAP-SiR signal." Kurasi di Fiji: hlm 14 mencantumkan ImageJ/Fiji v2.1.0 sebagai perangkat lunak yang dipakai |
| Lu 2021, "1.806" | Menapis 1.806 senyawa | PDF hlm 1: "We screened 1,806 drugs"; hlm 2: "treated with 1,806 unique compounds at t = 0" |
| Persamaan SNR kamera (II-3) | $\mathrm{SNR} = QN_\mathrm{f}/\sqrt{QN_\mathrm{f} + Dt_\mathrm{e} + \sigma_\mathrm{baca}^2}$ | Ketiga suku derau terverifikasi di Waters: hlm 2 derau Poisson/tembak dari statistik foton, hlm 5 "Poisson noise is equal to the square root of the signal photons plus background photons", hlm 6–7 arus gelap ("stochastic generation of thermal electrons within the detector") dan derau baca ("generated by the amplifier circuitry"). Bentuk gabungannya adalah rumus baku bab detektor (Pawley, 📘), tidak dicetak utuh di Waters |
| TDI pada ImageStream | Muatan CCD digeser sekecepatan bayangan sel sehingga tidak kabur gerak | Laman resmi Cytek (sudah diverifikasi di bagian F). Tidak ada buku detektor tambahan yang bisa dicek, jadi tidak ditambahkan |
| Alon, produksi–degradasi | $\mathrm{d}I/\mathrm{d}t = k_\mathrm{p} - \gamma I$ | Isi baku buku ajar biologi sistem (Alon, 📘), setara perlakuan buku lain. Tidak ada PDF untuk dicek per halaman |

Catatan teknis: di empat tempat komentar diganti tanda `%` telanjang, karena komentar itu menahan pergantian baris agar kalimat atau persamaan menyambung. Setelah kompilasi, keluaran PDF diperiksa ulang dan satu spasi yang hilang pada kalimat Lu ("senyawaterhadap") sudah diperbaiki.

## J. Jumlah sitasi Bab I + Bab II (8 Des 2026)

Bab I memakai 20 sitasi dan Bab II memakai 63; 18 di antaranya dipakai di kedua bab. Jadi **gabungan uniknya 65 pustaka**, dan seluruhnya sudah lolos verifikasi (ada di `refs.bib`).

| Jenis | Jumlah | Catatan |
|---|---|---|
| Artikel jurnal dan prosiding | 52 | 49 punya PDF; 3 tanpa PDF (Dechat, Otsu, Cohen 1960) tetapi isinya sudah terverifikasi |
| Buku | 7 | Murphy, Pawley, Alon, Hastie, James, Efron, Cohen 2013 |
| Dataset | 3 | Ananth (heiDATA), Lu, Essig |
| Sumber web | 3 | UNAIDS, Kemenkes, Cytek |
| **Total unik** | **65** | Bab I saja: 2 (UNAIDS, Kemenkes). Bab II saja: 45. Dipakai di keduanya: 18 |

Pustaka yang terbit lebih dari 20 tahun lalu ada 11: 10 makalah asal metode (Cox, Cohen 1960, Haralick, Otsu, Vincent, Efron, Cortes, Lindeberg, Breiman, Gorodkin) ditambah Altman 1994.

## I. Cek Murphy & Davidson dan tiga PDF yang belum ada (8 Des 2026)

**Keputusan pengguna 8 Des: ketiganya dipertahankan.** Alasannya di bawah.

| Kunci | Dipakai di | Kenapa tidak bisa dihapus |
|---|---|---|
| `otsu1979threshold` | II.3.1 (rumus ambang) dan **Bab IV**: ambang Otsu pada log intensitas pewarna Live-Dead (Tabel IV-2, ambang 2,15–3,36) serta *mask* "gradien + Otsu" (Tabel IV-9) | Metodenya dipakai dan hasilnya dilaporkan. Tanpa sitasi ini, rumus dan nama metode tidak punya sumber. Dicari pengganti di 49 PDF yang ada: van der Walt (scikit-image) **tidak menyebut Otsu** sama sekali |
| `cohen1960kappa` | II.4.3 (rumus $\kappa$, Persamaan `eq:kappa`) dan **Bab IV**: "kappa Cohen 0,92–1,00" saat membandingkan label ahli dengan label pewarna | Nilainya dilaporkan sebagai hasil, dan persamaannya dirujuk dari Bab IV. Chicco & Jurman (hlm 3) hanya menyebut kappa sebagai ukuran kesesuaian antarpenilai, tidak memuat rumusnya |
| `dechat2008lamins` | II.2.1 (lamina inti sebagai jaring lamin yang menopang bentuk dan sifat mekanis inti) | Menopang arti fisis fitur 9–11 di Lampiran A (intensitas dan sebaran Lamin B1). Ananth (hlm 5) hanya mendukung "Lamin B1 sebagai penanda selubung inti", bukan sifat mekanisnya. Terbit 2008, **masih di dalam batas 20 tahun**, dan gratis di PMC2732390 |

Isi ketiganya sudah terverifikasi tanpa PDF: Dechat dari abstrak ("provide a structural framework for the nucleus"), Otsu dan Cohen sebagai makalah asal metode (📘). PDF hanya untuk arsip.

**Hasil cek Murphy & Davidson (2012).** Bukunya tidak ada dalam bentuk PDF, jadi tiga klaimnya ditangani begini:

1. **Batas Rayleigh (Persamaan II-2, $d = 0{,}61\lambda/\mathrm{NA}$)** → sitasi dipindah ke **`waters2009accuracy`**, hlm 7: "Lateral resolution (r) in epifluorescence microscopy is given by r = (0.61)λ/NA, where λ is the wavelength of emission light and NA is the…", didahului definisi jarak minimum dua sumber titik agar terpisah dan diameter cakram Airy. Sumber ini sudah ada PDF-nya dan terbit 2009, jadi lebih kuat daripada buku yang tidak bisa dicek per halaman.
2. **Kontras *brightfield* saat sel mati** → klaim perubahan struktur internal kini disitasi ke **`elmore2007apoptosis`**, hlm 1–2: "During the early process of apoptosis, cell shrinkage and pyknosis are visible by light microscopy… the cytoplasm is dense and the organelles are more tightly packed. Pyknosis is the result of chromatin condensation". Komentar `% CEK` di kalimat itu dihapus.
3. **Dasar fluoresensi dan asal kontras *brightfield* (indeks bias → geseran fase)** → tetap `murphy2012microscopy`. Keduanya isi baku buku ajar optika mikroskop, setara perlakuan Pawley, Hastie, James, Alon, Efron, dan Cohen 2013. Penyisiran 49 PDF tidak menemukan sumber yang menyatakan asal kontras *brightfield* dari perbedaan indeks bias, jadi buku ajar memang tempatnya.

Karena itu **Murphy turun dari 📖 ke 📘** dan dipindah ke `refs.bib`. Tidak ada lagi `% CEK` Murphy di Bab II.

## H. Keputusan dan penerapan (8 Des 2026)

Disetujui pengguna dan sudah diterapkan di `thesis/bab2-tinjauan-pustaka.tex`:

- **Dihapus:** `finzi1997reservoir` (cukup Siliciano 2011), `lichtman2005fluorescence` dan `born1999principles` (diganti `murphy2012microscopy`, buku teks yang membahas dasar fluoresensi dan kriteria Rayleigh).
- **C.1** Elfimov, Tabel II.1: kolom kekurangan dirumuskan ulang.
- **C.3** Fawcett: kalimat AUC makro dipecah; rata-rata tanpa bobot menjadi pilihan penelitian ini, tanpa sitasi.
- **C.4** Engelman: ditambah `\cite{ananth2024spatial}`.
- **G.3** Meijering: "…berbasis model, seperti *watershed* dan pencocokan model deformabel".
- **G.4** Altman: sitasi hanya di kalimat definisi; kalimat prioritas FN/FP tanpa sitasi.
- **G.5** Brodersen: kalimat multikelas tanpa sitasi.
- **Diganti:** `weinberger2005stochastic` (2005, lewat 20 tahun) → **`razooky2015latency`** (Razooky dkk., *Cell* 160(5):990–1001, 2015, DOI 10.1016/j.cell.2015.02.009). Tiga sitasi ikut diganti: II.2.1 (fluktuasi stokastik LTR dan umpan balik Tat), II.2.4 (arti fisis fitur `I_cv` dan `I_resid_std`), dan Bab IV (pembahasan kesalahan Model C). Isi dicek pada teks lengkap PMC4395878; bukti kutipan ada di bagian A baris 8.

**Status pustaka Bab II sekarang: 63 kunci.** 18 kunci sudah lolos di Bab I; 44 kunci baru dipindah ke `refs.bib` (lolos). Masih di `refs-kandidat.bib`:
- `murphy2012microscopy`: 📖, `% CEK` kontras *brightfield* sel mati masih perlu dibaca.

Naskah dikompilasi ulang: 109 halaman, tanpa sitasi tak terdefinisi.

## C. Usulan perbaikan naskah (sudah diterapkan, lihat H)

1. **Elfimov, Tabel II.1, kolom kekurangan.** Ganti "Belum ada pengklasifikasi kondisi sel berbasis *machine learning*" dengan "Ulasan; ML disebut sebagai peluang dengan contoh di luar HIV, belum ada pengklasifikasi kondisi sel terinfeksi". Dasar: hlm 4.
2. **Pincus → scikit-image (soliditas).** Abstrak Pincus tidak membahas soliditas. Usulan: sitasi rumus soliditas diganti `\cite{vanderwalt2014skimage}`, yaitu pustaka yang benar-benar menghitung fitur ini di skripsi. Pincus dihapus bila tidak dipakai di tempat lain (pustaka berkurang satu).
3. **Fawcett, AUC makro.** Pecah kalimatnya: "…AUC dihitung untuk setiap kelas terhadap gabungan kelas lainnya (*one-vs-rest*) \cite{fawcett2006roc}. Penelitian ini merata-ratakan AUC per kelas tanpa pembobotan (AUC makro) agar setiap kelas berbobot sama."
4. **Engelman, "di dalam kapsid" (opsional).** Engelman 2012 menulis transkripsi balik terjadi setelah *partial uncoating*. Ananth 2024 (hlm 2) menunjukkan kapsid yang membawa kompleks transkripsi balik masuk ke inti. Usulan: tambahkan `\cite{ananth2024spatial}` pada kalimat tersebut. Tidak menambah kunci baru.
5. **📖 yang perlu dibaca (atau kalimatnya dilunakkan):**
   - **Murphy:** kontras brightfield sel mati. Alternatif: sitasi diganti `\cite{eulenberg2017deep,doan2020leukemia}`, yang menunjukkan sel mati/abnormal dapat dikenali dari brightfield.
   - **Altman 1994:** kalimat prioritas FN/FP. Kalimat itu dapat dibiarkan tanpa sitasi sebagai penalaran penulis, karena definisinya sudah disitasi di kalimat sebelumnya.
   - **Brodersen:** frasa multikelas. Dapat diubah menjadi "…; pada klasifikasi multikelas dipakai rata-rata *recall* setiap kelas" tanpa sitasi.
   - **Saito:** garis dasar PRC = proporsi positif.
   - **Lu 2021:** GFP.

## D. Usia pustaka (≤ 20 tahun = terbit 2006 ke atas)

Lewat batas ada **15 kunci**: cox1958, cohen1960, haralick1973, otsu1979, vincent1991, efron1993, altman1994, cortes1995, finzi1997, lindeberg1998, born1999, breiman2001, gorodkin2004, weinberger2005, lichtman2005.

> **Hasil akhir (disetujui pengguna 8 Des):** Finzi, Born, dan Lichtman dihapus; Weinberger 2005 diganti Razooky dkk. 2015 (*Cell* 160(5):990–1001, DOI 10.1016/j.cell.2015.02.009). Yang lewat batas tinggal **11 kunci**, yaitu 10 makalah asal metode ditambah Altman 1994 (sitasinya kini hanya pada kalimat definisi sensitivitas/spesifisitas).

- **Makalah asal metode yang dipakai di skripsi (wajar dipertahankan sebagai pustaka primer):** Cox (regresi logistik), Cohen 1960 (kappa), Haralick (GLCM), Otsu, Vincent (*watershed*), Efron (*bootstrap*), Cortes (SVM), Lindeberg (LoG), Breiman (RF), Gorodkin (MCC multikelas). Aturan kampus berbunyi "sebaiknya", dan mengutip penemu metode adalah praktik baku.
- **Bisa dihapus tanpa mengganti:**
  - Finzi (kalimatnya sudah didukung Siliciano 2011);
  - Born & Wolf (batas Rayleigh juga dibahas Murphy & Davidson 2012, yang sudah ada di daftar);
  - Lichtman (mikroskopi fluoresensi juga dibahas Murphy & Davidson 2012).
- **Perlu keputusan:**
  - **Weinberger 2005:** ~~dasar teori fluktuasi stokastik untuk Model C~~ → **sudah diganti `razooky2015latency`** atas persetujuan pengguna (8 Des). Ketiga sitasi di II.2.1, II.2.4, dan Bab IV ikut diganti.
  - **Altman 1994:** definisi sensitivitas/spesifisitas; boleh dipertahankan sebagai rujukan baku.

## E. Ketersediaan PDF

Diperbarui 8 Des malam: **50 PDF** ada di laptop (`docs/literatur/pdf/<kunci>.pdf`) dan di Drive `papers/pdf/` (nama `NN - <kunci>.pdf` menurut nomor daftar pustaka; folder per bab dihapus 8 Des, lihat `DAFTAR-REFERENSI.md`). Tiga dataset dan satu web (Cytek) tidak perlu PDF. Ada 7 buku; cukup bab yang dirujuk. **Seluruh artikel Bab II kini punya PDF.**

### Daftar unduh: artikel Bab II yang PDF-nya belum ada

**Tidak ada lagi.** Seluruh 50 artikel Bab II sudah punya PDF di laptop (`<kunci>.pdf`) dan di Drive `papers/pdf/` (`NN - <kunci>.pdf`) per 8 Des 2026. Sisanya 3 dataset, 1 web, dan 7 buku yang memang tidak perlu PDF.

| # | Kunci | Penulis (tahun) | Judul | DOI | Gratis | Catatan |
|---|---|---|---|---|---|---|

**Buku (cukup bab yang dirujuk, tidak wajib PDF utuh):** `murphy2012microscopy` Murphy & Davidson (2012) [10.1002/9781118382905](https://doi.org/10.1002/9781118382905); `pawley2006handbook`  (2006) [10.1007/978-0-387-45524-2](https://doi.org/10.1007/978-0-387-45524-2); `alon2019systems` Alon (2019) [10.1201/9780429283321](https://doi.org/10.1201/9780429283321); `hastie2009elements` Hastie dkk. (2009) [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7); `james2013islr` James dkk. (2013) [10.1007/978-1-4614-7138-7](https://doi.org/10.1007/978-1-4614-7138-7); `efron1993bootstrap` Efron & Tibshirani (1993) [10.1007/978-1-4899-4541-9](https://doi.org/10.1007/978-1-4899-4541-9); `cohen2013power` Cohen (2013) [10.4324/9780203771587](https://doi.org/10.4324/9780203771587).

## F. Komentar `% CEK` di Bab II yang terjawab

| Baris | CEK | Hasil |
|---|---|---|
| 15 | "enam kali" Eulenberg | ✅ abstrak: "sixfold reduction in error rate" |
| 16 | 88% Doan | ✅ abstrak: ">88%" |
| 21 | Lippeveld dan Chandrasekaran | ✅ Lippeveld PDF hlm 1; Chandrasekaran abstrak (kalimatnya memang umum) |
| 28 | Rey belum dibaca | ✅ PDF hlm 1 (mahasiswa tetap perlu membaca) |
| 33 | "an arbitrary threshold of 35" | ✅ Ananth PDF hlm 16, persis |
| 36 | 1.806 senyawa | ✅ Lu abstrak: "We screened 1,806 drugs" |
| 99 | Murphy, kontras brightfield | 📖, lihat C.5 |
| 105 | Bentuk persamaan SNR | 📖, cocokkan ke Waters 2009 (bagian *noise*) atau Pawley |
| 121 | TDI | ✅ halaman resmi Cytek sudah cukup |
| 187 | Alon, produksi–degradasi | 📘 bentuk standar dI/dt = k_p − γI |

**Temuan untuk Bab III:** CEK perbesaran 60× terjawab. Shetab 2023 PDF hlm 10: "around 55,000 images were collected per sample at 60x magnification" (ImageStreamX Mark II). Web Cytek: 60x, NA 0,9, piksel 0,3 µm.

## G. Pembaruan setelah PDF diunggah (8 Des malam)

Mahasiswa mengunggah 34 file ke `papers/pdf-bab2/`. Kai mencocokkan semuanya lewat judul/DOI di 3 halaman pertama; dua hasil pindai (Haralick, Altman & Bland) dicek lewat gambar halaman. Hasilnya **32 pustaka berbeda, semuanya benar**, ditambah 2 duplikat: Pincus terunggah dua kali, dan `barteneva-et-al-2012…` sama dengan `barteneva2012ifc.pdf`. Duplikat dibuang ke Trash Drive.

Semua file kini bernama `<kunci>.pdf` di Drive dan di laptop.

**Catatan versi PDF:**
- Basiji 2007 = naskah penulis NIH (nihms29623).
- Meijering 2012 = versi penulis (spm2012).
- Smal 2010 = versi *early access* (nomor halaman 1–30, bukan 282–301).

Isi ketiganya sama dengan versi terbit; jangan mengutip nomor halaman PDF-nya sebagai halaman jurnal.

### Bukti teks lengkap (hlm = halaman PDF)

| Kunci | Klaim | Bukti | Status |
|---|---|---|---|
| eulenberg2017deep | 6× lebih kecil; sel mati terpisah | hlm 1: "sixfold reduction in error rate … boosting on image features"; "separate a subpopulation of dead cells in an unsupervised manner" | ✅ |
| doan2020leukemia | > 88%, brightfield + darkfield | hlm 1 | ✅ |
| chandrasekaran2021profiling | Segmentasi, normalisasi, efek *batch* | hlm 3 (normalisasi), 6 (batch effects), 9 (segmentasi + ekstraksi fitur CellProfiler) | ✅ |
| lu2021latency | 1.806 senyawa; reporter GFP dari promotor HIV | hlm 1: "We screened 1,806 drugs"; hlm 2, Gbr 1: "5'LTR d2GFP IRES tat 3'LTR" | ✅ |
| roberts2017cv | Pembagian mengikuti struktur data | hlm 1: "Block cross-validation … split strategically rather than randomly"; pemblokiran per *random effects* (kelompok) | ✅ |
| briggs2006core | Kapsid dari CA, kerucut | hlm 1: "capsid (CA) domain"; "cone-shaped core" | ✅ |
| elmore2007apoptosis | Mengecil, kromatin padat, inti terfragmentasi, membran menggelembung, badan apoptotik | hlm 1–2: "cell shrinkage and pyknosis"; "Extensive plasma membrane blebbing occurs followed by karyorrhexis and separation of cell fragments into apoptotic bodies" | ✅ |
| kroemer2009classification | Kriteria sel mati NCCD | hlm 3: "a cell should be considered dead when … (1) the cell has lost the integrity of its plasma membrane …"; Tabel 1 hlm 2 | ✅ |
| waters2009accuracy | Kondisi akuisisi; SNR (derau Poisson, gelap, baca) | Abstrak; hlm 2 (Poisson/*shot noise*, SNR); hlm 4–6 (*dark noise*, *read noise*, pengaturan akuisisi) | ✅ |
| basiji2007ifc | Kanal brightfield, darkfield (hamburan samping), fluoresensi per sel | hlm 5: "Channel 1 – blue laser side scatter (darkfield) … Channel 5 – brightfield"; fluoresensi | ✅ |
| doan2018ifc | Citra ribuan sel → analisis otomatis | hlm 1: "hundreds of thousands of single cells within minutes … deep learning" | ✅ |
| meijering2012segmentation | Dari pengambangan hingga metode berbasis model **dan pembelajaran mesin** | hlm 1 (sejarah pengambangan), hlm 5 (*deformable model fitting*). **"Machine learning" tidak ada di makalah ini** | ⚠️ (G.3) |
| vincent1991watershed | Permukaan topografi, cekungan | hlm 1: "topographic reliefs"; "catchment basins"; algoritma *immersion* | ✅ |
| lindeberg1998scale | LoG ternormalisasi skala | hlm 1 (γ-*normalized derivatives*), hlm 9 ("normalized Laplacian", deteksi *blob*) | ✅ |
| smal2010spot | Kinerja bergantung SNR | hlm 1 | ✅ |
| jaqaman2008tracking | Hubungkan objek antarbingkai | hlm 1: "links particles between consecutive frames" | ✅ |
| carpenter2006cellprofiler | CellProfiler menghitung fitur | hlm 1 | ✅ |
| vanderwalt2014skimage | scikit-image | hlm 1 | ✅ |
| pincus2007shape | Soliditas = luas objek / luas *convex hull* | hlm 5: "solidity (the proportion of pixels in the convex hull of the object that are also in the object itself)"; hlm 3: sirkularitas, luas | ✅ (**C.2 ditarik**) |
| haralick1973textural | Fitur tekstur GLCM | PDF pindai hlm 1: "easily computable textural features based on gray-tone spatial dependancies" | ✅ |
| cox1958logistic | Regresi logistik | hlm 2: "the best form seems to be the logistic law … logit" | ✅ |
| breiman2001rf | Suara terbanyak; kepentingan permutasi | hlm 1: "letting them vote for the most popular class"; hlm 19: "values of the mth variable in the out-of-bag examples are randomly permuted … misclassification rate" | ✅ |
| cortes1995svm | Margin lunak | hlm 10: "soft margin classifier"; hlm 1: perluasan ke data yang tidak terpisah tanpa galat | ✅ |
| altmann2010permutation | Distribusi nol lewat permutasi label | hlm 1 | ✅ |
| varma2006bias | CV bersarang | hlm 1 | ✅ |
| leek2010batch | Efek *batch* | hlm 1 | ✅ |
| altman1994sensitivity | (a) Definisi sens./spes. (b) Sensitivitas diutamakan bila FN lebih merugikan | PDF pindai, 1 halaman (BMJ 308:1552). (a) ada. (b) **tidak ada**; makalah ini hanya mendefinisikan dan menghitung | (a) ✅ · (b) ⚠️ (G.4) |
| brodersen2010balanced | (a) Rata-rata sens. dan spes. (b) Multikelas = rata-rata *recall* | Makalah 4 halaman, khusus klasifikasi **biner** (hlm 3: "In binary classification…"). (b) tidak dibahas | (a) ✅ · (b) ⚠️ (G.5) |
| chicco2020mcc | Rentang −1..+1, 0 = acak | hlm 5: "ranges in the interval [−1, +1] … MCC = 0 is the expected value for the [random]…" | ✅ |
| gorodkin2004mcc | MCC K kelas, 0 untuk tebakan acak | hlm 1 (*K-category*); hlm 2 ("correlation coefficient would be zero …") | ✅ |
| fawcett2006roc | (a) Arti probabilistik AUC (b) Rata-rata multikelas tanpa bobot | (a) hlm 8: "equivalent to the probability that the classifier will rank a randomly chosen positive instance higher". (b) hlm 12: Provost & Domingos "summing the AUCs **weighted by the reference class's prevalence**" | (a) ✅ · (b) ⚠️ (C.3) |
| saito2015prc | Garis dasar PRC = proporsi positif | hlm 7: "the baseline of PRC is determined by the ratio of positives (P) and negatives (N) as y = P/(P+N)" | ✅ |

### Usulan perbaikan (versi akhir; menggantikan bagian C)

1. **C.1 Elfimov (Tabel II.1):** tetap seperti usulan.
2. **C.2 Pincus:** **ditarik.** Pincus hlm 5 mendefinisikan soliditas persis seperti di naskah.
3. **C.3 Fawcett:** tetap. Fawcett hlm 12 memakai bobot prevalensi, jadi rata-rata tanpa bobot ditulis sebagai pilihan penelitian sendiri.
4. **G.3 Meijering:** ubah "…hingga metode berbasis model dan pembelajaran mesin" menjadi "…hingga metode berbasis model, seperti *watershed* dan pencocokan model deformabel".
5. **G.4 Altman 1994:** pindahkan `\cite{altman1994sensitivity}` hanya ke kalimat definisi; kalimat prioritas FN/FP ditulis sebagai penalaran penulis tanpa sitasi.
6. **G.5 Brodersen:** "…merata-ratakan sensitivitas dan spesifisitas \cite{brodersen2010balanced}. Pada klasifikasi multikelas, nilai ini diperluas menjadi rata-rata *recall* setiap kelas." (kalimat kedua tanpa sitasi)
7. **C.4 Engelman (opsional)** dan **Murphy (📖, buku)**: tetap seperti usulan bagian C.

**PDF yang masih kurang untuk Bab II (4 artikel):**
- `dechat2008lamins`: gratis di [PMC2732390](https://pmc.ncbi.nlm.nih.gov/articles/PMC2732390/).
- `otsu1979threshold`: DOI [10.1109/TSMC.1979.4310076](https://doi.org/10.1109/TSMC.1979.4310076) (IEEE, akses UGM).
- `cohen1960kappa`: DOI [10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104) (SAGE, akses UGM).
- `lichtman2005fluorescence`: tidak perlu bila usulan hapus (bagian D) disetujui.

**Buku (8):** cukup bab yang dirujuk, tidak wajib.