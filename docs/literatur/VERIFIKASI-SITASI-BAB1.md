# Verifikasi Sitasi Bab I (Pendahuluan)

Diperiksa Kai, 8 Des 2026, terhadap `thesis/bab1-pendahuluan.tex` (versi 8 Des).

**Cara pemeriksaan**
1. **Metadata.** Setiap DOI dicocokkan ke Crossref (artikel) atau DataCite (dataset): judul, tahun, volume, nomor, halaman, dan jumlah penulis.
2. **Isi.** Kalimat di naskah dicocokkan ke sumbernya:
   - **PDF** = teks lengkap yang ada di `docs/literatur/pdf/` (nomor halaman = halaman PDF);
   - **Abstrak** = abstrak dari Europe PMC;
   - **Web** = halaman sumber yang diunduh 8 Des 2026.

**Status:** ✅ didukung · ⚠️ didukung sebagian, kalimat perlu diubah · 📖 didukung abstrak, mahasiswa tetap perlu membaca bagian terkait.

**Hasil:** 25 sitasi, 25 metadata benar (DOI/URL aktif dan sesuai). Isi: 24 ✅, 0 📖, 1 ⚠️.

**Pembaruan 8 Des (sore):** 11 PDF yang diunggah mahasiswa ke Drive `papers/pdf-bab1/` sudah dicocokkan judul/DOI-nya (semua benar) dan disalin ke `docs/literatur/pdf/` dengan nama kunci. Teks lengkap menaikkan Engelman, Lippeveld, dan Rey dari 📖 ke ✅. PDF lokal Bab I: 18 dari 20 artikel. Yang belum ada: **basiji2007ifc** dan **lichtman2005fluorescence** (lihat bagian E).

## A. Tabel verifikasi

| # | Kunci | Dipakai untuk (I.1 kecuali disebut lain) | Metadata | Isi | Bukti |
|---|---|---|---|---|---|
| 1 | unaids2026factsheet | 41,0 juta ODHIV; 1,2 juta infeksi baru; 570 ribu kematian (2025) | ✅ URL aktif | ✅ | Web: "41.0 million … living with HIV in 2025. 1.2 million … newly acquired HIV in 2025. 570 000 … died from AIDS-related illnesses in 2025." |
| 2 | kemenkes2025hiv | ≈564.000 ODHIV (2025); 63% tahu status; 67% ARV; 55% viral load tersupresi | ✅ URL aktif | ✅ | Web, rilis 20 Juni 2025: angka identik dengan naskah |
| 3 | deeks2015hiv | CD4 berkurang bertahap → imun melemah → AIDS | ✅ | ✅ | Abstrak: "Untreated HIV replication causes progressive CD4+ T cell loss … " |
| 4 | engelman2012structural | HIV-1 masuk sel lewat pengikatan protein selubung pada CD4 dan koreseptor | ✅ | ✅ | PDF hlm 1, bagian *Viral entry*: "HIV‑1 primarily infects CD4+ T cells and macrophages. An initial interaction between gp120 and the surface receptor CD4 … exposing the binding site for a second cell surface molecule, typically … CCR5 … Engagement of this co-receptor …" |
| 5 | finzi1997reservoir | Provirus laten bertahan walau pasien diterapi ARV | ✅ | ✅ | Abstrak: "replication-competent virus was routinely recovered from resting CD4+ T lymphocytes" pada pasien HAART |
| 6 | siliciano2011latency | (sama dengan no. 5) | ✅ | ✅ | Abstrak: "latent virus … persists indefinitely even in patients on potent antiretroviral therapy" |
| 7 | doitsh2014pyroptosis | Banyak sel mati, termasuk yang tidak terinfeksi produktif | ✅ (Crossref mencatat 2013 = terbit daring; 2014 = cetak vol. 505, sudah benar) | ✅ | PDF hlm 2: "The remaining >95% of quiescent lymphoid CD4 T-cells die by caspase-1-mediated pyroptosis triggered by abortive viral infection" |
| 8 | cummins2010apoptosis | (sama dengan no. 7) | ✅ | ✅ | PDF hlm 1: "programmed cell death in uninfected, so called 'bystander', cells" |
| 9 | weinberger2005stochastic | Ekspresi gen HIV berfluktuasi stokastik pada genom virus yang sama → keadaan sel berbeda | ✅ | ✅ | Abstrak: "clonal populations derived from single proviral integrations simultaneously exhibiting very high and near zero GFP expression" |
| 10 | basiji2007ifc | *Flow cytometry* tidak menghasilkan citra; IFC menggabungkan laju FC dengan citra mikroskop | ✅ | ✅ | Abstrak: IFC "combines the statistical power … of standard flow cytometry with the spatial resolution … of digital microscopy" |
| 11 | barteneva2012ifc | (sama dengan no. 10) | ✅ (Crossref hanya memuat judul utama; subjudul di bib benar) | ✅ | Abstrak: IFC "identifying collected events by their real images", dibandingkan dengan FC |
| 12 | lichtman2005fluorescence | Mikroskopi fluoresensi menampilkan letak molekul berpenanda fluoresen | ✅ | ✅ | Abstrak: ulasan prinsip eksitasi/emisi fluorofor dan cara kerja mikroskop fluoresensi |
| 13 | elfimov2025ifchiv | IFC telah dimanfaatkan dalam riset HIV | ✅ | ✅ | Abstrak: "This article focuses on … imaging flow cytometry, which is particularly useful for studying HIV" |
| 14 | caicedo2017profiling | Citra memuat ukuran, bentuk, intensitas, tekstur, **serta jumlah dan letak sinyal virus** | ✅ | ⚠️ | PDF hlm 3 mendukung fitur bentuk, intensitas, tekstur, serta "counts and spatial relationships". **"Sinyal virus" tidak ada di Caicedo** (ulasan umum). Lihat usulan perbaikan 1. |
| 15 | ananth2024spatial | Letak titik kapsid di dalam/luar batas inti dikurasi manual | ✅ | ✅ | PDF hlm 16 (STAR Methods): "fluorescent spots inside the boundaries of the nuclear envelope (defined by lamin B1 staining) … were manually curated in each Z-plane" |
| 16 | kapoor2023leakage | Data uji dari percobaan/donor yang sama → kinerja terlalu optimistis karena kebocoran | ✅ | ✅ | Abstrak: kebocoran ditemukan di 17 bidang dan 294 makalah, "leading to wildly overoptimistic conclusions" |
| 17 | blasi2016labelfree | Prediksi fase siklus sel dari brightfield dan darkfield tanpa pewarna | ✅ | ✅ | PDF hlm 1–2: judul "Label-free cell cycle analysis …"; "segment the cells in the brightfield images without the need for any stains" |
| 18 | hennig2017ifcml | Alur analisis terbuka berbasis fitur CellProfiler dan ML | ✅ | ✅ | Abstrak: "pipeline using open-source software … CellProfiler … machine learning" |
| 19 | lippeveld2020wbc | Klasifikasi jenis sel darah putih tanpa pewarna | ✅ (terbit daring 2019, volume 97 tahun 2020, sudah benar) | ✅ | PDF hlm 1: "Classification of Human White Blood Cells Using Machine Learning for Stain-Free Imaging Flow Cytometry"; "stain-free measurements originate from the brightfield and darkfield image channels"; delapan jenis sel darah putih, ImageStream-X MK II. **Mahasiswa tetap perlu membaca sebelum sidang.** |
| 20 | shetab2023scifai | Profil sinaps imunologis dengan fitur citra IFC dan ML yang dapat dijelaskan | ✅ | ✅ | PDF hlm 1–3: judul; "interpretable features combined with explainable classifiers" |
| 21 | rey2021temnet | DL untuk klasifikasi morfologi virion pada citra mikroskop elektron | ✅ | ✅ | PDF hlm 1: RCNN "capable of identifying, segmenting and classifying HIV-1 virions at different stages of maturation and morphogenesis … 80.0% mean Average Precision" pada mikrograf TEM. **Mahasiswa tetap perlu membaca sebelum sidang.** |
| 22 | shao2024hivtarget | DL untuk menghitung sel target HIV pada jaringan | ✅ | ✅ | PDF hlm 1: StarDist menghitung sel CD3/CD4/CCR5 di jaringan kulup; "comparable to manual counting" |
| 23 | ananth2024dataset | Citra fluoresensi sel T CD4 primer terpapar HIV-1 (I.1, I.3) | ✅ DataCite | ✅ | Data pendamping Ananth 2024 |
| 24 | lu2022dataset | Time-lapse sel Jurkat dengan sirkuit gen HIV dan reporter GFP | ✅ DataCite | ✅ | Judul dataset: "… Single T-Cells Infected with a Minimal HIV Feedback Circuit …" |
| 25 | essig2022dataset | Brightfield IFC sel T CD4 memori hidup/mati **dari donor sehat** | ✅ DataCite | ✅ | Deskripsi DataCite dan Shetab 2023 (Metode): "human memory CD4+ T cells were isolated from PBMCs of nine healthy human donors"; ImageStreamX Mark II; pewarnaan Live/Dead |

## B. Usulan perbaikan naskah (belum diterapkan; menunggu persetujuan)

1. **Caicedo (⚠️), I.1 paragraf 4.** "Sinyal virus" bukan isi Caicedo. Usulan:
   > Citra tersebut memuat besaran fisis yang dapat diukur, yaitu ukuran dan bentuk sel atau inti, sebaran intensitas, tekstur, serta jumlah dan letak objek di dalam sel \cite{caicedo2017profiling}, misalnya titik kapsid virus \cite{ananth2024spatial}.
2. **Kalimat tanpa sitasi, I.1 paragraf 5:** "Cara ini lambat untuk jumlah sel yang besar dan hasilnya bergantung pada pengamat." Hennig 2017 mendukungnya langsung (abstrak: "performed in a highly manual and subjective manner … not scalable"). Usulan: tambahkan `\cite{hennig2017ifcml}`.
3. **Kalimat tanpa sitasi, I.1 paragraf 3:** "Selama ini, keadaan sel T CD4 pada infeksi HIV umumnya diukur dengan *flow cytometry* …". Sitasi Basiji/Barteneva di akhir paragraf hanya menopang kalimat terakhir. Usulan: pindahkan Barteneva ke kalimat pertama, atau tambahkan rujukan flow cytometry HIV yang sudah dibaca (Elfimov 2025 juga membahas FC dalam riset HIV).

## C. Yang tetap perlu kamu lakukan sendiri
- **Baca bagian yang dirujuk** untuk Lippeveld 2020 dan Rey 2021 (PDF sudah ada di `docs/literatur/pdf/`), lalu hapus komentar `% CEK` di Bab II.
- **Unduh 2 PDF yang belum ada** (bagian E).
- **Konfirmasi ke Kai** per baris (`kunci → OK`), supaya entri dipindah dari `refs-kandidat.bib` ke `refs.bib`.

## D. Temuan sampingan untuk bab lain
- **Bab III butir CEK #11:** "sel T CD4 memori" dan "ImageStreamX Mark II" **terkonfirmasi** dari Shetab 2023 (Metode) dan deskripsi DataCite. Perbesaran 60× belum dicek.
- **Bab II Tabel II.1:** Elfimov 2025 ditulis "Belum ada pengklasifikasi kondisi sel berbasis ML", padahal abstraknya menyebut IFC "can be combined with machine learning". Teks lengkap (hlm 4) hanya **mengutip** contoh ML dari bidang lain (Hennig dkk., klasifikasi fase siklus sel Jurkat). Elfimov sendiri tidak membangun pengklasifikasi untuk sel HIV. Klaim bisa dipertahankan bila dirumuskan: "Ulasan; ML disebut sebagai peluang, belum ada pengklasifikasi kondisi sel terinfeksi HIV."
- **Bug `scripts/pustaka_checklist.py` sudah diperbaiki (8 Des).** Skrip membaca `\%` (misalnya "63\%") sebagai awal komentar, sehingga sitasi sesudahnya terlewat. Setelah perbaikan, daftar periksa memuat **69 pustaka** (sebelumnya 66), termasuk `kemenkes2025hiv`.

## E. Berkas PDF Bab I

| File di Drive `papers/pdf-bab1/` | Teridentifikasi sebagai | Salinan lokal | Catatan |
|---|---|---|---|
| nrdp.2015.35.pdf | Deeks 2015, Nat Rev Dis Primers 1:15035 | deeks2015hiv.pdf | Versi terbit. Hlm 1: "HIV causes progressive loss of CD4+ T cells" |
| nrmicro2747.pdf | Engelman & Cherepanov 2012, Nat Rev Microbiol 10:279 | engelman2012structural.pdf | Versi terbit |
| Identification_of_a_reservoir_.pdf | Finzi dkk. 1997, Science 278:1295 | finzi1997reservoir.pdf | **Hasil pindai** (teks tidak bisa dicari). Judul, penulis, dan halaman 1295 dicek dari gambar halaman |
| a007096.full.pdf | Siliciano & Greene 2011, CSH Perspect Med | siliciano2011latency.pdf | Versi terbit. Hlm 1: "persists indefinitely even in patients on potent antiretroviral therapy" |
| 0608002.pdf | Weinberger dkk. 2005, Cell 122:169 | weinberger2005stochastic.pdf | **Naskah penulis (preprint arXiv q-bio/0608002), bukan versi terbit Cell.** Isinya cukup untuk verifikasi (hlm 2 dan 9), tapi jangan kutip nomor halaman PDF ini sebagai halaman jurnal |
| barteneva-et-al-2012-…pdf | Barteneva dkk. 2012, J Histochem Cytochem 60:723 | barteneva2012ifc.pdf | Versi terbit. Hlm 6: tabel perbandingan FC vs IFC (brightfield) |
| mps-08-00014.pdf | Elfimov dkk. 2025, Methods Protoc 8:14 | elfimov2025ifchiv.pdf | Versi terbit |
| showPdf.pdf | Kapoor & Narayanan 2023, Patterns 4:100804 | kapoor2023leakage.pdf | Versi terbit. Hlm 5: L3.2 "nonindependence between training and test samples"; contoh "same patient" |
| main.pdf | Hennig dkk. 2017, Methods 112:201 | hennig2017ifcml.pdf | Versi terbit. Hlm 1: "highly manual and subjective manner … not scalable" (untuk usulan B.2) |
| Cytometry Pt A - 2019 - Lippeveld …pdf | Lippeveld dkk. 2020, Cytometry A 97:308 | lippeveld2020wbc.pdf | Versi terbit |
| j.csbj.2021.10.001.pdf | Rey dkk. 2021, CSBJ 19:5688–5700 | rey2021temnet.pdf | Versi terbit |

**Belum ada PDF (perlu diunduh):**
- `basiji2007ifc`: Basiji dkk. 2007, "Cellular image analysis and imaging by flow cytometry", *Clin Lab Med* 27(3):653–670, DOI 10.1016/j.cll.2007.05.008.
- `lichtman2005fluorescence`: Lichtman & Conchello 2005, "Fluorescence microscopy", *Nat Methods* 2(12):910–919, DOI 10.1038/nmeth817.

**Tidak perlu PDF:** unaids2026factsheet dan kemenkes2025hiv (sumber web, sudah dicek), serta ananth2024dataset, lu2022dataset, dan essig2022dataset (dataset, sudah dicek lewat DataCite).

## F. Usia pustaka (panduan kampus: sebaiknya ≤ 20 tahun, yaitu terbit 2006 atau sesudahnya)

Lewat batas ada 3 pustaka: finzi1997reservoir (29 th), weinberger2005stochastic (21 th), dan lichtman2005fluorescence (21 th). Opsi untuk masing-masing:
- **Finzi:** hapus. Kalimatnya sudah didukung Siliciano 2011.
- **Weinberger:** ganti atau dampingi dengan Razooky dkk. 2015, *Cell* 160:990–1001, DOI 10.1016/j.cell.2015.02.009. Metadata sudah dicek di Crossref; isinya belum dibaca.
- **Lichtman:** ganti dengan Sanderson dkk. 2014, *Cold Spring Harb Protoc* pdb.top071795, DOI 10.1101/pdb.top071795. Metadata sudah dicek di Crossref; isinya belum dibaca.

## G. Keputusan mahasiswa (8 Des): Bab I diringkas menjadi 15 artikel

Lima artikel dihapus dari teks Bab I:
- **finzi1997reservoir**: kalimat laten tetap disitasi Siliciano 2011.
- **weinberger2005stochastic**: kalimat fluktuasi stokastik dihapus dari Bab I; topik ini tetap dibahas di II.2.1.
- **basiji2007ifc**: dua kalimat FC/IFC kini hanya disitasi Barteneva 2012.
- **lichtman2005fluorescence**: kalimatnya ditulis ulang menjadi "…misalnya kapsid virus dan lamina inti sel \cite{ananth2024spatial}" (Ananth PDF hlm 16: pewarnaan lamin B1 dan titik kapsid fluoresen).
- **cummins2010apoptosis** (pilihan Kai sebagai penghapusan ke-5, karena kalimatnya juga didukung Doitsh 2014).

Bab I sekarang memuat 20 sitasi: 2 web, 3 dataset, dan 15 artikel, yang semuanya punya PDF lokal dan semuanya ≤ 20 tahun. Kelima kunci di atas **masih dipakai di Bab II** (dan Weinberger juga di Bab IV), sehingga masih muncul di Daftar Pustaka. Keputusannya menunggu verifikasi Bab II.

## H. Verifikasi akhir 20 sitasi Bab I (8 Des, teks lengkap)

Setiap kalimat dicocokkan ke teks lengkap PDF (nomor halaman = halaman PDF), ke DataCite/README untuk dataset, atau ke halaman web resmi. Status **Lolos** berarti entrinya sudah dipindah dari `refs-kandidat.bib` ke `refs.bib` atas keputusan mahasiswa.

| # | Kunci | Klaim di Bab I | Bukti | Status |
|---|---|---|---|---|
| 1 | unaids2026factsheet | 41,0 jt ODHIV; 1,2 jt infeksi baru; 570 rb kematian (2025) | Fact sheet UNAIDS, angka identik | Lolos |
| 2 | kemenkes2025hiv | ≈564.000 ODHIV; 63%/67%/55% | Rilis Kemenkes 20 Juni 2025, angka identik | Lolos |
| 3 | deeks2015hiv | CD4 berkurang bertahap → imun melemah → AIDS | hlm 1: "progressive loss of CD4+ T cells … profound immunodeficiency … define AIDS" | Lolos |
| 4 | engelman2012structural | Masuk sel lewat ikatan protein selubung ke CD4 dan koreseptor | hlm 1: gp120–CD4, lalu CCR5, "Engagement of this co-receptor" | Lolos |
| 5 | siliciano2011latency | Provirus laten bertahan walau diterapi ARV | hlm 1: "persists indefinitely even in patients on potent antiretroviral therapy" | Lolos |
| 6 | doitsh2014pyroptosis | Banyak sel mati, termasuk yang tidak terinfeksi produktif | hlm 2: ">95% of quiescent lymphoid CD4 T-cells die by … pyroptosis triggered by abortive viral infection" | Lolos |
| 7 | barteneva2012ifc | FC cepat tapi tanpa citra; IFC = laju FC + citra, termasuk brightfield | hlm 2: "IFC combines the statistical advantage of FC with the ability to identify each event based on a real image"; hlm 6 tabel: brightfield FC "No", IFC "Yes" | Lolos |
| 8 | ananth2024spatial (a) | Mikroskopi fluoresensi: kapsid virus dan lamina inti | hlm 4: overlay "HIV-1 CA (cyan) … lamin B1 (blue)" | Lolos |
| 9 | ananth2024spatial (b) | Titik kapsid di dalam/luar inti dikurasi manual | hlm 16: "manually curated in each Z-plane" | (kunci sama dengan no. 8) |
| 10 | elfimov2025ifchiv | IFC dimanfaatkan dalam riset HIV | hlm 1: "imaging flow cytometry, which is particularly useful for studying HIV" | Lolos |
| 11 | caicedo2017profiling | Ukuran, bentuk, intensitas, tekstur, **jumlah dan letak sinyal virus** | hlm 1–3: bentuk, intensitas, tekstur, "counts and spatial relationships among cells". **"Sinyal virus" tidak ada.** | **Belum lolos** (perlu usulan B.1) |
| 12 | kapoor2023leakage | Uji pada percobaan/donor yang sama → terlalu optimistis | hlm 5: L3.2 "Nonindependence between training and test samples"; hlm 1: "overoptimistic results" | Lolos |
| 13 | blasi2016labelfree | Fase siklus sel dari brightfield dan darkfield tanpa pewarna | hlm 1: "brightfield and the typically ignored darkfield images … avoiding … fluorescent stains" | Lolos |
| 14 | hennig2017ifcml | Alur terbuka berbasis fitur CellProfiler dan ML | hlm 1: judul "An open-source solution … using machine learning"; data diimpor "into the open-source software CellProfiler" | Lolos |
| 15 | lippeveld2020wbc | Klasifikasi jenis sel darah putih tanpa pewarna | hlm 1: judul "… White Blood Cells Using Machine Learning for Stain-Free Imaging Flow Cytometry" | Lolos |
| 16 | shetab2023scifai | Sinaps imunologis, fitur citra IFC, ML yang dapat dijelaskan | hlm 1: judul "Explainable machine learning for profiling the immunological synapse"; scifAI untuk data IFC | Lolos |
| 17 | rey2021temnet | DL mengklasifikasi morfologi virion pada citra mikroskop elektron | hlm 1: RCNN "classifying HIV-1 virions at different stages of maturation and morphogenesis", TEM | Lolos |
| 18 | shao2024hivtarget | DL menghitung sel target HIV di jaringan | hlm 1: StarDist (deep learning) menghitung sel CD3/CD4/CCR5 pada jaringan kulup | Lolos |
| 19 | ananth2024dataset | Citra fluoresensi sel T CD4 primer terpapar HIV-1; heiDATA | DataCite: publisher heiDATA; judul "… post-entry steps in resting CD4 T cells [data]" | Lolos |
| 20 | lu2022dataset | Time-lapse sel Jurkat, sirkuit gen HIV, reporter GFP; Illinois Data Bank | DataCite: "time-lapse fluorescence microscopy image set obtained from a Jurkat T-cell line, infected with a minimal HIV gene circuit"; "reporter dynamics"; kanal GFP dari README (`docs/DATASET-KANDIDAT.md` baris 140) | Lolos |
| 21 | essig2022dataset | Brightfield IFC sel T CD4 memori hidup/mati, donor sehat; Dryad | DataCite: publisher Dryad; Shetab 2023 Metode: "nine healthy human donors", memory CD4+ T cells, ImageStreamX Mark II | Lolos |

**Hasil:** 20 kunci, 19 lolos dan dipindah ke `refs.bib`, 1 belum lolos (caicedo2017profiling). Naskah dikompilasi ulang (110 hlm), Daftar Pustaka tidak berubah.

### Pembaruan: perbaikan B.1–B.3 diterapkan (disetujui mahasiswa, 8 Des) → Bab I 20/20 lolos
1. **Caicedo (B.1):** "…serta jumlah dan letak objek di dalam sel \cite{caicedo2017profiling}, misalnya titik kapsid virus \cite{ananth2024spatial}." Bukti Caicedo hlm 3: "subcellular structures … (for example, speckles within a nucleus or distances between the nucleus and individual cytoplasmic vesicles)". Status: **Lolos**, dan entrinya dipindah ke `refs.bib`.
2. **Hennig (B.2):** `\cite{hennig2017ifcml}` ditambahkan pada "…bergantung pada pengamat". Bukti hlm 1: "highly manual and subjective manner … not scalable".
3. **Paragraf *flow cytometry* (B.3):** bentuk akhirnya berbeda dari usulan awal. Kalimat pertama ("…umumnya diukur dengan *flow cytometry*") kini disitasi **Elfimov 2025**, bukan Barteneva, karena Barteneva tidak khusus HIV. Bukti Elfimov hlm 4–5: dalam riset HIV, "Flow cytometry is a powerful tool for studying these cell populations because it can analyze tens of thousands of cells quickly. However … Without imaging, it is hard to confirm where specific signals come from, determine the exact location of fluorescent markers…". Kalimat penutup paragraf kini `\cite{barteneva2012ifc,elfimov2025ifchiv}`.

Ketiga perbaikan tidak menambah kunci baru. Bab I tetap memuat 20 kunci (2 web, 3 dataset, 15 artikel), dan **semuanya sudah ada di `refs.bib`**.
