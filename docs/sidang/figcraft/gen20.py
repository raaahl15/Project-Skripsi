# 20-slide sidang deck: 8 merged slides + reorder; the rest goes to an archive page.
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "gen_deck.py"), encoding="utf-8-sig").read()
exec(src.split("# ---------------------------------------------------------------- slides")[0])

FOTO = r"D:\rahul\Design Deck PPT UGM\Foto"
Y = 20000
def ny():
    global Y
    Y += 1200
    return Y

def mini_table(*a, **k):
    return table(*a, **k)

# ---------------- cover: second photo next to the advisor, tighter crop for the student
add("image.place", {"path": FOTO + r"\foto_rahul_bulat.jpg", "target": 4607, "mode": "fill"})
add("node.create", {"type": "frame", "parent": 1906, "width": 112, "height": 112, "name": "Foto Pembimbing",
                    "props": {"fill": "#C9CED6", "cornerRadius": 56, "clip": True, "stroke": GOLD, "strokeWeight": 4,
                              "strokeAlign": "inside"}, "select": False}, "fp")
add("image.place", {"path": FOTO + r"\foto_nopriadi_bulat.jpg", "target": ref("fp"), "mode": "fill"})
add("node.reparent", {"ids": [ref("fp")], "parent": 1906, "index": 3})

# ---------------- 2. Agenda
S = slide("AG · Agenda", "pend", "Agenda: alur presentasi 15 menit dari masalah sampai kesimpulan", ny())
secs = [("1", "Pendahuluan", "hlm 3–5", ["Ringkasan", "Latar belakang", "Rumusan, tujuan, batasan"]),
        ("2", "Metode", "hlm 6–10", ["Kerangka bertingkat", "Data & rantai citra", "Contoh citra", "Praproses & 41 fitur", "Model, validasi, metrik"]),
        ("3", "Hasil", "hlm 11–16", ["Data hasil ekstraksi", "Model A · hidup/mati", "Model B · terinfeksi", "Model C · ekspresi gen", "Matriks konfusi", "Validasi & algoritma"]),
        ("4", "Pembahasan", "hlm 17–18", ["Tafsiran fisis fitur", "Keputusan rekayasa & keterbatasan"]),
        ("5", "Penutup", "hlm 19–20", ["Kesimpulan & saran", "Tanya jawab"])]
for i, (n, h, pg, items) in enumerate(secs):
    x = 64 + i * 363
    c = frame(S, x, 150, 340, 540, "Agenda Card", {"fill": "#FFFFFF", "stroke": BORDER, "strokeWeight": 1, "cornerRadius": 14,
                                                   "clip": True, "layout": "vertical", "effects": SHADOW})
    hd = frame(c, 0, 0, 340, 150, "Head", {"fills": [GRAD] if i != 2 else [GOLD], "layout": "vertical", "gap": 4,
                                          "padding": [18, 22, 18, 22], "sizingH": "fill", "sizingV": "hug"})
    tc = "#FFFFFF" if i != 2 else NAVY
    text(hd, n, size=48, bold=True, color=GOLD if i != 2 else NAVY, lh="100%")
    text(hd, h, size=26, bold=True, color=tc, lh="120%")
    text(hd, pg, size=16, color=tc, lh="120%")
    body = frame(c, 0, 0, 340, 100, "Items", {"fill": "none", "layout": "vertical", "gap": 12, "padding": [18, 22, 18, 22],
                                               "sizingH": "fill", "sizingV": "fill"})
    for it in items:
        text(body, "›  " + it, w=296, size=19, color=TXT, lh="130%")
for i, (h, b) in enumerate([("RM 1 · Ekstraksi fitur", "dijawab di hlm 9 dan 11"),
                            ("RM 2 · Kinerja pada data baru", "dijawab di hlm 12–16"),
                            ("RM 3 · Arti fisis fitur", "dijawab di hlm 17")]):
    k = frame(S, 64 + i * 605, 712, 582, 124, "RM", {"fill": LB, "cornerRadius": 12, "layout": "vertical", "gap": 4,
                                                     "padding": [18, 24, 18, 24]})
    text(k, h, size=22, bold=True, color=NAVY)
    text(k, b, size=18, color=GREY)
takeaway(S, None, 852, "Benang merah: citra mikroskopi optik → fitur fisis yang dapat ditafsirkan → tiga model bertingkat yang diuji pada percobaan, donor, atau plate yang tidak dipakai melatih → tafsiran fisis.")

# ---------------- 5. Rumusan, tujuan, batasan
S = slide("RTB · Rumusan Tujuan Batasan", "pend", "Rumusan, tujuan, dan batasan: tiga pertanyaan dengan target terukur", ny())
bar(S, 64, 150, 576, "Rumusan Masalah")
bar(S, 672, 150, 576, "Tujuan")
bar(S, 1280, 150, 576, "Batasan")
rms = [("RM 1 · Ekstraksi", "Bagaimana mengekstraksi fitur fisis yang dapat ditafsirkan (morfometri, intensitas, tekstur, titik kapsid, lintasan GFP) dari citra mikroskopi optik sel T CD4?"),
       ("RM 2 · Kinerja", "Bagaimana kinerja ML klasik dalam kerangka bertingkat ketika diuji pada percobaan, donor, atau plate yang berbeda?"),
       ("RM 3 · Tafsiran", "Fitur fisis apa yang paling membedakan setiap kondisi sel, dan apa arti fisisnya?")]
for i, (h, b) in enumerate(rms):
    card(S, 64, 206 + i * 212, 576, 198, h, [b], fs=15, tfs=18)
tuj = [("1 · Ekstraksi", "fitur fisis beserta definisi fisis dan rumus matematisnya."),
       ("2 · Model bertingkat", "target ROC AUC ≥ 0,80 pada percobaan, donor, atau plate yang tidak dipakai melatih."),
       ("3 · Evaluasi", "validasi bersarang per kelompok; sensitivitas metrik utama + spesifisitas, BA, MCC, ROC AUC, permutasi."),
       ("4 · Tafsiran", "fitur paling berpengaruh dan arti fisisnya.")]
for i, (h, b) in enumerate(tuj):
    card(S, 672, 206 + i * 159, 576, 146, h, [b], fs=15, tfs=18, accent=GOLD if i == 1 else None)
card(S, 1280, 206, 576, 630, "Ruang lingkup penelitian", [
    ("Data sekunder:", "heiDATA, Illinois Data Bank, Dryad; tanpa citra baru."),
    ("Label:", "Essig dari ahli per sel; heiDATA dan Illinois dari kondisi percobaan."),
    ("Tanpa penggabungan:", "tiap model di datasetnya; rantai utuh belum diuji."),
    ("Donor sehat:", "Model A = ciri optik sel mati secara umum."),
    ("Sel Jurkat:", "sirkuit gen HIV + reporter GFP, bukan sel primer."),
    ("ML klasik:", "regresi logistik, random forest, SVM."),
    ("Citra 2D:", "proyeksi z atau lintasan intensitas per sel."),
    ("Validasi per kelompok:", "percobaan, donor, atau plate.")], fs=14)
takeaway(S, None, 852, "Tujuan 2 memberi ukuran keberhasilan yang jelas: ROC AUC ≥ 0,80 pada kelompok data yang tidak pernah dipakai melatih model.")
source(S, "Sumber: Bab I.2–I.4 naskah. BA = balanced accuracy.")

# ---------------- 9. Praproses dan fitur
S = slide("PF · Praproses dan Fitur", "met", "Praproses & fitur: 41 fitur fisis yang rumus dan artinya dapat dijelaskan", ny())
cols = [("heiDATA · Model B · 13 fitur", [
          ("Segmentasi inti:", "MIP z-stack → log → Gauss σ 1,5 px → ambang lokal + Otsu → watershed; 209 inti dari 14 bidang pandang."),
          ("Titik kapsid:", "LoG σ 1–3 px, ambang 0,08, skala intensitas bersama per percobaan."),
          ("11 fitur inti:", "luas, keliling, diameter, sumbu, eksentrisitas, soliditas, sirkularitas, intensitas Lamin B1, rasio tepi/tengah."),
          ("2 fitur kapsid:", "titik di dalam inti dan di cincin 1,5 µm.")]),
        ("Essig · Model A · 19 fitur", [
          ("Kanal:", "brightfield saja; Live-Dead hanya memeriksa label."),
          ("Normalisasi:", "mask dataset; intensitas relatif terhadap median latar."),
          ("Fitur:", "bentuk, statistik intensitas, rasio tepi/dalam, 4 tekstur GLCM, gradien RMS."),
          ("Uji mask:", "mask sendiri (gradien Gauss + Otsu), IoU median 0,61."),
          ("Jumlah:", "30.317 sel diekstraksi.")]),
        ("Illinois · Model C · 9 fitur", [
          ("Lintasan:", "intensitas GFP per sel dari penulis, jam 1–19 (72 bingkai)."),
          ("Verifikasi:", "ekstraksi sendiri (vignetting, ambang MAD, watershed, pelacakan): r = 0,985; korelasi daya beda 0,97."),
          ("Fitur:", "rerata, SD, CV, kemiringan, I awal & akhir, rasio akhir/awal, SD residu, autokorelasi lag-1."),
          ("Tidak dipakai:", "lintasan noise penulis (membawa rata-rata sumur).")])]
for i, (h, ls) in enumerate(cols):
    card(S, 64 + i * 608, 150, 576, 530, h, ls, fs=15)
callout(S, 64, 696, 1792, 140, "Temuan kualitas data: normalisasi per citra meregangkan derau latar Mock → 8.325 titik palsu (1G) dan 480 (S3B). Dengan skala intensitas bersama per percobaan, titik pada Mock menjadi 0. Seluruh 41 fitur punya rumus dan satuan (Lampiran A naskah).", fs=19)
takeaway(S, None, 852, "Fitur dipilih per modalitas sesuai mekanisme kontrasnya: bentuk dan lamina inti (fluoresensi), indeks bias (brightfield), serta dinamika reporter GFP (time-lapse).")
source(S, "Sumber: Bab III.2.2–III.2.3, IV.1.1, dan Lampiran A naskah.")

# ---------------- 10. Model, validasi, metrik
S = slide("MVM · Model Validasi Metrik", "met", "Model, validasi & metrik: diuji pada kelompok yang tidak pernah dilihat", ny())
card(S, 64, 150, 1000, 360, "Validasi silang bersarang per kelompok", [
    ("Lapisan luar (uji):", "leave-one-group-out: Model A 4 percobaan (+8 donor), Model B 2 percobaan, Model C 7 plate."),
    ("Lapisan dalam (validasi):", "grid search 3 lipatan dengan balanced accuracy; memilih hiperparameter dan algoritma (seri: LR → SVM → RF)."),
    ("Pembanding:", "k-fold 5 lipatan per sel; selisihnya = besar kebocoran efek batch."),
    ("Keandalan:", "uji permutasi label 100× (A, C) dan 200× (B); CI 95% dari bootstrap 1.000×; seed 42.")], fs=15)
table(S, 64, 530, 1000, [1.1, 2.0, 1.6], ["Algoritma", "Hiperparameter (grid)", "Catatan"], [
    ["Regresi logistik", "C ∈ {0,01; 0,1; 1; 10}", "batas linear, standardisasi"],
    ["Random forest", "200 pohon; kedalaman ∞/5; daun 1/3/5", "interaksi tak linear"],
    ["SVM (RBF)", "C ∈ {0,1; 1; 10}; γ scale/0,01/0,1", "Platt; C: subsampel 6.000"]], fs=14, pad=6)
kpi(S, 1096, 150, 760, 170, "TP / (TP + FN)", "Metrik utama: sensitivitas", "satu-satunya metrik baku yang hanya dihitung dari sel positif, jadi setiap FN langsung menurunkannya", bigsize=46)
card(S, 1096, 340, 760, 496, "Mengapa FN paling merugikan?", [
    ("Model A:", "sel mati yang lolos (FN) mencemari analisis infeksi dan ekspresi di Model B dan C."),
    ("Model B:", "sel terinfeksi yang terlewat tidak pernah dinilai ekspresinya di Model C."),
    ("Model C:", "sel laten adalah reservoir yang tidak terjangkau terapi."),
    ("Pendukung:", "spesifisitas (pasangan wajib), BA (kriteria pemilihan), ROC AUC (target ≥ 0,80), MCC."),
    ("Tidak dipakai:", "akurasi dan F1, karena menyesatkan pada kelas timpang.")], fs=15)
takeaway(S, None, 852, "Data uji tidak pernah ikut memilih hiperparameter maupun algoritma, sehingga angka yang dilaporkan adalah taksiran jujur untuk percobaan, donor, atau plate baru.")
source(S, "Sumber: Bab III.2.5, III.2.6, dan III.3 naskah.")

# ---------------- 12. Model A
S = slide("MA · Model A", "has", "Model A: 86% sel mati terdeteksi dari citra brightfield saja", ny())
for i, (b, l, s) in enumerate([("0,863", "sensitivitas (mati)", "122 dari 891 terlewat (FN)"), ("0,932", "spesifisitas (hidup)", "87 dari 1.282 salah (FP)"),
                               ("0,898", "balanced accuracy", "CI 95% 0,88–0,91"), ("0,955", "ROC AUC", "CI 95% 0,95–0,96"),
                               ("0,800", "MCC", "SVM 2, RF 2 lipatan")]):
    kpi(S, 64 + i * 362, 150, 342, 150, b, l, s, bigsize=42)
table(S, 64, 320, 1100, [1.3, 0.8, 0.7, 0.8, 0.8, 0.8, 0.8], ["Kelompok uji", "Algoritma", "Sel", "BA", "Sens.", "Spes.", "AUC"], [
    ["exp1", "SVM", "702", "0,899", "0,865", "0,932", "0,951"],
    ["exp2", "RF", "216", "0,961", "0,937", "0,985", "0,997"],
    ["exp3", "RF", "823", "0,901", "0,915", "0,888", "0,963"],
    ["exp4", "SVM", "432", "0,856", "0,723", "0,989", "0,940"],
    ["Per donor (8 lipatan)", "RF 7, SVM 1", "2.173", "0,904", "0,767–0,945", "–", "0,959"]], hl=(3,), fs=14, pad=5)
card(S, 1196, 320, 660, 360, "Fitur terpenting (permutation importance)", [
    ("Energi GLCM", "0,050 ± 0,058"), ("Intensitas maksimum", "0,033"), ("Homogenitas GLCM", "0,028"),
    ("Gradien RMS", "0,023"), ("SD intensitas", "0,021"), ("Fitur bentuk", "masing-masing < 0,012")], fs=15)
callout(S, 64, 700, 1792, 136, "Uji pendahuluan exp1 (ROC AUC): bentuk saja 0,75–0,79 · tekstur saja 0,88–0,90 · intensitas saja 0,91–0,92 · gradien RMS saja 0,83–0,86. Informasi utama ada pada sebaran intensitas dan tekstur, bukan bentuk. Kesalahan: sel menempel, terpotong tepi, citra kabur.", fs=18)
takeaway(S, None, 852, "exp4 tersulit (sensitivitas 0,723) tetapi ROC AUC tetap 0,940: kesalahan terjadi di sekitar ambang, jadi ambang dapat digeser untuk mengurangi sel mati yang lolos.")
source(S, "Sumber: Tabel IV.3, IV.4, Gambar IV.1–IV.3, dan IV.1.2 naskah.")

# ---------------- 14. Model C
S = slide("MC · Model C", "has", "Model C: sel laten, kelas terpenting, justru paling sering terlewat", ny())
for i, (b, l, s) in enumerate([("0,704", "sensitivitas laten", "3.113 → aktif, 1.289 → ditekan"), ("0,782", "sensitivitas aktif", "spesifisitas 0,859"),
                               ("0,833", "sensitivitas ditekan", "spesifisitas 0,946"), ("0,773", "balanced accuracy", "MCC 0,627 · acak 0,33"),
                               ("0,907", "ROC AUC makro", "RF 6, SVM 1 lipatan")]):
    kpi(S, 64 + i * 362, 150, 342, 150, b, l, s, bigsize=42)
table(S, 64, 320, 1100, [1.9, 0.6, 0.7, 0.7, 0.7, 1.7], ["Plate uji", "Alg.", "Sel", "BA", "AUC", "Sens. laten / aktif / ditekan"], [
    ["DS3 Plate1", "RF", "4.070", "0,760", "0,888", "0,582 / 0,829 / 0,870"],
    ["DS3 Plate1 Repeat", "RF", "5.081", "0,784", "0,916", "0,730 / 0,770 / 0,853"],
    ["DS3 Plate2", "RF", "3.179", "0,734", "0,871", "0,569 / 0,780 / 0,853"],
    ["DS3 Plate3", "RF", "5.971", "0,798", "0,928", "0,676 / 0,796 / 0,922"],
    ["DS3 Plate4", "RF", "4.587", "0,790", "0,926", "0,771 / 0,785 / 0,814"],
    ["DS3 Plate5", "RF", "4.469", "0,776", "0,921", "0,776 / 0,771 / 0,781"],
    ["OncologySet", "SVM", "4.896", "0,761", "0,914", "0,805 / 0,746 / 0,733"]], hl=(2,), fs=13, pad=3)
table(S, 1196, 320, 660, [1.2, 1.0, 1.0, 1.0], ["Kelas (median)", "Kemiringan", "I akhir", "Akhir/awal"], [
    ["Aktif (TNF)", "58,2", "2.095", "1,95"], ["Laten", "14,3", "1.486", "1,23"], ["Ditekan (Alp)", "−12,3", "951", "0,85"]], fs=14, pad=5)
card(S, 1196, 520, 660, 300, "Fitur terpenting", [
    ("Kemiringan GFP", "0,220 ± 0,037"), ("Intensitas akhir", "0,116"), ("Rasio akhir/awal", "0,067"), ("Autokorelasi lag-1", "0,063")], fs=15)
callout(S, 64, 696, 1100, 140, "Kelas tersusun pada satu sumbu arah intensitas: aktif ↔ ditekan hampir tak tertukar (96 dari 17.368). Menambah data 8.259 → 32.253 sel tidak menaikkan BA (0,78): batasnya informasi fitur.", fs=17)
takeaway(S, None, 852, "Label berasal dari perlakuan sumur, bukan respons tiap sel; ekspresi HIV stokastik membuat sebagian sel laten menyala sendiri dan sebagian sel TNF/Alp tidak merespons.")
source(S, "Sumber: Tabel IV.7–IV.9, Gambar IV.6–IV.7, dan IV.1.4 naskah. Kemiringan dalam intensitas per jam; DS3 = DiversitySet3.")

# ---------------- 16. Validasi dan algoritma
S = slide("VA · Validasi dan Algoritma", "has", "Validasi & algoritma: kinerja bukan kebetulan, efek batch, atau praproses", ny())
table(S, 64, 150, 1792, [0.9, 1.0, 1.0, 0.7, 1.9, 0.8, 0.7], ["Model", "BA per kelompok", "BA k-fold per sel", "Selisih", "BA label acak: rata-rata (P95), algoritma", "Pengacakan", "Nilai p"], [
    ["A", "0,898", "0,908", "0,010", "0,502 (0,521), SVM", "100", "< 0,01"],
    ["B (kapsid)", "0,820", "0,869", "0,049", "0,499 (0,571), regresi logistik", "200", "< 0,01"],
    ["C", "0,773", "0,792", "0,019", "0,321 (0,329), regresi logistik", "100", "< 0,01"]], fs=14, pad=5)
table(S, 64, 380, 1000, [1.0, 0.9, 0.9, 0.9, 1.0], ["BA per algoritma", "Regresi log.", "Random forest", "SVM", "Model utama"], [
    ["Model A", "0,895", "0,900", "0,900", "0,898"],
    ["Model C", "0,736", "0,776", "0,765", "0,773"]], hl=(1,), fs=14, pad=5)
card(S, 64, 560, 1000, 276, "Catatan algoritma", [
    ("Model A:", "ketiganya ≈ 0,90 dengan CI tumpang tindih; kelas hampir terpisah linear."),
    ("Model B:", "ROC AUC sama untuk ketiganya (1,000 dan 0,812): keputusan = ambang jumlah titik kapsid."),
    ("Model C:", "RF +0,040 BA dibanding LR (CI tidak tumpang tindih), 23–25 vs 2–3 menit."),
    ("Optimisme:", "memilih di data uji menaikkan BA 0,002 (A), 0,049 (B), 0,003 (C).")], fs=14)
for i, (b, l, s) in enumerate([("0,86–0,97", "ROC AUC Model B", "28 variasi detektor kapsid"), ("0,909–0,950", "ROC AUC Model A", "mask digeser / mask sendiri"),
                               ("r = 0,985", "Model C, sumur K16", "ekstraksi sendiri vs penulis"), ("0,97", "korelasi daya beda fitur", "4 sumur kontrol, 1.185 sel")]):
    r, c = divmod(i, 2)
    kpi(S, 1096 + c * 390, 380 + r * 176, 370, 160, b, l, s, bigsize=36)
callout(S, 1096, 732, 760, 104, "Tiga run Colab dengan seed 42 memberi metrik identik.", fs=18)
takeaway(S, None, 852, "Selisih skema < 0,02 pada A dan C; label acak tidak pernah menyamai nilai teramati (p < 0,01). Sebaliknya, fitur inti Lamin B1 bocor 0,31–0,38, jadi validasi per kelompok wajib.")
source(S, "Sumber: Tabel IV.3, IV.7, IV.10, IV.11, dan IV.2.3 naskah.")

# ---------------- 18. Keputusan rekayasa dan keterbatasan
S = slide("KK · Keputusan dan Keterbatasan", "has", "Keputusan rekayasa & keterbatasan: setiap pilihan punya konsekuensi", ny())
table(S, 64, 150, 1100, [1.1, 1.2, 2.2], ["Keputusan", "Pilihan", "Pertimbangan"], [
    ["Sumber citra", "Data publik (3 repositori)", "biakan HIV dan mikroskop tak terjangkau"],
    ["Representasi", "Fitur fisis + ML klasik", "data sedikit (B 100 sel), tanpa GPU, dapat ditafsirkan"],
    ["Susunan model", "3 model bertingkat", "model gabungan mengenali dataset (0,99–1,00)"],
    ["Pembagian data", "Per kelompok", "per sel semu: 0,73–0,90 → 0,42–0,52"],
    ["Pemilihan algoritma", "Di lapisan validasi", "di data uji optimistis hingga 0,049"],
    ["Algoritma Model C", "Ketiganya dibandingkan", "RF +0,040 BA; 23–25 vs 2–3 menit"],
    ["SVM Model C", "Subsampel 6.000 sel", "26–29 ribu sel latih per lipatan"],
    ["Permutasi Model C", "Regresi logistik", "RF 100× pada > 30 ribu sel terlalu lama"],
    ["Lintasan Illinois", "Dari penulis dataset", "citra mentah ratusan GB; r = 0,985"],
    ["Komputasi", "Google Colab + Drive", "data Essig puluhan GB per percobaan"]], fs=13, pad=3)
card(S, 1196, 150, 660, 686, "Keterbatasan", [
    ("Label paparan:", "Model B 100 sel, 2 lipatan; CI ROC AUC 0,75–0,90."),
    ("Sel Jurkat:", "bukan sel primer; lintasan dari penulis."),
    ("Label ahli Essig:", "mungkin dibantu kanal pewarna."),
    ("Komputasi C:", "SVM subsampel; permutasi memakai LR."),
    ("Cakupan uji:", "uji mask dan kelompok fitur A hanya exp1."),
    ("CI bootstrap:", "atas sel, bukan kelompok (lebih sempit)."),
    ("Permutasi:", "tidak mengulang pemilihan algoritma."),
    ("Metadata heiDATA:", "kamera dan NA tidak dilaporkan.")], fs=14)
takeaway(S, None, 852, "Keputusan menimbang ketelitian, waktu, dan biaya; batas utamanya ada pada label dan jumlah percobaan, bukan pada algoritma.")
source(S, "Sumber: Tabel III.4 dan IV.2.6 naskah.")

# ---------------- 19. Kesimpulan dan saran
S = slide("KS · Kesimpulan dan Saran", "has", "Kesimpulan & saran: fitur fisis cukup untuk mengenali tiap tingkat kondisi sel", ny())
bar(S, 64, 150, 1040, "Kesimpulan")
ks = [("1 · Ekstraksi (RM 1)", "41 fitur fisis diekstraksi otomatis: 13 heiDATA, 19 Essig, 9 Illinois. Label pewarna vs ahli ROC AUC 0,994–1,000; ekstraksi sendiri r = 0,985, korelasi daya beda 0,97."),
      ("2 · Kinerja (RM 2)", "Sensitivitas mati 0,863 (spes. 0,932), terinfeksi 0,639 (spes. 1,000), laten/aktif/ditekan 0,704/0,782/0,833. ROC AUC 0,955/0,828/0,907 ≥ 0,80; CI Model B 0,75–0,90 belum kuat. Permutasi p < 0,01."),
      ("3 · Tafsiran (RM 3)", "A: tekstur GLCM, intensitas maks., gradien (struktur indeks bias). B: jumlah titik kapsid (bercak PSF, batas bawah). C: kemiringan GFP (produksi − degradasi). Fitur Lamin B1 tidak bertahan lintas percobaan.")]
for i, (h, b) in enumerate(ks):
    card(S, 64, 206 + i * 212, 1040, 198, h, [b], fs=15, tfs=18)
bar(S, 1136, 150, 720, "Saran")
card(S, 1136, 206, 720, 630, "Tujuh langkah lanjutan", [
    ("1.", "Dataset berlabel lengkap pada sel yang sama agar rantai utuh dapat diuji."),
    ("2.", "Konfirmasi infeksi per sel; tambah percobaan dengan kontrol Mock."),
    ("3.", "Model C pada sel T CD4 primer dan lintasan dari citra mentah."),
    ("4.", "Fitur z-stack 3D dan dekonvolusi untuk kapsid redup."),
    ("5.", "Saring sel ganda, terpotong, dan kabur sebelum Model A."),
    ("6.", "Validasi pada laboratorium atau alat pencitraan lain."),
    ("7.", "Ambang dan kriteria pemilihan sesuai kesalahan termahal.")], fs=15, accent=GOLD)
takeaway(S, None, 852, "ML klasik dengan fitur fisis yang dapat ditafsirkan mengenali kondisi sel T CD4 pada data yang tidak dipakai melatih, sekaligus menjelaskan alasannya secara fisis.")
source(S, "Sumber: Bab V naskah.")


# ---------------- order
NS = dict(new_slides)
def nsid(prefix):
    k = next(k for k in NS if k.startswith(prefix + " "))
    return ref(NS[k], "ids/0"), k.split(" · ", 1)[1]
ORDER = [(1154, "Sampul"), "AG", (1231, "Ringkasan Eksekutif"), (2601, "Latar Belakang"), "RTB", (1443, "Kerangka Bertingkat"),
         (2374, "Data dan Rantai Citra"), (2347, "Contoh Citra"), "PF", "MVM", (3192, "Data Hasil Ekstraksi"), "MA",
         (3608, "Model B"), "MC", (2401, "Matriks Konfusi"), "VA", (2258, "Tafsiran Fisis"), "KK", "KS", (1800, "Penutup / Tanya Jawab")]
ARCHIVE = [1276, 1916, 1360, 1566, 1812, 2104, 1495, 2187, 2010, 1655, 4532, 2753, 2902, 3026, 3404, 3798, 4010, 4204,
           4392, 2428, 2455, 2482, 2509, 1773]
NOPAGE = {1154, 1800}
for i, o in enumerate(ORDER):
    num = i + 1
    if isinstance(o, tuple):
        sid, label = o
    else:
        sid, label = nsid(o)
    add("node.reparent", {"ids": [sid], "parent": 1153})
    add("node.set", {"ids": [sid], "x": (i % 4) * 2040, "y": (i // 4) * 1200, "name": f"{num:02d} · {label}"})
    if o not in [(1154, "Sampul"), (1800, "Penutup / Tanya Jawab")]:
        pn = nid("p")
        add("node.find", {"root": sid, "name": "Page Number"}, pn)
        add("node.set", {"ids": ref(pn, "ids"), "characters": str(num)})
for i, sid in enumerate(ARCHIVE):
    add("node.reparent", {"ids": [sid], "parent": 4608})
    add("node.set", {"ids": [sid], "x": (i % 4) * 2040, "y": (i // 4) * 1200})
add("page.rename", {"id": 4608, "name": "07 · Arsip (tidak dipresentasikan)"})
add("node.set", {"ids": [3612], "characters": "Model B: titik kapsid bertahan lintas percobaan, fitur inti tidak"})

json.dump(cmds, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False)
print(len(cmds), "commands;", len(new_slides), "new slides")
