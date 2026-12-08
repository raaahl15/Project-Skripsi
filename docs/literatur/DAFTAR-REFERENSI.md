# Daftar Referensi

> **Status per 8 Des 2026.** Pustaka yang **lolos verifikasi** (isi dicocokkan ke PDF/abstrak/web, bukti per halaman di `docs/literatur/VERIFIKASI-SITASI-BAB<n>.md`) ada di `thesis/refs.bib`. `refs-kandidat.bib` sudah ditutup (arsip: `docs/literatur/arsip/`).
> PDF disimpan dengan nama `<kunci>.pdf` di laptop (`docs/literatur/pdf/`). Di Drive, sejak 8 Des 2026 semuanya ada dalam **satu** folder `Project-Skripsi/papers/pdf/` dengan nama `NN - <kunci>.pdf`, dengan NN = nomor daftar pustaka naskah; folder per bab (`pdf-bab1/`, `pdf-bab2/`, `pdf-bab3/`) sudah dihapus. Daftar lengkapnya ada di bagian berikut; kolom "PDF di Drive" pada tabel per bab di bawahnya hanya menandai bab mana yang memakai pustaka itu.
> - **Bab I:** 20 sitasi, 20 lolos.
> - **Bab II:** 61 sitasi, 61 lolos. PDF lengkap: 50/50 artikel; sisanya 3 dataset, 1 web, 7 buku.
> - **Bab III-V + lampiran:** 18 sitasi, 18 lolos (2 baru: pedregosa2011sklearn, hamamatsu2026flash4). Bukti di `VERIFIKASI-SITASI-BAB3-5.md`.
> - **Seluruh naskah: 65 pustaka** (sama dengan jumlah entri daftar pustaka di PDF), **65 lolos**, **0 komentar `% CEK`**. Chandrasekaran 2021 dan Cox 1958 dihapus 8 Des karena mubazir.
> 
> Bagian "Kelompok 1–5" di bawah adalah daftar kandidat awal (28 Nov). Kolom "Dibaca" di sana tidak lagi dipakai; status terkini ada di ceklis per bab.

<!-- MASTER-PDF:MULAI -->
## Daftar PDF menurut Nomor Daftar Pustaka

Nomor mengikuti urutan `\bibitem` pada daftar pustaka naskah (`thesis/main.bbl`), yaitu nomor
yang tampil dalam kurung siku di teks. Di Drive semua PDF ada dalam **satu** folder
`Project-Skripsi/papers/pdf/` dengan nama `NN - <kunci>.pdf`. Di laptop namanya tetap
`<kunci>.pdf` (`docs/literatur/pdf/`) karena dipakai `scripts/pustaka_checklist.py`.
Nomor tanpa berkas adalah pustaka tanpa PDF (web, dataset, buku).

Tabel ini dibuat ulang dengan `scripts/daftar_pdf_pustaka.py` (jalankan setelah naskah
dikompilasi ulang, karena nomor dapat bergeser).

| No. dafpus | Kunci | Penulis (tahun) | Jenis | DOI / URL | Berkas di `papers/pdf/` |
|---|---|---|---|---|---|
| 01 | `unaids2026factsheet` | UNAIDS (2026) | web | [www.unaids.org/en/resources/fact-sheet](https://www.unaids.org/en/resources/fact-sheet) | — |
| 02 | `kemenkes2025hiv` | Kementerian Kesehatan Republik Indonesia (2025) | web | [kemkes.go.id/id/berani-tes-berani-lindungi-diri-](https://kemkes.go.id/id/berani-tes-berani-lindungi-diri-kemenkes-targetkan-eliminasi-hiv-dan-ims-tahun-2030) | — |
| 03 | `deeks2015hiv` | Deeks dkk. (2015) | artikel | [10.1038/nrdp.2015.35](https://doi.org/10.1038/nrdp.2015.35) | `03 - deeks2015hiv.pdf` |
| 04 | `engelman2012structural` | Engelman & Cherepanov (2012) | artikel | [10.1038/nrmicro2747](https://doi.org/10.1038/nrmicro2747) | `04 - engelman2012structural.pdf` |
| 05 | `siliciano2011latency` | Siliciano & Greene (2011) | artikel | [10.1101/cshperspect.a007096](https://doi.org/10.1101/cshperspect.a007096) | `05 - siliciano2011latency.pdf` |
| 06 | `doitsh2014pyroptosis` | Doitsh dkk. (2014) | artikel | [10.1038/nature12940](https://doi.org/10.1038/nature12940) | `06 - doitsh2014pyroptosis.pdf` |
| 07 | `elfimov2025ifchiv` | Elfimov dkk. (2025) | artikel | [10.3390/mps8010014](https://doi.org/10.3390/mps8010014) | `07 - elfimov2025ifchiv.pdf` |
| 08 | `barteneva2012ifc` | Barteneva dkk. (2012) | artikel | [10.1369/0022155412453052](https://doi.org/10.1369/0022155412453052) | `08 - barteneva2012ifc.pdf` |
| 09 | `ananth2024spatial` | Ananth dkk. (2024) | artikel | [10.1016/j.celrep.2024.113941](https://doi.org/10.1016/j.celrep.2024.113941) | `09 - ananth2024spatial.pdf` |
| 10 | `caicedo2017profiling` | Caicedo dkk. (2017) | artikel | [10.1038/nmeth.4397](https://doi.org/10.1038/nmeth.4397) | `10 - caicedo2017profiling.pdf` |
| 11 | `hennig2017ifcml` | Hennig dkk. (2017) | artikel | [10.1016/j.ymeth.2016.08.018](https://doi.org/10.1016/j.ymeth.2016.08.018) | `11 - hennig2017ifcml.pdf` |
| 12 | `kapoor2023leakage` | Kapoor & Narayanan (2023) | artikel | [10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804) | `12 - kapoor2023leakage.pdf` |
| 13 | `blasi2016labelfree` | Blasi dkk. (2016) | artikel | [10.1038/ncomms10256](https://doi.org/10.1038/ncomms10256) | `13 - blasi2016labelfree.pdf` |
| 14 | `lippeveld2020wbc` | Lippeveld dkk. (2020) | artikel | [10.1002/cyto.a.23920](https://doi.org/10.1002/cyto.a.23920) | `14 - lippeveld2020wbc.pdf` |
| 15 | `shetab2023scifai` | Shetab Boushehri dkk. (2023) | artikel | [10.1038/s41467-023-43429-2](https://doi.org/10.1038/s41467-023-43429-2) | `15 - shetab2023scifai.pdf` |
| 16 | `rey2021temnet` | Rey dkk. (2021) | artikel | [10.1016/j.csbj.2021.10.001](https://doi.org/10.1016/j.csbj.2021.10.001) | `16 - rey2021temnet.pdf` |
| 17 | `shao2024hivtarget` | Shao dkk. (2024) | artikel | [10.1038/s41598-024-52613-3](https://doi.org/10.1038/s41598-024-52613-3) | `17 - shao2024hivtarget.pdf` |
| 18 | `ananth2024dataset` | Ananth (2024) | dataset | [10.11588/DATA/MUXYRY](https://doi.org/10.11588/DATA/MUXYRY) | — |
| 19 | `lu2022dataset` | Lu dkk. (2022) | dataset | [10.13012/B2IDB-8103861_V1](https://doi.org/10.13012/B2IDB-8103861_V1) | — |
| 20 | `essig2022dataset` | Essig dkk. (2022) | dataset | [10.5061/dryad.ht76hdrk7](https://doi.org/10.5061/dryad.ht76hdrk7) | — |
| 21 | `eulenberg2017deep` | Eulenberg dkk. (2017) | artikel | [10.1038/s41467-017-00623-3](https://doi.org/10.1038/s41467-017-00623-3) | `21 - eulenberg2017deep.pdf` |
| 22 | `doan2020leukemia` | Doan dkk. (2020) | artikel | [10.1002/cyto.a.23987](https://doi.org/10.1002/cyto.a.23987) | `22 - doan2020leukemia.pdf` |
| 23 | `lu2021latency` | Lu dkk. (2021) | artikel | [10.1073/pnas.2012191118](https://doi.org/10.1073/pnas.2012191118) | `23 - lu2021latency.pdf` |
| 24 | `roberts2017cv` | Roberts dkk. (2017) | artikel | [10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881) | `24 - roberts2017cv.pdf` |
| 25 | `briggs2006core` | Briggs dkk. (2006) | artikel | [10.1016/j.str.2005.09.010](https://doi.org/10.1016/j.str.2005.09.010) | `25 - briggs2006core.pdf` |
| 26 | `razooky2015latency` | Razooky dkk. (2015) | artikel | [10.1016/j.cell.2015.02.009](https://doi.org/10.1016/j.cell.2015.02.009) | `26 - razooky2015latency.pdf` |
| 27 | `cummins2010apoptosis` | Cummins & Badley (2010) | artikel | [10.1038/cddis.2010.77](https://doi.org/10.1038/cddis.2010.77) | `27 - cummins2010apoptosis.pdf` |
| 28 | `elmore2007apoptosis` | Elmore (2007) | artikel | [10.1080/01926230701320337](https://doi.org/10.1080/01926230701320337) | `28 - elmore2007apoptosis.pdf` |
| 29 | `kroemer2009classification` | Kroemer dkk. (2009) | artikel | [10.1038/cdd.2008.150](https://doi.org/10.1038/cdd.2008.150) | `29 - kroemer2009classification.pdf` |
| 30 | `dechat2008lamins` | Dechat dkk. (2008) | artikel | [10.1101/gad.1652708](https://doi.org/10.1101/gad.1652708) | `30 - dechat2008lamins.pdf` |
| 31 | `murphy2012microscopy` | Murphy & Davidson (2012) | buku | [10.1002/9781118382905](https://doi.org/10.1002/9781118382905) | — |
| 32 | `pawley2006handbook` | (2006) | buku | [10.1007/978-0-387-45524-2](https://doi.org/10.1007/978-0-387-45524-2) | — |
| 33 | `waters2009accuracy` | Waters (2009) | artikel | [10.1083/jcb.200903097](https://doi.org/10.1083/jcb.200903097) | `33 - waters2009accuracy.pdf` |
| 34 | `basiji2007ifc` | Basiji dkk. (2007) | artikel | [10.1016/j.cll.2007.05.008](https://doi.org/10.1016/j.cll.2007.05.008) | `34 - basiji2007ifc.pdf` |
| 35 | `doan2018ifc` | Doan dkk. (2018) | artikel | [10.1016/j.tibtech.2017.12.008](https://doi.org/10.1016/j.tibtech.2017.12.008) | `35 - doan2018ifc.pdf` |
| 36 | `cytek2026imagestream` | Cytek Biosciences (2026) | web | [www.cytekbio.com/pages/imagestream](https://www.cytekbio.com/pages/imagestream) | — |
| 37 | `meijering2012segmentation` | Meijering (2012) | artikel | [10.1109/msp.2012.2204190](https://doi.org/10.1109/msp.2012.2204190) | `37 - meijering2012segmentation.pdf` |
| 38 | `otsu1979threshold` | Otsu (1979) | artikel | [10.1109/tsmc.1979.4310076](https://doi.org/10.1109/tsmc.1979.4310076) | `38 - otsu1979threshold.pdf` |
| 39 | `vincent1991watershed` | Vincent & Soille (1991) | artikel | [10.1109/34.87344](https://doi.org/10.1109/34.87344) | `39 - vincent1991watershed.pdf` |
| 40 | `lindeberg1998scale` | Lindeberg (1998) | artikel | [10.1023/a:1008045108935](https://doi.org/10.1023/a:1008045108935) | `40 - lindeberg1998scale.pdf` |
| 41 | `smal2010spot` | Smal dkk. (2010) | artikel | [10.1109/tmi.2009.2025127](https://doi.org/10.1109/tmi.2009.2025127) | `41 - smal2010spot.pdf` |
| 42 | `jaqaman2008tracking` | Jaqaman dkk. (2008) | artikel | [10.1038/nmeth.1237](https://doi.org/10.1038/nmeth.1237) | `42 - jaqaman2008tracking.pdf` |
| 43 | `carpenter2006cellprofiler` | Carpenter dkk. (2006) | artikel | [10.1186/gb-2006-7-10-r100](https://doi.org/10.1186/gb-2006-7-10-r100) | `43 - carpenter2006cellprofiler.pdf` |
| 44 | `vanderwalt2014skimage` | van der Walt dkk. (2014) | artikel | [10.7717/peerj.453](https://doi.org/10.7717/peerj.453) | `44 - vanderwalt2014skimage.pdf` |
| 45 | `pincus2007shape` | Pincus & Theriot (2007) | artikel | [10.1111/j.1365-2818.2007.01799.x](https://doi.org/10.1111/j.1365-2818.2007.01799.x) | `45 - pincus2007shape.pdf` |
| 46 | `haralick1973textural` | Haralick dkk. (1973) | artikel | [10.1109/tsmc.1973.4309314](https://doi.org/10.1109/tsmc.1973.4309314) | `46 - haralick1973textural.pdf` |
| 47 | `alon2019systems` | Alon (2019) | buku | [10.1201/9780429283321](https://doi.org/10.1201/9780429283321) | — |
| 48 | `hastie2009elements` | Hastie dkk. (2009) | buku | [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7) | — |
| 49 | `james2013islr` | James dkk. (2013) | buku | [10.1007/978-1-4614-7138-7](https://doi.org/10.1007/978-1-4614-7138-7) | — |
| 50 | `breiman2001rf` | Breiman (2001) | artikel | [10.1023/a:1010933404324](https://doi.org/10.1023/a:1010933404324) | `50 - breiman2001rf.pdf` |
| 51 | `cortes1995svm` | Cortes & Vapnik (1995) | artikel | [10.1007/bf00994018](https://doi.org/10.1007/bf00994018) | `51 - cortes1995svm.pdf` |
| 52 | `altmann2010permutation` | Altmann dkk. (2010) | artikel | [10.1093/bioinformatics/btq134](https://doi.org/10.1093/bioinformatics/btq134) | `52 - altmann2010permutation.pdf` |
| 53 | `varma2006bias` | Varma & Simon (2006) | artikel | [10.1186/1471-2105-7-91](https://doi.org/10.1186/1471-2105-7-91) | `53 - varma2006bias.pdf` |
| 54 | `leek2010batch` | Leek dkk. (2010) | artikel | [10.1038/nrg2825](https://doi.org/10.1038/nrg2825) | `54 - leek2010batch.pdf` |
| 55 | `efron1993bootstrap` | Efron & Tibshirani (1993) | buku | [10.1007/978-1-4899-4541-9](https://doi.org/10.1007/978-1-4899-4541-9) | — |
| 56 | `altman1994sensitivity` | Altman & Bland (1994) | artikel | [10.1136/bmj.308.6943.1552](https://doi.org/10.1136/bmj.308.6943.1552) | `56 - altman1994sensitivity.pdf` |
| 57 | `brodersen2010balanced` | Brodersen dkk. (2010) | dataset | [10.1109/icpr.2010.764](https://doi.org/10.1109/icpr.2010.764) | `57 - brodersen2010balanced.pdf` |
| 58 | `chicco2020mcc` | Chicco & Jurman (2020) | artikel | [10.1186/s12864-019-6413-7](https://doi.org/10.1186/s12864-019-6413-7) | `58 - chicco2020mcc.pdf` |
| 59 | `gorodkin2004mcc` | Gorodkin (2004) | artikel | [10.1016/j.compbiolchem.2004.09.006](https://doi.org/10.1016/j.compbiolchem.2004.09.006) | `59 - gorodkin2004mcc.pdf` |
| 60 | `fawcett2006roc` | Fawcett (2006) | artikel | [10.1016/j.patrec.2005.10.010](https://doi.org/10.1016/j.patrec.2005.10.010) | `60 - fawcett2006roc.pdf` |
| 61 | `saito2015prc` | Saito & Rehmsmeier (2015) | artikel | [10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432) | `61 - saito2015prc.pdf` |
| 62 | `cohen1960kappa` | Cohen (1960) | artikel | [10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104) | `62 - cohen1960kappa.pdf` |
| 63 | `cohen2013power` | Cohen (2013) | buku | [10.4324/9780203771587](https://doi.org/10.4324/9780203771587) | — |
| 64 | `pedregosa2011sklearn` | Pedregosa dkk. (2011) | artikel | [jmlr.org/papers/v12/pedregosa11a.html](https://jmlr.org/papers/v12/pedregosa11a.html) | `64 - pedregosa2011sklearn.pdf` |
| 65 | `hamamatsu2026flash4` | Hamamatsu Photonics (2026) | web | [www.hamamatsu.com/eu/en/product/cameras/cmos-cam](https://www.hamamatsu.com/eu/en/product/cameras/cmos-cameras/C13440-20CU.html) | — |
<!-- MASTER-PDF:SELESAI -->

## Ceklis Cepat Referensi Bab I (20 sitasi)

Urutan mengikuti kemunculan di `thesis/bab1-pendahuluan.tex`. Status verifikasi: lihat `docs/literatur/VERIFIKASI-SITASI-BAB1.md` (✅ didukung sumber · 📘 makalah asal metode/buku ajar · 📖 perlu dibaca · ⚠️ perlu diubah). Kolom "Lolos" = sudah dipindah ke `refs.bib`.

| # | Kunci | Penulis (tahun) | Jenis | DOI / URL | PDF di Drive | Verifikasi | Lolos |
|---|---|---|---|---|---|---|---|
| 1 | `unaids2026factsheet` | UNAIDS (2026) | web | [UNAIDS Fact Sheet](https://www.unaids.org/en/resources/fact-sheet) | Web | ✅ | ✅ |
| 2 | `kemenkes2025hiv` | Kemenkes RI (2025) | web | [Rilis Kemenkes 20 Jun 2025](https://kemkes.go.id/id/berani-tes-berani-lindungi-diri-kemenkes-targetkan-eliminasi-hiv-dan-ims-tahun-2030) | Web | ✅ | ✅ |
| 3 | `deeks2015hiv` | Deeks dkk. (2015) | artikel | [10.1038/nrdp.2015.35](https://doi.org/10.1038/nrdp.2015.35) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 4 | `engelman2012structural` | Engelman & Cherepanov (2012) | artikel | [10.1038/nrmicro2747](https://doi.org/10.1038/nrmicro2747) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 5 | `siliciano2011latency` | Siliciano & Greene (2011) | artikel | [10.1101/cshperspect.a007096](https://doi.org/10.1101/cshperspect.a007096) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 6 | `doitsh2014pyroptosis` | Doitsh dkk. (2014) | artikel | [10.1038/nature12940](https://doi.org/10.1038/nature12940) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 7 | `elfimov2025ifchiv` | Elfimov dkk. (2025) | artikel | [10.3390/mps8010014](https://doi.org/10.3390/mps8010014) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 8 | `barteneva2012ifc` | Barteneva dkk. (2012) | artikel | [10.1369/0022155412453052](https://doi.org/10.1369/0022155412453052) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 9 | `ananth2024spatial` | Ananth dkk. (2024) | artikel | [10.1016/j.celrep.2024.113941](https://doi.org/10.1016/j.celrep.2024.113941) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 10 | `caicedo2017profiling` | Caicedo dkk. (2017) | artikel | [10.1038/nmeth.4397](https://doi.org/10.1038/nmeth.4397) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 11 | `hennig2017ifcml` | Hennig dkk. (2017) | artikel | [10.1016/j.ymeth.2016.08.018](https://doi.org/10.1016/j.ymeth.2016.08.018) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 12 | `kapoor2023leakage` | Kapoor & Narayanan (2023) | artikel | [10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 13 | `blasi2016labelfree` | Blasi dkk. (2016) | artikel | [10.1038/ncomms10256](https://doi.org/10.1038/ncomms10256) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 14 | `lippeveld2020wbc` | Lippeveld dkk. (2020) | artikel | [10.1002/cyto.a.23920](https://doi.org/10.1002/cyto.a.23920) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 15 | `shetab2023scifai` | Shetab Boushehri dkk. (2023) | artikel | [10.1038/s41467-023-43429-2](https://doi.org/10.1038/s41467-023-43429-2) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 16 | `rey2021temnet` | Rey dkk. (2021) | artikel | [10.1016/j.csbj.2021.10.001](https://doi.org/10.1016/j.csbj.2021.10.001) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 17 | `shao2024hivtarget` | Shao dkk. (2024) | artikel | [10.1038/s41598-024-52613-3](https://doi.org/10.1038/s41598-024-52613-3) | ✅ `pdf-bab1/` | ✅ | ✅ |
| 18 | `ananth2024dataset` | Ananth (2024) | dataset | [10.11588/DATA/MUXYRY](https://doi.org/10.11588/DATA/MUXYRY) | Dataset | ✅ | ✅ |
| 19 | `lu2022dataset` | Lu dkk. (2022) | dataset | [10.13012/B2IDB-8103861_V1](https://doi.org/10.13012/B2IDB-8103861_V1) | Dataset | ✅ | ✅ |
| 20 | `essig2022dataset` | Essig dkk. (2022) | dataset | [10.5061/dryad.ht76hdrk7](https://doi.org/10.5061/dryad.ht76hdrk7) | Dataset | ✅ | ✅ |

## Ceklis Cepat Referensi Bab II (61 sitasi)

Urutan mengikuti kemunculan di `thesis/bab2-tinjauan-pustaka.tex`. Status verifikasi: lihat `docs/literatur/VERIFIKASI-SITASI-BAB2.md` (✅ didukung sumber · 📘 makalah asal metode/buku ajar · 📖 perlu dibaca · ⚠️ perlu diubah). Kolom "Lolos" = sudah dipindah ke `refs.bib`.

| # | Kunci | Penulis (tahun) | Jenis | DOI / URL | PDF di Drive | Verifikasi | Lolos |
|---|---|---|---|---|---|---|---|
| 1 | `blasi2016labelfree` | Blasi dkk. (2016) | artikel | [10.1038/ncomms10256](https://doi.org/10.1038/ncomms10256) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 2 | `hennig2017ifcml` | Hennig dkk. (2017) | artikel | [10.1016/j.ymeth.2016.08.018](https://doi.org/10.1016/j.ymeth.2016.08.018) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 3 | `eulenberg2017deep` | Eulenberg dkk. (2017) | artikel | [10.1038/s41467-017-00623-3](https://doi.org/10.1038/s41467-017-00623-3) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 4 | `doan2020leukemia` | Doan dkk. (2020) | artikel | [10.1002/cyto.a.23987](https://doi.org/10.1002/cyto.a.23987) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 5 | `shetab2023scifai` | Shetab Boushehri dkk. (2023) | artikel | [10.1038/s41467-023-43429-2](https://doi.org/10.1038/s41467-023-43429-2) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 6 | `essig2022dataset` | Essig dkk. (2022) | dataset | [10.5061/dryad.ht76hdrk7](https://doi.org/10.5061/dryad.ht76hdrk7) | Dataset | ✅ | ✅ |
| 7 | `lippeveld2020wbc` | Lippeveld dkk. (2020) | artikel | [10.1002/cyto.a.23920](https://doi.org/10.1002/cyto.a.23920) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 8 | `caicedo2017profiling` | Caicedo dkk. (2017) | artikel | [10.1038/nmeth.4397](https://doi.org/10.1038/nmeth.4397) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 9 | `elfimov2025ifchiv` | Elfimov dkk. (2025) | artikel | [10.3390/mps8010014](https://doi.org/10.3390/mps8010014) | ✅ `pdf-bab2/` | ✅ (diperbaiki 8 Des) | ✅ |
| 10 | `shao2024hivtarget` | Shao dkk. (2024) | artikel | [10.1038/s41598-024-52613-3](https://doi.org/10.1038/s41598-024-52613-3) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 11 | `rey2021temnet` | Rey dkk. (2021) | artikel | [10.1016/j.csbj.2021.10.001](https://doi.org/10.1016/j.csbj.2021.10.001) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 12 | `ananth2024spatial` | Ananth dkk. (2024) | artikel | [10.1016/j.celrep.2024.113941](https://doi.org/10.1016/j.celrep.2024.113941) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 13 | `ananth2024dataset` | Ananth (2024) | dataset | [10.11588/DATA/MUXYRY](https://doi.org/10.11588/DATA/MUXYRY) | Dataset | ✅ | ✅ |
| 14 | `lu2021latency` | Lu dkk. (2021) | artikel | [10.1073/pnas.2012191118](https://doi.org/10.1073/pnas.2012191118) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 15 | `lu2022dataset` | Lu dkk. (2022) | dataset | [10.13012/B2IDB-8103861_V1](https://doi.org/10.13012/B2IDB-8103861_V1) | Dataset | ✅ | ✅ |
| 16 | `kapoor2023leakage` | Kapoor & Narayanan (2023) | artikel | [10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 17 | `roberts2017cv` | Roberts dkk. (2017) | artikel | [10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 18 | `deeks2015hiv` | Deeks dkk. (2015) | artikel | [10.1038/nrdp.2015.35](https://doi.org/10.1038/nrdp.2015.35) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 19 | `engelman2012structural` | Engelman & Cherepanov (2012) | artikel | [10.1038/nrmicro2747](https://doi.org/10.1038/nrmicro2747) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 20 | `briggs2006core` | Briggs dkk. (2006) | artikel | [10.1016/j.str.2005.09.010](https://doi.org/10.1016/j.str.2005.09.010) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 21 | `siliciano2011latency` | Siliciano & Greene (2011) | artikel | [10.1101/cshperspect.a007096](https://doi.org/10.1101/cshperspect.a007096) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 22 | `razooky2015latency` | Razooky dkk. (2015) | artikel | [10.1016/j.cell.2015.02.009](https://doi.org/10.1016/j.cell.2015.02.009) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 23 | `doitsh2014pyroptosis` | Doitsh dkk. (2014) | artikel | [10.1038/nature12940](https://doi.org/10.1038/nature12940) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 24 | `cummins2010apoptosis` | Cummins & Badley (2010) | artikel | [10.1038/cddis.2010.77](https://doi.org/10.1038/cddis.2010.77) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 25 | `elmore2007apoptosis` | Elmore (2007) | artikel | [10.1080/01926230701320337](https://doi.org/10.1080/01926230701320337) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 26 | `kroemer2009classification` | Kroemer dkk. (2009) | artikel | [10.1038/cdd.2008.150](https://doi.org/10.1038/cdd.2008.150) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 27 | `dechat2008lamins` | Dechat dkk. (2008) | artikel | [10.1101/gad.1652708](https://doi.org/10.1101/gad.1652708) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 28 | `murphy2012microscopy` | Murphy & Davidson (2012) | buku | [10.1002/9781118382905](https://doi.org/10.1002/9781118382905) | Buku | 📘 | ✅ |
| 29 | `pawley2006handbook` | Pawley (ed.) (2006) | buku | [10.1007/978-0-387-45524-2](https://doi.org/10.1007/978-0-387-45524-2) | Buku | 📘 | ✅ |
| 30 | `waters2009accuracy` | Waters (2009) | artikel | [10.1083/jcb.200903097](https://doi.org/10.1083/jcb.200903097) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 31 | `basiji2007ifc` | Basiji dkk. (2007) | artikel | [10.1016/j.cll.2007.05.008](https://doi.org/10.1016/j.cll.2007.05.008) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 32 | `barteneva2012ifc` | Barteneva dkk. (2012) | artikel | [10.1369/0022155412453052](https://doi.org/10.1369/0022155412453052) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 33 | `doan2018ifc` | Doan dkk. (2018) | artikel | [10.1016/j.tibtech.2017.12.008](https://doi.org/10.1016/j.tibtech.2017.12.008) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 34 | `cytek2026imagestream` | Cytek Biosciences (2026) | web | https://www.cytekbio.com/pages/imagestream | Web | ✅ | ✅ |
| 35 | `meijering2012segmentation` | Meijering (2012) | artikel | [10.1109/msp.2012.2204190](https://doi.org/10.1109/msp.2012.2204190) | ✅ `pdf-bab2/` | ✅ (diperbaiki 8 Des) | ✅ |
| 36 | `otsu1979threshold` | Otsu (1979) | artikel | [10.1109/tsmc.1979.4310076](https://doi.org/10.1109/tsmc.1979.4310076) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 37 | `vincent1991watershed` | Vincent & Soille (1991) | artikel | [10.1109/34.87344](https://doi.org/10.1109/34.87344) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 38 | `lindeberg1998scale` | Lindeberg (1998) | artikel | [10.1023/a:1008045108935](https://doi.org/10.1023/a:1008045108935) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 39 | `smal2010spot` | Smal dkk. (2010) | artikel | [10.1109/tmi.2009.2025127](https://doi.org/10.1109/tmi.2009.2025127) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 40 | `jaqaman2008tracking` | Jaqaman dkk. (2008) | artikel | [10.1038/nmeth.1237](https://doi.org/10.1038/nmeth.1237) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 41 | `carpenter2006cellprofiler` | Carpenter dkk. (2006) | artikel | [10.1186/gb-2006-7-10-r100](https://doi.org/10.1186/gb-2006-7-10-r100) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 42 | `vanderwalt2014skimage` | van der Walt dkk. (2014) | artikel | [10.7717/peerj.453](https://doi.org/10.7717/peerj.453) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 43 | `pincus2007shape` | Pincus & Theriot (2007) | artikel | [10.1111/j.1365-2818.2007.01799.x](https://doi.org/10.1111/j.1365-2818.2007.01799.x) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 44 | `haralick1973textural` | Haralick dkk. (1973) | artikel | [10.1109/tsmc.1973.4309314](https://doi.org/10.1109/tsmc.1973.4309314) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 45 | `alon2019systems` | Alon (2019) | buku | [10.1201/9780429283321](https://doi.org/10.1201/9780429283321) | Buku | 📘 | ✅ |
| 46 | `hastie2009elements` | Hastie dkk. (2009) | buku | [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7) | Buku | 📘 | ✅ |
| 47 | `james2013islr` | James dkk. (2013) | buku | [10.1007/978-1-4614-7138-7](https://doi.org/10.1007/978-1-4614-7138-7) | Buku | 📘 | ✅ |
| 48 | `breiman2001rf` | Breiman (2001) | artikel | [10.1023/a:1010933404324](https://doi.org/10.1023/a:1010933404324) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 49 | `cortes1995svm` | Cortes & Vapnik (1995) | artikel | [10.1007/bf00994018](https://doi.org/10.1007/bf00994018) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 50 | `altmann2010permutation` | Altmann dkk. (2010) | artikel | [10.1093/bioinformatics/btq134](https://doi.org/10.1093/bioinformatics/btq134) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 51 | `varma2006bias` | Varma & Simon (2006) | artikel | [10.1186/1471-2105-7-91](https://doi.org/10.1186/1471-2105-7-91) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 52 | `leek2010batch` | Leek dkk. (2010) | artikel | [10.1038/nrg2825](https://doi.org/10.1038/nrg2825) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 53 | `efron1993bootstrap` | Efron & Tibshirani (1993) | buku | [10.1007/978-1-4899-4541-9](https://doi.org/10.1007/978-1-4899-4541-9) | Buku | 📘 | ✅ |
| 54 | `altman1994sensitivity` | Altman & Bland (1994) | artikel | [10.1136/bmj.308.6943.1552](https://doi.org/10.1136/bmj.308.6943.1552) | ✅ `pdf-bab2/` | ✅ (diperbaiki 8 Des) | ✅ |
| 55 | `brodersen2010balanced` | Brodersen dkk. (2010) | artikel | [10.1109/icpr.2010.764](https://doi.org/10.1109/icpr.2010.764) | ✅ `pdf-bab2/` | ✅ (diperbaiki 8 Des) | ✅ |
| 56 | `chicco2020mcc` | Chicco & Jurman (2020) | artikel | [10.1186/s12864-019-6413-7](https://doi.org/10.1186/s12864-019-6413-7) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 57 | `gorodkin2004mcc` | Gorodkin (2004) | artikel | [10.1016/j.compbiolchem.2004.09.006](https://doi.org/10.1016/j.compbiolchem.2004.09.006) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 58 | `fawcett2006roc` | Fawcett (2006) | artikel | [10.1016/j.patrec.2005.10.010](https://doi.org/10.1016/j.patrec.2005.10.010) | ✅ `pdf-bab2/` | ✅ (diperbaiki 8 Des) | ✅ |
| 59 | `saito2015prc` | Saito & Rehmsmeier (2015) | artikel | [10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 60 | `cohen1960kappa` | Cohen (1960) | artikel | [10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104) | ✅ `pdf-bab2/` | ✅ | ✅ |
| 61 | `cohen2013power` | Cohen (2013) | buku | [10.4324/9780203771587](https://doi.org/10.4324/9780203771587) | Buku | 📘 | ✅ |

### Daftar unduh: artikel Bab II yang PDF-nya belum ada

**Tidak ada lagi.** Seluruh 50 artikel Bab II sudah punya PDF di laptop dan di Drive `papers/pdf-bab2/` dengan nama `<kunci>.pdf` (per 8 Des 2026). Sisanya 3 dataset, 1 web, dan 7 buku yang memang tidak perlu PDF.

| # | Kunci | Penulis (tahun) | Judul | DOI | Gratis | Catatan |
|---|---|---|---|---|---|---|

**Buku (cukup bab yang dirujuk, tidak wajib PDF utuh):** `murphy2012microscopy` Murphy & Davidson (2012) [10.1002/9781118382905](https://doi.org/10.1002/9781118382905); `pawley2006handbook`  (2006) [10.1007/978-0-387-45524-2](https://doi.org/10.1007/978-0-387-45524-2); `alon2019systems` Alon (2019) [10.1201/9780429283321](https://doi.org/10.1201/9780429283321); `hastie2009elements` Hastie dkk. (2009) [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7); `james2013islr` James dkk. (2013) [10.1007/978-1-4614-7138-7](https://doi.org/10.1007/978-1-4614-7138-7); `efron1993bootstrap` Efron & Tibshirani (1993) [10.1007/978-1-4899-4541-9](https://doi.org/10.1007/978-1-4899-4541-9); `cohen2013power` Cohen (2013) [10.4324/9780203771587](https://doi.org/10.4324/9780203771587).

## Kelompok 1 — HIV, sel T CD4, kematian sel (Bab I, II.2.1)

| Kunci | Penulis pertama (tahun) | Terbitan | DOI | Untuk | Dibaca |
|---|---|---|---|---|---|
| `unaids2026factsheet` | UNAIDS (2026) | Fact sheet daring (data 2025) | — ([tautan](https://www.unaids.org/en/resources/fact-sheet)) | **[Bab I]** 41,0 juta ODHIV, 1,2 juta infeksi baru, 570 ribu kematian, 32,1 juta menjalani ARV (tahun 2025) | [ ] |
| `kemenkes2025hiv` | Kemenkes RI (2025) | Rilis berita 20 Juni 2025 | — ([tautan](https://kemkes.go.id/id/berani-tes-berani-lindungi-diri-kemenkes-targetkan-eliminasi-hiv-dan-ims-tahun-2030)) | **[Bab I]** Data HIV Indonesia 2025: ±564.000 ODHIV, 63% tahu status, 67% ARV, 55% tersupresi | [ ] |
| `deeks2015hiv` | Deeks (2015) | Nature Reviews Disease Primers | [10.1038/nrdp.2015.35](https://doi.org/10.1038/nrdp.2015.35) | **[Bab I]** Tinjauan umum HIV: patogenesis, perjalanan penyakit, deplesi CD4 | [ ] |
| `engelman2012structural` | Engelman (2012) | Nature Reviews Microbiology | [10.1038/nrmicro2747](https://doi.org/10.1038/nrmicro2747) | **[Bab I]** Struktur virion & siklus replikasi HIV-1 (masuk lewat CD4, kapsid, integrasi) | [ ] |
| `briggs2006core` | Briggs (2006) | Structure | [10.1016/j.str.2005.09.010](https://doi.org/10.1016/j.str.2005.09.010) | Bentuk & ukuran kapsid HIV-1 (WO-14: "kapsid ±100–120 nm" — cek angka di paper) | [ ] |
| `doitsh2014pyroptosis` | Doitsh (2014) | Nature | [10.1038/nature12940](https://doi.org/10.1038/nature12940) | **[Bab I]** Deplesi sel T CD4 lewat piroptosis (kaitan Essig: sel mati) | [ ] |
| `cummins2010apoptosis` | Cummins (2010) | Cell Death & Disease | [10.1038/cddis.2010.77](https://doi.org/10.1038/cddis.2010.77) | **[Bab I]** Mekanisme apoptosis limfosit pada infeksi HIV | [ ] |
| `finzi1997reservoir` | Finzi (1997) | Science | [10.1126/science.278.5341.1295](https://doi.org/10.1126/science.278.5341.1295) | **[Bab I]** Reservoir laten HIV-1 pada sel T CD4 (Illinois: kelas laten) | [ ] |
| `siliciano2011latency` | Siliciano (2011) | Cold Spring Harbor Perspectives in Medicine | [10.1101/cshperspect.a007096](https://doi.org/10.1101/cshperspect.a007096) | **[Bab I]** Latensi HIV, strategi aktivasi | [ ] |
| ~~`weinberger2005stochastic`~~ (diganti `razooky2015latency`, 8 Des) | Weinberger (2005) | Cell | [10.1016/j.cell.2005.06.006](https://doi.org/10.1016/j.cell.2005.06.006) | **[Bab I]** *Noise* ekspresi gen dari LTR/Tat (Illinois: arti fisis `I_cv`, `I_resid_std`) | [ ] |
| `dechat2008lamins` | Dechat (2008) | Genes & Development | [10.1101/gad.1652708](https://doi.org/10.1101/gad.1652708) | Lamina inti & Lamin B1 (WO-14: definisi Lamin B1) | [ ] |
| `elmore2007apoptosis` | Elmore (2007) | Toxicologic Pathology | [10.1080/01926230701320337](https://doi.org/10.1080/01926230701320337) | Morfologi sel apoptosis (WO-14: ciri sel mati di brightfield) | [ ] |
| `kroemer2009classification` | Kroemer (2009) | Cell Death & Differentiation | [10.1038/cdd.2008.150](https://doi.org/10.1038/cdd.2008.150) | Definisi/klasifikasi kematian sel | [ ] |

## Kelompok 2 — Pencitraan sel (Bab II.2.2, II.2.3, III)

| Kunci | Penulis pertama (tahun) | Terbitan | DOI | Untuk | Dibaca |
|---|---|---|---|---|---|
| `lichtman2005fluorescence` | Lichtman (2005) | Nature Methods | [10.1038/nmeth817](https://doi.org/10.1038/nmeth817) | **[Bab I]** Prinsip mikroskopi fluoresensi (eksitasi/emisi, kontras spesifik) | [ ] |
| `waters2009accuracy` | Waters (2009) | Journal of Cell Biology | [10.1083/jcb.200903097](https://doi.org/10.1083/jcb.200903097) | Kuantifikasi intensitas fluoresensi, derau, normalisasi (kasus bug kapsid) | [ ] |
| `pawley2006handbook` | Pawley, ed. (2006) | Springer (buku) | [10.1007/978-0-387-45524-2](https://doi.org/10.1007/978-0-387-45524-2) | Mikroskopi konfokal, resolusi, PSF | [ ] |
| `born1999principles` | Born (1999) | Cambridge University Press (buku) | [10.1017/CBO9781139644181](https://doi.org/10.1017/CBO9781139644181) | Difraksi & batas resolusi (0,61λ/NA) | [ ] |
| `basiji2007ifc` | Basiji (2007) | Clinics in Laboratory Medicine | [10.1016/j.cll.2007.05.008](https://doi.org/10.1016/j.cll.2007.05.008) | **[Bab I]** Prinsip *imaging flow cytometry* (ImageStream) | [ ] |
| `barteneva2012ifc` | Barteneva (2012) | Journal of Histochemistry & Cytochemistry | [10.1369/0022155412453052](https://doi.org/10.1369/0022155412453052) | **[Bab I]** Tinjauan IFC | [ ] |
| `doan2018ifc` | Doan (2018) | Trends in Biotechnology | [10.1016/j.tibtech.2017.12.008](https://doi.org/10.1016/j.tibtech.2017.12.008) | IFC + analisis citra/ML untuk diagnostik | [ ] |
| `blasi2016labelfree` | Blasi (2016) | Nature Communications | [10.1038/ncomms10256](https://doi.org/10.1038/ncomms10256) | **[Bab I]** Fitur brightfield *label-free* + ML pada IFC (pembanding pendekatan Essig) | [ ] |
| `carpenter2006cellprofiler` | Carpenter (2006) | Genome Biology | [10.1186/gb-2006-7-10-r100](https://doi.org/10.1186/gb-2006-7-10-r100) | Ekstraksi fitur morfometri/intensitas/tekstur dari citra sel | [ ] |
| `caicedo2017profiling` | Caicedo (2017) | Nature Methods | [10.1038/nmeth.4397](https://doi.org/10.1038/nmeth.4397) | **[Bab I]** Strategi analisis citra sel, normalisasi, efek *batch* | [ ] |
| `ljosa2012bbbc` | Ljosa (2012) | Nature Methods | [10.1038/nmeth.2083](https://doi.org/10.1038/nmeth.2083) | Koleksi citra sel publik (BBBC) — penelusuran dataset | [ ] |

## Dataset & paper dataset (Bab III)

| Kunci | Penulis pertama (tahun) | Terbitan | DOI | Untuk | Dibaca |
|---|---|---|---|---|---|
| `ananth2024spatial` | Ananth (2024) | Cell Reports | [10.1016/j.celrep.2024.113941](https://doi.org/10.1016/j.celrep.2024.113941) | **[Bab I]** Paper heiDATA | [ ] |
| `ananth2024dataset` | Ananth (2024) | heiDATA (dataset) | [10.11588/DATA/MUXYRY](https://doi.org/10.11588/DATA/MUXYRY) | **[Bab I]** Dataset heiDATA | [ ] |
| `lu2021latency` | Lu (2021) | PNAS | [10.1073/pnas.2012191118](https://doi.org/10.1073/pnas.2012191118) | Paper Illinois | [ ] |
| `lu2022dataset` | Lu (2022) | Illinois Data Bank (dataset) | [10.13012/B2IDB-8103861_V1](https://doi.org/10.13012/B2IDB-8103861_V1) | **[Bab I]** Dataset Illinois | [ ] |
| `shetab2023scifai` | Shetab Boushehri (2023) | Nature Communications | [10.1038/s41467-023-43429-2](https://doi.org/10.1038/s41467-023-43429-2) | **[Bab I]** Paper Essig (scifAI) | [ ] |
| `essig2022dataset` | Essig (2022) | Dryad (dataset) | [10.5061/dryad.ht76hdrk7](https://doi.org/10.5061/dryad.ht76hdrk7) | **[Bab I]** Dataset Essig | [ ] |

## Kelompok 3 — Segmentasi & fitur citra (Bab II.2.3, III.2.3–III.2.4; materi WO-14)

| Kunci | Penulis pertama (tahun) | Terbitan | DOI | Untuk | Dibaca |
|---|---|---|---|---|---|
| `otsu1979threshold` | Otsu (1979) | IEEE Trans. Systems, Man, and Cybernetics | [10.1109/TSMC.1979.4310076](https://doi.org/10.1109/TSMC.1979.4310076) | Ambang Otsu (segmentasi inti/sel; mask sendiri Essig) | [ ] |
| `vincent1991watershed` | Vincent (1991) | IEEE Trans. Pattern Analysis and Machine Intelligence | [10.1109/34.87344](https://doi.org/10.1109/34.87344) | *Watershed* untuk memisahkan sel bersentuhan (Illinois) | [ ] |
| `meijering2012segmentation` | Meijering (2012) | IEEE Signal Processing Magazine | [10.1109/MSP.2012.2204190](https://doi.org/10.1109/MSP.2012.2204190) | Tinjauan metode segmentasi sel | [ ] |
| `pincus2007shape` | Pincus (2007) | Journal of Microscopy | [10.1111/j.1365-2818.2007.01799.x](https://doi.org/10.1111/j.1365-2818.2007.01799.x) | Ukuran bentuk sel (sirkularitas, soliditas, dsb.) — cek definisinya di paper | [ ] |
| `haralick1973textural` | Haralick (1973) | IEEE Trans. Systems, Man, and Cybernetics | [10.1109/TSMC.1973.4309314](https://doi.org/10.1109/TSMC.1973.4309314) | Fitur tekstur GLCM (Essig) | [ ] |
| `lindeberg1998scale` | Lindeberg (1998) | International Journal of Computer Vision | [10.1023/A:1008045108935](https://doi.org/10.1023/A:1008045108935) | Deteksi *blob* LoG & pemilihan skala (titik kapsid) | [ ] |
| `smal2010spot` | Smal (2010) | IEEE Trans. Medical Imaging | [10.1109/TMI.2009.2025127](https://doi.org/10.1109/TMI.2009.2025127) | Perbandingan metode deteksi titik pada citra fluoresensi; pengaruh SNR | [ ] |
| `boland2001patterns` | Boland (2001) | Bioinformatics | [10.1093/bioinformatics/17.12.1213](https://doi.org/10.1093/bioinformatics/17.12.1213) | Fitur citra fluoresensi untuk klasifikasi (contoh awal fitur + ML) | [ ] |
| `jaqaman2008tracking` | Jaqaman (2008) | Nature Methods | [10.1038/nmeth.1237](https://doi.org/10.1038/nmeth.1237) | Pelacakan objek pada citra *time-lapse* (Illinois) | [ ] |
| `vanderwalt2014skimage` | van der Walt (2014) | PeerJ | [10.7717/peerj.453](https://doi.org/10.7717/peerj.453) | Perangkat lunak scikit-image (Bab III: alat) | [ ] |

## Kelompok 4 — Machine learning, validasi & metrik (Bab II.2.4, II.2.6, III.2.5–III.2.6; materi WO-15)

| Kunci | Penulis pertama (tahun) | Terbitan | DOI | Untuk | Dibaca |
|---|---|---|---|---|---|
| `hastie2009elements` | Hastie (2009) | Springer (buku) | [10.1007/978-0-387-84858-7](https://doi.org/10.1007/978-0-387-84858-7) | Teori: regresi logistik, SVM, RF, k-fold CV, bias–varians | [ ] |
| `james2013islr` | James (2013) | Springer (buku) | [10.1007/978-1-4614-7138-7](https://doi.org/10.1007/978-1-4614-7138-7) | Pengantar ML, k-fold CV (lebih mudah dibaca) | [ ] |
| `cox1958logistic` | Cox (1958) | J. Royal Statistical Society B | [10.1111/j.2517-6161.1958.tb00292.x](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x) | Asal regresi logistik | [ ] |
| `breiman2001rf` | Breiman (2001) | Machine Learning | [10.1023/A:1010933404324](https://doi.org/10.1023/A:1010933404324) | Random Forest | [ ] |
| `cortes1995svm` | Cortes (1995) | Machine Learning | [10.1007/BF00994018](https://doi.org/10.1007/BF00994018) | Support Vector Machine | [ ] |
| `pedregosa2011sklearn` | Pedregosa (2011) | Journal of Machine Learning Research 12 | — ([JMLR](https://jmlr.org/papers/v12/pedregosa11a.html), tanpa DOI) | Pustaka scikit-learn (Bab III.1.1) | [ ] |
| `varma2006bias` | Varma (2006) | BMC Bioinformatics | [10.1186/1471-2105-7-91](https://doi.org/10.1186/1471-2105-7-91) | Bias bila hiperparameter dipilih di data uji → *nested CV* (protokol WO-14) | [ ] |
| `roberts2017cv` | Roberts (2017) | Ecography | [10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881) | CV berkelompok untuk data berstruktur (fold per percobaan/donor/plate) | [ ] |
| `kapoor2023leakage` | Kapoor (2023) | Patterns | [10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804) | **[Bab I]** Kebocoran data di sains berbasis ML (kasus *noise* Illinois, per sel vs per percobaan) | [ ] |
| `leek2010batch` | Leek (2010) | Nature Reviews Genetics | [10.1038/nrg2825](https://doi.org/10.1038/nrg2825) | Efek *batch* (heiDATA) | [ ] |
| `altmann2010permutation` | Altmann (2010) | Bioinformatics | [10.1093/bioinformatics/btq134](https://doi.org/10.1093/bioinformatics/btq134) | Uji permutasi / kepentingan fitur dengan permutasi | [ ] |
| `efron1993bootstrap` | Efron (1993) | Springer (buku) | [10.1007/978-1-4899-4541-9](https://doi.org/10.1007/978-1-4899-4541-9) | Bootstrap → selang kepercayaan AUC | [ ] |
| `altman1994sensitivity` | Altman (1994) | BMJ | [10.1136/bmj.308.6943.1552](https://doi.org/10.1136/bmj.308.6943.1552) | Sensitivitas & spesifisitas pada uji diagnostik (argumen FP vs FN, WO-15) | [ ] |
| `fawcett2006roc` | Fawcett (2006) | Pattern Recognition Letters | [10.1016/j.patrec.2005.10.010](https://doi.org/10.1016/j.patrec.2005.10.010) | Kurva ROC & AUC | [ ] |
| `saito2015prc` | Saito (2015) | PLOS ONE | [10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432) | Kurva PR pada kelas timpang | [ ] |
| `chicco2020mcc` | Chicco (2020) | BMC Genomics | [10.1186/s12864-019-6413-7](https://doi.org/10.1186/s12864-019-6413-7) | MCC lebih informatif daripada F1/akurasi (temuan WO-15 Lamin B1) | [ ] |
| `brodersen2010balanced` | Brodersen (2010) | ICPR 2010 (prosiding) | [10.1109/ICPR.2010.764](https://doi.org/10.1109/ICPR.2010.764) | *Balanced accuracy* | [ ] |

Belum ada DOI (perlu dicek manual bila dipakai): scikit-learn (Pedregosa dkk., 2011, *JMLR* 12) — rujukan perangkat lunak Bab III.

## Kelompok 5 — Penelitian terkait (Bab II.1 Tinjauan Pustaka)

| Kunci | Penulis pertama (tahun) | Terbitan | DOI | Isi singkat (cek saat membaca) | Dibaca |
|---|---|---|---|---|---|
| `elfimov2025ifchiv` | Elfimov (2025) | Methods and Protocols | [10.3390/mps8010014](https://doi.org/10.3390/mps8010014) | **[Bab I]** Tinjauan IFC dalam riset HIV — paling dekat dengan topik | [ ] |
| `rey2021temnet` | Rey (2021) | Computational and Structural Biotechnology Journal | [10.1016/j.csbj.2021.10.001](https://doi.org/10.1016/j.csbj.2021.10.001) | **[Bab I]** Deep learning klasifikasi morfologi virion HIV-1 (TEM) | [ ] |
| `shao2024hivtarget` | Shao (2024) | Scientific Reports | [10.1038/s41598-024-52613-3](https://doi.org/10.1038/s41598-024-52613-3) | **[Bab I]** Kuantifikasi sel target HIV di jaringan: deep learning vs pixel-based | [ ] |
| `eulenberg2017deep` | Eulenberg (2017) | Nature Communications | [10.1038/s41467-017-00623-3](https://doi.org/10.1038/s41467-017-00623-3) | Deep learning pada citra IFC (brightfield/darkfield) | [ ] |
| `hennig2017ifcml` | Hennig (2017) | Methods | [10.1016/j.ymeth.2016.08.018](https://doi.org/10.1016/j.ymeth.2016.08.018) | **[Bab I]** Alur open-source IFC → fitur (CellProfiler) → ML | [ ] |
| `lippeveld2020wbc` | Lippeveld (2020) | Cytometry Part A | [10.1002/cyto.a.23920](https://doi.org/10.1002/cyto.a.23920) | **[Bab I]** Sel darah putih tanpa pewarna (IFC) + ML; validasi per subjek | [ ] |
| `doan2020leukemia` | Doan (2020) | Cytometry Part A | [10.1002/cyto.a.23987](https://doi.org/10.1002/cyto.a.23987) | Pemantauan leukemia *label-free* (IFC + computer vision) | [ ] |
| `chandrasekaran2021profiling` | Chandrasekaran (2021) | Nature Reviews Drug Discovery | [10.1038/s41573-020-00117-w](https://doi.org/10.1038/s41573-020-00117-w) | Tinjauan *image-based profiling* + ML | [ ] |

Celah yang terlihat dari penelusuran (untuk argumen Bab I/II.1 — **dugaan**, pastikan setelah membaca): penelitian citra HIV
umumnya memakai deep learning (Rey 2021; Shao 2024) atau menghitung sel target, bukan klasifikasi kondisi sel T CD4 dengan fitur
fisis yang dapat ditafsirkan; IFC + ML *label-free* sudah mapan untuk sel darah (Blasi 2016; Lippeveld 2020) tetapi belum untuk HIV.
Juga ditemukan preprint (belum peer-review, tidak disarankan dikutip): VAIruScope (bioRxiv 2026), deteksi sel terinfeksi virus
termasuk HIV-1 dari brightfield dengan deep learning.
