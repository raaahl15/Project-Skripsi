# Generates a FigCraft CLI script that adds the detailed slides to the sidang deck.
import json, sys, itertools

NAVY = "#00406A"; GOLD = "#FDD401"; TXT = "#16202B"; GREY = "#5B6675"; LGREY = "#8A94A3"
BORDER = "#D5DCE4"; LB = "#EAF2F8"; DGOLD = "#B8860B"; PALE = "#FFF7CC"; BG = "#F4F7FA"; DNAVY = "#002A47"
GRAD = {"type": "linearGradient", "stops": ["#0A5A8F", "#00406A", "#002A47"], "from": [0, 0.5], "to": [1, 0.5]}
SHADOW = [{"type": "dropShadow", "color": "#00406A1F", "offset": [0, 6], "radius": 18}]
F = "Gama-Sans"

cmds = []
_n = itertools.count()

def nid(p="n"):
    return f"{p}{next(_n)}"

def ref(name, field=None):
    r = {"$ref": name}
    if field:
        r["field"] = field
    return r

def add(command, params, as_=None):
    c = {"command": command, "params": params}
    if as_:
        c["as"] = as_
    cmds.append(c)
    return as_

def text(parent, s, x=0, y=0, w=None, size=18, bold=False, color=TXT, align="left", lh="135%", name=None, extra=None):
    a = nid("t")
    props = {"fontFamily": F, "fontStyle": "Bold" if bold else "Regular", "fontSize": size, "fill": color,
             "textAlign": align, "lineHeight": lh}
    if extra:
        props.update(extra)
    p = {"type": "text", "text": s, "parent": parent, "x": x, "y": y, "props": props, "select": False}
    if w:
        p["width"] = w
    if name:
        p["name"] = name
    add("node.create", p, a)
    return ref(a)

def frame(parent, x, y, w, h, name="Frame", props=None):
    a = nid("f")
    add("node.create", {"type": "frame", "parent": parent, "x": x, "y": y, "width": w, "height": h,
                        "name": name, "props": props or {"fill": "none"}, "select": False}, a)
    return ref(a)

def table(parent, x, y, W, fracs, header, rows, hl=(), fs=16, pad=10, name="Table", hfs=None):
    fs += 2; pad += 4
    n = len(fracs)
    gap = 20
    inner = W - 32 - gap * (n - 1)
    tot = sum(fracs)
    ws = [round(inner * f / tot) for f in fracs]
    t = frame(parent, x, y, W, 100, name, {"fill": "#FFFFFF", "stroke": BORDER, "strokeWeight": 1, "cornerRadius": 12,
                                          "clip": True, "layout": "vertical", "gap": 0, "sizingV": "hug",
                                          "effects": SHADOW})
    def row(cells, style):
        r = frame(t, 0, 0, W, 40, "Row", {"fills": [GRAD] if style == "h" else [PALE if style == "hl" else ("#FFFFFF" if style == "w" else BG)],
                                         "layout": "horizontal", "gap": gap, "padding": [pad, 16, pad, 16],
                                         "sizingH": "fill", "sizingV": "hug", "crossAlign": "center"})
        for c, w in zip(cells, ws):
            text(r, c, w=w, size=(hfs or fs - 1) if style == "h" else fs, bold=style in ("h", "hl"),
                 color="#FFFFFF" if style == "h" else (NAVY if style == "hl" else TXT), lh="125%")
    row(header, "h")
    for i, cells in enumerate(rows):
        row(cells, "hl" if i in hl else ("w" if i % 2 == 0 else "g"))
    return t

def card(parent, x, y, w, h, title, lines, fs=16, tfs=19, numbered=False, accent=None, name="Card"):
    fs += 3
    c = frame(parent, x, y, w, h, name, {"fill": "#FFFFFF", "stroke": BORDER, "strokeWeight": 1, "cornerRadius": 12,
                                        "clip": True, "layout": "vertical", "gap": 0, "effects": SHADOW})
    hd = frame(c, 0, 0, w, 50, "Header", {"fills": [GRAD] if not accent else [accent], "layout": "horizontal",
                                          "padding": [12, 18, 12, 18], "sizingH": "fill", "sizingV": "hug"})
    text(hd, title, w=w - 36, size=tfs, bold=True, color="#FFFFFF" if not accent else NAVY, lh="125%")
    body = frame(c, 0, 0, w, 100, "Body", {"fill": "none", "layout": "vertical", "gap": 9,
                                           "padding": [14, 18, 14, 18], "sizingH": "fill", "sizingV": "fill"})
    for i, l in enumerate(lines):
        if isinstance(l, tuple):  # (bold lead, rest)
            lead, rest = l
            s = f"{lead}  {rest}"
            t = text(body, ("" if not numbered else f"{i+1}.  ") + s, w=w - 36, size=fs, lh="132%")
            off = 0 if not numbered else len(f"{i+1}.  ")
            add("text.style", {"id": t, "start": 0, "end": off + len(lead), "fontStyle": "Bold", "textFills": [NAVY]})
        else:
            pre = f"{i+1}.  " if numbered else "•  "
            text(body, pre + l, w=w - 36, size=fs, lh="132%")
    return c

def kpi(parent, x, y, w, h, big, label, sub="", bigsize=48):
    k = frame(parent, x, y, w, h, "KPI", {"fill": "#FFFFFF", "stroke": BORDER, "strokeWeight": 1, "cornerRadius": 12,
                                         "effects": SHADOW, "clip": True})
    add("node.create", {"type": "rectangle", "parent": k, "x": 0, "y": 0, "width": 6, "height": h,
                        "props": {"fill": GOLD}, "select": False})
    text(k, big, 24, 14, w=w - 40, size=bigsize, bold=True, color=NAVY, lh="110%")
    text(k, label, 24, 14 + bigsize * 1.15 + 4, w=w - 40, size=17, bold=True, color=DGOLD, lh="125%")
    if sub:
        text(k, sub, 24, 14 + bigsize * 1.15 + 32, w=w - 40, size=16, color=GREY, lh="130%")
    return k

def callout(parent, x, y, w, h, msg, fs=17):
    c = frame(parent, x, y, w, h, "Insight", {"fill": LB, "cornerRadius": 12, "layout": "horizontal", "gap": 16,
                                             "padding": [14, 20, 14, 20], "crossAlign": "center"})
    e = frame(c, 0, 0, 34, 34, "Icon", {"fill": NAVY, "cornerRadius": 17, "layout": "horizontal",
                                       "mainAlign": "center", "crossAlign": "center"})
    text(e, "!", size=18, bold=True, color="#FFFFFF", align="center")
    text(c, msg, w=w - 90, size=fs, color=NAVY, bold=True, lh="132%")
    return c

def bar(parent, x, y, w, label, h=44, fs=18):
    b = frame(parent, x, y, w, h, "Bar Header", {"fills": [GRAD], "cornerRadius": 22, "layout": "horizontal",
                                                "mainAlign": "center", "crossAlign": "center", "padding": [8, 20, 8, 20]})
    text(b, label, size=fs, bold=True, color="#FFFFFF", align="center")
    return b

def source(parent, s):
    text(parent, s, 64, 972, w=1792, size=13, color=GREY, lh="125%", name="Source")

TPL = {  # template slide: (slide id, title id, page number id, body ids to delete)
    "pend": (1276, 1280, 1301, [1302, 1329, 1331, 1359]),
    "met": (1566, 1570, 1591, [1592, 1644, 1653]),
    "has": (2010, 2014, 2035, [2036, 2098, 2099]),
    "kes": (1773, 1777, 1798, [1799]),
}
new_slides = []

def slide(key, section, title, y_tmp):
    sid, tid, pid, body = TPL[section]
    a = nid("s")
    add("edit.duplicate", {"ids": [sid], "dx": 8000 - 0, "dy": y_tmp, "map": True}, a)
    add("edit.delete", {"ids": [ref(a, f"map/{b}") for b in body]})
    add("node.set", {"ids": [ref(a, f"map/{tid}")], "characters": title})
    add("node.set", {"ids": [ref(a, f"map/{sid}")], "name": key})
    new_slides.append((key, a))
    return ref(a, f"map/{sid}")

def takeaway(slide_ref_name, sid_field, y, msg):
    a = nid("k")
    add("edit.duplicate", {"ids": [2099], "dx": 0, "dy": 0, "map": True}, a)
    add("node.reparent", {"ids": [ref(a, "map/2099")], "parent": slide_ref_name})
    add("node.set", {"ids": [ref(a, "map/2099")], "x": 64, "y": 852})
    add("node.set", {"ids": [ref(a, "map/2103")], "characters": msg})

# ---------------------------------------------------------------- slides
Y = 0
def nexty():
    global Y
    Y += 1200
    return Y

# 1. Latar belakang
S = slide("N1 · Latar Belakang", "pend", "Latar belakang: sel T CD4 berkurang, kondisinya masih dinilai manual", nexty())
bar(S, 64, 150, 1060, "Beban HIV: global dan Indonesia")
for i, (b, l, s) in enumerate([("41,0 juta", "orang hidup dengan HIV", "dunia, data tahun 2025 [1]"),
                               ("1,2 juta", "infeksi baru", "dunia, tahun 2025 [1]"),
                               ("570 ribu", "kematian terkait AIDS", "dunia, tahun 2025 [1]")]):
    kpi(S, 64 + i * 360, 206, 340, 160, b, l, s)
for i, (b, l, s) in enumerate([("564.000", "ODHIV di Indonesia", "perkiraan tahun 2025 [2]"),
                               ("63%", "mengetahui statusnya", "dari seluruh ODHIV [2]"),
                               ("67%", "menjalani terapi ARV", "dari yang tahu status [2]"),
                               ("55%", "viral load tersupresi", "data tahun 2025 [2]")]):
    kpi(S, 64 + i * 270, 380, 250, 160, b, l, s, bigsize=40)
card(S, 64, 556, 1060, 280, "Mengapa sel T CD4 dan mengapa per sel?", [
    ("Sasaran utama.", "HIV-1 masuk melalui reseptor CD4 dan koreseptornya [4]; jumlah sel T CD4 turun bertahap hingga AIDS [3]."),
    ("Kondisi beragam.", "Sebagian sel terinfeksi produktif, sebagian laten dan bertahan walau terapi ARV [5], banyak yang mati [6]."),
    ("Perlu sel tunggal.", "Keragaman ini hanya terlihat bila kondisi diamati pada tingkat sel, bukan rata-rata populasi."),
], fs=16)
card(S, 1156, 150, 700, 230, "Praktik saat ini", [
    ("Flow cytometry:", "cepat menghitung banyak sel, tetapi tanpa citra; bentuk dan letak sinyal tidak terlihat [7, 8]."),
    ("Kurasi manual:", "letak titik kapsid HIV-1 dinilai per sel oleh peneliti [9]; lambat dan bergantung pengamat [11]."),
], fs=16)
card(S, 1156, 396, 700, 230, "Peluang dari citra optik", [
    ("Besaran fisis terukur:", "ukuran, bentuk, intensitas, tekstur, jumlah dan letak objek di dalam sel [10]."),
    ("Fitur eksplisit:", "punya rumus dan arti fisis, sehingga keputusan model dapat ditafsirkan, berbeda dengan deep learning."),
], fs=16)
card(S, 1156, 642, 700, 194, "Celah penelitian", [
    "Riset HIV berbasis citra didominasi deep learning, mis. morfologi virion pada citra TEM [16].",
    "Belum ditemukan klasifikasi kondisi sel T CD4 dengan fitur fisis + evaluasi lintas percobaan [12].",
], fs=16, accent=GOLD)
takeaway(S, None, 884, "Sudut pandang Teknik Fisika: sel adalah objek optik dan citranya hasil pengukuran instrumen, jadi yang diteliti adalah besaran fisis pembeda kondisi sel dan keandalan pengukurannya.")
source(S, "Sumber: Bab I naskah; [1] UNAIDS 2026; [2] Kemenkes 2025; nomor dalam kurung siku mengikuti Daftar Pustaka naskah.")

# 2. Rumusan dan batasan
S = slide("N2 · Rumusan dan Batasan", "pend", "Rumusan masalah: tiga pertanyaan dengan delapan batasan ruang lingkup", nexty())
bar(S, 64, 150, 760, "Rumusan Masalah")
for i, (h, b) in enumerate([
    ("RM 1 · Ekstraksi fitur", "Bagaimana mengekstraksi fitur fisis yang dapat ditafsirkan (morfometri, intensitas, tekstur, titik kapsid HIV-1, lintasan GFP) dari citra mikroskopi optik sel T CD4?"),
    ("RM 2 · Kinerja model", "Bagaimana kinerja ML klasik mengklasifikasikan kondisi sel dalam kerangka bertingkat (hidup/mati, terinfeksi/tidak, aktif/laten/ditekan) ketika diuji pada percobaan, donor, atau plate berbeda?"),
    ("RM 3 · Tafsiran fisis", "Fitur fisis apa yang paling membedakan setiap kondisi sel, dan apa arti fisisnya?")]):
    card(S, 64, 210 + i * 212, 760, 196, h, [b], fs=17)
bar(S, 856, 150, 1000, "Batasan Masalah")
bat = [("Data sekunder", "dari heiDATA, Illinois Data Bank, dan Dryad; tanpa pengambilan citra baru."),
       ("Label tersedia", "Essig: ahli per sel; heiDATA dan Illinois: kondisi percobaan, bukan konfirmasi per sel."),
       ("Tanpa penggabungan", "setiap model dilatih dan diuji di datasetnya; rantai utuh belum diuji."),
       ("Donor sehat", "Model A mempelajari ciri optik sel mati secara umum sebagai penyaring viabilitas."),
       ("Sel Jurkat", "dengan sirkuit gen HIV dan reporter GFP, bukan sel T CD4 primer."),
       ("ML klasik", "regresi logistik, random forest, SVM; bukan deep learning."),
       ("Citra 2D", "proyeksi z untuk z-stack, atau lintasan intensitas per sel."),
       ("Validasi per kelompok", "percobaan, donor, atau plate tidak pernah sekaligus di data latih dan uji.")]
for i, (h, b) in enumerate(bat):
    r, c = divmod(i, 2)
    card(S, 856 + c * 510, 210 + r * 158, 490, 146, f"{i+1}. {h}", [b], fs=15, tfs=17)
takeaway(S, None, 884, "Setiap rumusan masalah dijawab satu kesimpulan: RM 1 → ekstraksi fitur, RM 2 → kinerja pada data baru, RM 3 → tafsiran fisis fitur terpenting.")
source(S, "Sumber: Bab I.2 dan I.3 naskah.")

# 3. Praproses
S = slide("N3 · Praproses", "met", "Praproses: alur segmentasi disesuaikan dengan modalitas tiap dataset", nexty())
cols = [
 ("heiDATA · Model B · fluoresensi", [
   ("Proyeksi:", "z-stack diringkas dengan MIP, intensitas dinormalisasi persentil."),
   ("Inti Lamin B1:", "log → Gauss σ = 1,5 px → ambang lokal + Otsu → morfologi → watershed peta jarak."),
   ("Penyaringan:", "diameter 3–12 µm, soliditas ≥ 0,88, tidak terpotong tepi → 209 inti dari 14 bidang pandang."),
   ("Kapsid:", "LoG σ 1–3 px, ambang 0,08; skala intensitas bersama per percobaan.")]),
 ("Essig · Model A · brightfield IFC", [
   ("Kanal:", "hanya brightfield; kanal Live-Dead hanya untuk memeriksa label."),
   ("Mask:", "dari dataset; latar = median intensitas di luar seluruh mask."),
   ("Normalisasi:", "intensitas sel dinyatakan relatif terhadap latar."),
   ("Mask sendiri:", "gradien Gauss + Otsu + morfologi, untuk uji ketahanan."),
   ("Hasil:", "30.317 sel diekstraksi dari 4 percobaan.")]),
 ("Illinois · Model C · time-lapse GFP", [
   ("Lintasan:", "intensitas GFP per sel dari penulis, jam ke-1 sampai ke-19 (72 bingkai)."),
   ("Verifikasi sendiri:", "koreksi vignetting → ambang MAD derau → watershed → pelacakan tetangga terdekat."),
   ("Sumur demo K16:", "404 lintasan lengkap, r = 0,985 terhadap rata-rata sumur penulis."),
   ("4 sumur kontrol:", "1.185 sel; korelasi daya beda fitur 0,97.")]),
]
for i, (h, ls) in enumerate(cols):
    card(S, 64 + i * 608, 150, 576, 470, h, ls, fs=17)
callout(S, 64, 640, 1792, 196, fs=21, msg="Temuan kualitas data: normalisasi per citra meregangkan derau latar Mock sehingga muncul 8.325 titik palsu (1G) dan 480 titik (S3B). Dengan skala intensitas bersama per percobaan, titik pada bidang pandang Mock menjadi 0.")
takeaway(S, None, 880, "Praproses dipilih per modalitas dan diperiksa kualitasnya; satu kesalahan normalisasi saja sudah cukup untuk membuat fitur kapsid tidak bermakna.")
source(S, "Sumber: Bab III.2.2 dan IV.1.1 naskah.")

# 4. Model dan hiperparameter
S = slide("N4 · Model Klasifikasi", "met", "Model: tiga algoritma klasik, dipilih per lipatan di lapisan validasi", nexty())
algs = [("Regresi logistik", ["Batas keputusan linear; paling sederhana dan mudah ditafsirkan.", "Grid C ∈ {0,01; 0,1; 1; 10}.", "Fitur distandardisasi; bobot kelas seimbang."]),
        ("Random forest", ["200 pohon keputusan; menangkap interaksi tak linear antarfitur [50].", "Kedalaman maks.: tanpa batas atau 5.", "Sampel minimum daun: 1, 3, atau 5."]),
        ("SVM kernel RBF", ["C ∈ {0,1; 1; 10}; γ = scale, 0,01, atau 0,1.", "Peluang kelas dari kalibrasi Platt.", "Model C: subsampel 6.000 sel per lipatan; uji pada seluruh sel."])]
for i, (h, ls) in enumerate(algs):
    card(S, 64 + i * 608, 150, 576, 250, h, ls, fs=16)
bar(S, 64, 424, 1792, "Prosedur pada setiap lipatan luar")
steps = ["Imputasi median", "Standardisasi (LR, SVM)", "Grid search, 3 lipatan dalam", "Skor: balanced accuracy validasi", "Pilih algoritma terbaik (seri: LR → SVM → RF)", "Uji pada kelompok luar"]
for i, s in enumerate(steps):
    x = 64 + i * 302
    b = frame(S, x, 488, 282, 110, "Step", {"fill": LB if i < 5 else PALE, "cornerRadius": 12, "layout": "vertical",
                                             "padding": [12, 14, 12, 14], "gap": 4})
    text(b, f"{i+1}", size=22, bold=True, color=DGOLD)
    text(b, s, w=254, size=16, bold=True, color=NAVY, lh="125%")
    if i < 5:
        text(S, "›", x + 284, 520, size=30, bold=True, color=GOLD)
for i, (b, l, s) in enumerate([("1.9.1", "scikit-learn (dikunci)", "[64]"), ("0.26.0", "scikit-image (dikunci)", "[44]"),
                               ("42", "seed seluruh eksekusi", "dapat diulang"), ("1.000×", "bootstrap CI 95%", "[55]"),
                               ("100/200", "uji permutasi label", "A, C / B")]):
    kpi(S, 64 + i * 362, 622, 342, 170, b, l, s, bigsize=40)
takeaway(S, None, 816, "Data uji tidak ikut memilih hiperparameter maupun algoritma; angka yang dilaporkan adalah kinerja seluruh prosedur, bukan algoritma terbaik pilihan peneliti.")
source(S, "Sumber: Bab III.1.1, III.2.5, dan III.2.6 naskah. Eksekusi final di Google Colab (CPU), run 20261201-0836-a147350.")

# 5. Data hasil ekstraksi
S = slide("N5 · Data Hasil Ekstraksi", "has", "Data: 34.526 sel masuk model, label Model A diperiksa dengan pewarna", nexty())
table(S, 64, 150, 1000, [0.6, 1.5, 0.9, 1.1, 1.9], ["Model", "Kelas", "Jumlah sel", "Kelompok", "Sel per kelompok"], [
    ["A", "Hidup", "1.282", "exp1–exp4", "354 · 137 · 518 · 273"],
    ["A", "Mati", "891", "exp1–exp4", "348 · 79 · 305 · 159"],
    ["B", "Tidak terinfeksi (Mock)", "39", "1G, S3B", "11 · 28"],
    ["B", "Terinfeksi (+Vpx, −Vpx)", "61", "1G, S3B", "21 · 40"],
    ["C", "Laten (tanpa perlakuan)", "14.885", "7 plate", "1.759–2.330 per plate"],
    ["C", "Aktif (TNF)", "9.610", "7 plate", "794–1.861 per plate"],
    ["C", "Ditekan (Alp)", "7.758", "7 plate", "626–1.780 per plate"]], fs=16, name="Tabel IV.1")
table(S, 1096, 150, 760, [0.8, 1.0, 1.1, 0.9, 0.9, 0.8], ["Exp", "Sel ekstraksi", "Ahli hidup/mati", "Ambang Otsu", "ROC AUC", "Kappa"], [
    ["exp1", "5.826", "354 / 348", "3,03", "0,994", "0,920"],
    ["exp2", "3.996", "137 / 79", "2,84", "1,000", "1,000"],
    ["exp3", "10.949", "518 / 305", "2,15", "0,994", "0,974"],
    ["exp4", "9.546", "273 / 159", "3,36", "1,000", "1,000"],
    ["Total", "30.317", "1.282 / 891", "–", "–", "–"]], hl=(4,), fs=16, name="Tabel IV.2")
for i, (b, l, s) in enumerate([("19", "fitur brightfield · Model A", "bentuk, intensitas, GLCM, gradien"),
                               ("2 + 11", "fitur kapsid + inti · Model B", "Lamin B1 untuk pembanding"),
                               ("9", "fitur lintasan GFP · Model C", "tingkat, arah, fluktuasi"),
                               ("413", "sumur kontrol Illinois", "dari 7 plate × 384 sumur")]):
    kpi(S, 64 + i * 452, 620, 432, 160, b, l, s, bigsize=42)
takeaway(S, None, 804, "Label ahli Essig sesuai dengan pewarna Live-Dead (ROC AUC 0,994–1,000; kappa 0,92–1,00). Ambang pewarna berbeda antarpercobaan (2,15–3,36), jadi intensitas absolut dipengaruhi akuisisi; kanal pewarna tidak dipakai sebagai fitur.")
source(S, "Sumber: Tabel IV.1 dan IV.2 naskah. 34.526 = 2.173 (A) + 100 (B) + 32.253 (C).")

# 6. Model A rinci
S = slide("N6 · Model A Rinci", "has", "Model A rinci: exp4 tersulit karena sebagian sel mati tampak hidup", nexty())
table(S, 64, 150, 1792, [1.0, 1.2, 0.8, 0.7, 1.0, 1.0, 1.0, 0.8], ["Skema", "Kelompok uji", "Algoritma", "Sel uji", "Balanced acc.", "Sensitivitas (mati)", "Spesifisitas (hidup)", "ROC AUC"], [
    ["Per percobaan", "exp1", "SVM", "702", "0,899", "0,865", "0,932", "0,951"],
    ["Per percobaan", "exp2", "RF", "216", "0,961", "0,937", "0,985", "0,997"],
    ["Per percobaan", "exp3", "RF", "823", "0,901", "0,915", "0,888", "0,963"],
    ["Per percobaan", "exp4", "SVM", "432", "0,856", "0,723", "0,989", "0,940"],
    ["Per donor", "exp1 · donor 1 / 2", "RF / SVM", "471 / 231", "0,894 / 0,887", "0,842 / 0,908", "0,947 / 0,865", "0,962 / 0,943"],
    ["Per donor", "exp2 · donor 3", "RF", "216", "0,961", "0,937", "0,985", "0,997"],
    ["Per donor", "exp3 · donor 1 / 5", "RF / RF", "562 / 261", "0,903 / 0,897", "0,846 / 0,945", "0,959 / 0,848", "0,960 / 0,970"],
    ["Per donor", "exp4 · donor 7 / 8 / 9", "RF", "173 / 125 / 134", "0,869 / 0,915 / 0,900", "0,767 / 0,854 / 0,800", "0,970 / 0,976 / 1,000", "0,960 / 0,946 / 0,962"]],
    hl=(3,), fs=15, pad=8, name="Tabel IV.4")
bar(S, 64, 604, 1792, "Sumbangan kelompok fitur (uji pendahuluan exp1, validasi per donor, ROC AUC)", fs=17)
for i, (b, l) in enumerate([("0,75–0,79", "bentuk saja"), ("0,88–0,90", "tekstur saja"), ("0,91–0,92", "intensitas saja"),
                            ("0,83–0,86", "gradien RMS saja (1 fitur)"), ("0,91–0,94", "tanpa satu kelompok")]):
    kpi(S, 64 + i * 362, 662, 342, 120, b, l, "", bigsize=34)
takeaway(S, None, 806, "Informasi utama ada pada sebaran intensitas dan tekstur brightfield, bukan bentuk sel. Exp4: sensitivitas 0,723 tetapi ROC AUC 0,940, jadi urutan peluang tetap baik dan kesalahan terjadi di sekitar ambang.")
source(S, "Sumber: Tabel IV.4 dan IV.1.2 naskah. Skema per donor: 8 lipatan, balanced accuracy gabungan 0,904, ROC AUC 0,959.")

# 7. Model B rinci
S = slide("N7 · Model B Rinci", "has", "Model B rinci: sinyal kapsid bertahan lintas percobaan, fitur inti tidak", nexty())
table(S, 64, 150, 1100, [1.2, 1.5, 1.0, 1.0, 1.0], ["Set fitur", "Algoritma terpilih", "BA per percobaan", "ROC AUC per percobaan", "BA k-fold per sel"], [
    ["Kapsid (2 fitur)", "RF (uji 1G), LR (uji S3B)", "0,820 [0,76–0,88]", "0,828 [0,75–0,90]", "0,869"],
    ["Kapsid + inti (13)", "LR, SVM", "0,522", "0,562", "0,904"],
    ["Inti Lamin B1 (11)", "SVM, RF", "0,418", "0,282", "0,731"]], hl=(0,), fs=16, name="Tabel IV.5")
table(S, 64, 400, 1100, [0.7, 0.7, 0.8, 0.6, 0.8, 0.8, 0.8, 0.8, 1.1], ["Latih", "Uji", "Algoritma", "Sel", "BA", "Sens.", "Spes.", "AUC", "Aturan ≥ 1 titik"], [
    ["S3B", "1G", "RF", "32", "1,000", "1,000", "1,000", "1,000", "1,00"],
    ["1G", "S3B", "LR", "68", "0,725", "0,450", "1,000", "0,812", "0,81"]], fs=16, name="Tabel IV.6")
card(S, 1196, 150, 660, 380, "Median titik kapsid di dalam inti", [
    ("Mock:", "0 titik (setelah skala intensitas bersama)."),
    ("1G:", "+Vpx 11, −Vpx 18 titik."),
    ("S3B:", "+Vpx 3, −Vpx 2,5 titik."),
    ("Akibatnya:", "ambang yang dipelajari dari 1G (32 sel) terlalu tinggi untuk S3B, sensitivitas S3B turun ke 0,450."),
    ("RF pada lipatan yang sama:", "sensitivitas 0,600 (BA 0,800).")], fs=16)
card(S, 1196, 550, 660, 250, "Mengapa fitur inti gagal?", [
    "ROC AUC per lipatan hanya 0,08–0,33: hubungan fitur–kelas berbalik arah antarpercobaan.",
    "Intensitas dan ukuran inti dipengaruhi pewarnaan dan akuisisi (efek batch).",
], fs=16, accent=GOLD)
for i, (b, l, s2) in enumerate([("0 / 39", "sel Mock salah tuduh", "spesifisitas 1,000"), ("22 / 61", "sel terpapar terlewat", "sensitivitas 0,639"), ("15 / 22", "FN tanpa titik kapsid", "semuanya di S3B")]):
    kpi(S, 64 + i * 372, 590, 356, 150, b, l, s2, bigsize=38)
callout(S, 64, 754, 1100, 82, "Model B pada dasarnya mempelajari ambang jumlah titik kapsid; kinerjanya ditentukan oleh kemampuan detektor dan kemiripan sebaran titik antarpercobaan, bukan oleh jenis pengklasifikasi.", fs=17)
takeaway(S, None, 804, "Sinyal optik langsung dari virus (titik kapsid) lebih andal daripada fitur inti: menambah fitur inti justru menurunkan BA lintas percobaan dari 0,820 menjadi 0,522.")
source(S, "Sumber: Tabel IV.5, IV.6, dan IV.1.3 naskah; dataset heiDATA [18]. BA = balanced accuracy; LR = regresi logistik.")

# 8. Model C rinci
S = slide("N8 · Model C Rinci", "has", "Model C rinci: stabil di tujuh plate, arah lintasan GFP memisahkan kelas", nexty())
table(S, 64, 150, 1792, [1.7, 0.8, 0.7, 0.9, 0.7, 0.8, 1.8], ["Plate uji", "Algoritma", "Sel uji", "Balanced acc.", "MCC", "ROC AUC", "Sensitivitas laten / aktif / ditekan"], [
    ["DiversitySet3 Plate1", "RF", "4.070", "0,760", "0,552", "0,888", "0,582 / 0,829 / 0,870"],
    ["DiversitySet3 Plate1 Repeat", "RF", "5.081", "0,784", "0,649", "0,916", "0,730 / 0,770 / 0,853"],
    ["DiversitySet3 Plate2", "RF", "3.179", "0,734", "0,516", "0,871", "0,569 / 0,780 / 0,853"],
    ["DiversitySet3 Plate3", "RF", "5.971", "0,798", "0,681", "0,928", "0,676 / 0,796 / 0,922"],
    ["DiversitySet3 Plate4", "RF", "4.587", "0,790", "0,658", "0,926", "0,771 / 0,785 / 0,814"],
    ["DiversitySet3 Plate5", "RF", "4.469", "0,776", "0,651", "0,921", "0,776 / 0,771 / 0,781"],
    ["OncologySet", "SVM", "4.896", "0,761", "0,639", "0,914", "0,805 / 0,746 / 0,733"]], hl=(2,), fs=15, pad=7, name="Tabel IV.8")
table(S, 64, 530, 1200, [1.3, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9], ["Kelas", "Kemiringan rerata", "median", "I akhir rerata", "median", "Rasio akhir/awal", "median"], [
    ["Aktif (TNF)", "79,0", "58,2", "2.399", "2.095", "2,20", "1,95"],
    ["Laten", "23,6", "14,3", "1.686", "1.486", "1,36", "1,23"],
    ["Ditekan (Alp)", "−16,8", "−12,3", "997", "951", "0,85", "0,85"]], fs=15, pad=8, name="Tabel IV.9")
kpi(S, 1296, 530, 270, 180, "0,022", "SD BA antar-plate", "BA 0,734–0,798")
callout(S, 64, 736, 1792, 100, "Sensitivitas kelas laten paling bervariasi antar-plate (0,569–0,805), sedangkan kelas aktif (0,746–0,829) dan ditekan (0,733–0,922) lebih stabil; Plate2 terendah dengan sel paling sedikit (3.179).", fs=19)
kpi(S, 1586, 530, 270, 180, "0,78", "BA dengan 8.259 sel", "≈ hasil dengan 32.253 sel")
takeaway(S, None, 806, "Kemiringan positif besar pada sel aktif, kecil pada laten, dan negatif pada ditekan. Menambah data 4× tidak menaikkan kinerja, jadi batasnya ada pada informasi fitur, bukan jumlah sel.")
source(S, "Sumber: Tabel IV.8, IV.9, dan IV.1.4 naskah; dataset Illinois [19]. Intensitas dalam satuan sembarang; kemiringan dalam intensitas per jam.")

# 9. Perbandingan algoritma
S = slide("N9 · Perbandingan Algoritma", "has", "Perbandingan algoritma: perbedaan berarti hanya muncul pada Model C", nexty())
text(S, "Model A · hidup dan mati (skema per percobaan)", 64, 146, size=18, bold=True, color=NAVY)
table(S, 64, 178, 1792, [2.2, 1.3, 1.2, 1.2, 1.0, 1.0], ["Algoritma", "Balanced acc. [CI 95%]", "MCC [CI 95%]", "ROC AUC [CI 95%]", "Sens. (mati)", "Spes. (hidup)"], [
    ["Regresi logistik", "0,895 [0,88–0,91]", "0,794 [0,77–0,82]", "0,942 [0,93–0,95]", "0,862", "0,927"],
    ["Random forest", "0,900 [0,89–0,91]", "0,804 [0,78–0,83]", "0,957 [0,95–0,97]", "0,866", "0,933"],
    ["SVM", "0,900 [0,89–0,91]", "0,808 [0,78–0,83]", "0,955 [0,94–0,96]", "0,855", "0,944"],
    ["Model utama (SVM 2, RF 2 lipatan)", "0,898 [0,88–0,91]", "0,800 [0,77–0,83]", "0,955 [0,95–0,96]", "0,863", "0,932"]], hl=(3,), fs=15, pad=7)
text(S, "Model C · laten, aktif, ditekan (skema per plate)", 64, 414, size=18, bold=True, color=NAVY)
table(S, 64, 446, 1792, [2.2, 1.3, 1.2, 1.2, 1.6, 1.6], ["Algoritma", "Balanced acc. [CI 95%]", "MCC [CI 95%]", "ROC AUC makro", "Sens. laten / aktif / ditekan", "Spes. laten / aktif / ditekan"], [
    ["Regresi logistik", "0,736 [0,73–0,74]", "0,553 [0,55–0,56]", "0,879 [0,88–0,88]", "0,583 / 0,746 / 0,878", "0,811 / 0,841 / 0,889"],
    ["Random forest", "0,776 [0,77–0,78]", "0,630 [0,62–0,64]", "0,910 [0,91–0,91]", "0,695 / 0,789 / 0,845", "0,820 / 0,855 / 0,944"],
    ["SVM", "0,765 [0,76–0,77]", "0,624 [0,62–0,63]", "0,903 [0,90–0,91]", "0,747 / 0,744 / 0,803", "0,775 / 0,875 / 0,958"],
    ["Model utama (RF 6, SVM 1 lipatan)", "0,773 [0,77–0,78]", "0,627 [0,62–0,63]", "0,907 [0,91–0,91]", "0,704 / 0,782 / 0,833", "0,811 / 0,859 / 0,946"]], hl=(3,), fs=15, pad=7)
for i, (h, b) in enumerate([("Model A", "Ketiga algoritma ≈ 0,90; regresi logistik hampir menyamai, kelas hampir terpisah linear."),
                            ("Model B", "ROC AUC sama untuk ketiganya (1,000 dan 0,812): keputusan berupa ambang hitungan."),
                            ("Model C", "RF +0,040 BA dan +0,031 AUC dibanding LR (CI tidak tumpang tindih); 23–25 vs 2–3 menit."),
                            ("Optimisme", "Memilih di data uji akan menaikkan BA 0,002 (A), 0,049 (B), 0,003 (C).")]):
    card(S, 64 + i * 452, 676, 432, 160, h, [b], fs=15, tfs=18)
takeaway(S, None, 884, "SVM memberi sensitivitas laten tertinggi (0,747) tetapi ditekan terendah (0,803): pilihan algoritma menggeser keseimbangan kesalahan antarkelas.")
source(S, "Sumber: Tabel IV.3, IV.7, dan IV.2.3 naskah.")

# 10. Validasi, permutasi, ketahanan
S = slide("N10 · Validasi dan Ketahanan", "has", "Validasi dan ketahanan: kinerja bukan efek batch atau kebetulan", nexty())
table(S, 64, 150, 1792, [1.0, 1.1, 1.1, 0.7, 1.9, 0.9, 0.9], ["Model", "BA per kelompok", "BA k-fold per sel", "Selisih", "BA label acak: rata-rata (P95), algoritma", "Pengacakan", "Nilai p"], [
    ["A", "0,898", "0,908", "0,010", "0,502 (0,521), SVM", "100", "< 0,01"],
    ["B (kapsid)", "0,820", "0,869", "0,049", "0,499 (0,571), regresi logistik", "200", "< 0,01"],
    ["C", "0,773", "0,792", "0,019", "0,321 (0,329), regresi logistik", "100", "< 0,01"]], fs=15, pad=8, name="Tabel IV.10")
table(S, 64, 382, 1792, [0.5, 1.7, 1.7, 1.7, 1.4], ["Model", "Pengaturan yang divariasikan", "Rentang", "Hasil", "Sumber"], [
    ["B", "Ambang detektor LoG", "0,03–0,20 (acuan 0,08)", "ROC AUC 0,86–0,97", "Uji pendahuluan, LR"],
    ["B", "Skala titik maksimum (σ)", "2–5 piksel", "ROC AUC 0,906 (tetap)", "Uji pendahuluan, LR"],
    ["B", "Lebar cincin perinuklear", "0,75–3,5 µm", "ROC AUC 0,91–0,93", "Uji pendahuluan, LR"],
    ["B", "Persentil atas skala intensitas", "99,5–99,99", "ROC AUC 0,90–0,97", "Uji pendahuluan, LR"],
    ["A", "Batas mask digeser", "−1 sampai +2 piksel", "ROC AUC 0,909–0,943", "exp1, per donor"],
    ["A", "Mask buatan sendiri", "IoU median 0,61", "ROC AUC 0,923–0,950", "exp1, per donor"],
    ["C", "Ekstraksi sendiri, sumur K16", "404 lintasan", "r = 0,985 vs penulis", "Uji pendahuluan"],
    ["C", "Ekstraksi sendiri, 4 sumur kontrol", "1.185 sel", "korelasi AUC 0,97; transfer 0,86–0,92", "Uji pendahuluan"]], fs=15, pad=6, name="Tabel IV.11")
takeaway(S, None, 884, "Selisih skema < 0,02 pada A dan C; label acak tidak pernah mencapai nilai teramati (p = 1/101 dan 1/201). Fitur inti Lamin B1 justru bocor 0,31–0,38. Tiga run Colab memberi metrik identik.")
source(S, "Sumber: Tabel IV.10, IV.11, dan IV.1.5–IV.1.6 naskah. 28 variasi detektor Model B: median ROC AUC 0,91.")

# 11. Keterbatasan
S = slide("N11 · Keterbatasan", "has", "Keterbatasan: batas utama ada pada label dan jumlah percobaan", nexty())
ket = [("Label paparan", "Model B diuji pada 100 sel, 2 lipatan; CI ROC AUC 0,75–0,90; data latih 32 atau 68 sel."),
       ("Sel Jurkat", "Bukan sel T CD4 primer; lintasan dihitung penulis, ekstraksi sendiri baru 1 sumur demo + 4 sumur kontrol."),
       ("Label ahli Essig", "Mungkin dibantu kanal pewarna, sehingga kesesuaian dengan label pewarna tidak sepenuhnya independen."),
       ("Komputasi Model C", "SVM dengan subsampel 6.000 sel per lipatan; uji permutasi memakai regresi logistik."),
       ("Cakupan uji", "Ketahanan B tanpa pencarian parameter; kelompok fitur, mask, dan galeri A hanya pada exp1."),
       ("Selang kepercayaan", "Bootstrap atas sel, bukan kelompok, jadi lebih sempit; SD antar-plate Model C 0,022."),
       ("Uji permutasi", "Memakai algoritma tetap, tidak mengulang seluruh prosedur pemilihan algoritma."),
       ("Metadata heiDATA", "Jenis kamera dan NA objektif tidak dilaporkan; analisis pencuplikan memakai NA contoh.")]
for i, (h, b) in enumerate(ket):
    r, c = divmod(i, 4)
    card(S, 64 + c * 452, 150 + r * 340, 432, 320, f"{i+1}. {h}", [b], fs=19, tfs=20)
takeaway(S, None, 828, "Keterbatasan ini tidak membatalkan hasil, tetapi menentukan cara membaca angka Model B dan menjadi dasar langsung tujuh saran penelitian lanjutan.")
source(S, "Sumber: Bab IV.2.6 naskah.")

# 12. Saran
S = slide("N12 · Saran", "kes", "Saran: tujuh langkah untuk menguji rantai utuh dan memperkuat label", nexty())
sar = [("Dataset berlabel lengkap", "viabilitas, infeksi, dan ekspresi pada sel yang sama (mis. IFC sel T CD4 primer + reporter + pewarna viabilitas) agar rantai utuh dapat diuji."),
       ("Konfirmasi infeksi per sel", "dengan penanda produk virus atau sintesis DNA virus; tambah percobaan dengan kontrol Mock."),
       ("Sel primer dan citra mentah", "uji Model C pada sel T CD4 primer dengan lintasan yang diekstraksi sendiri dari seluruh citra."),
       ("Optika 3D dan SNR", "fitur dari z-stack 3D, bukan MIP; dekonvolusi untuk menemukan kapsid redup."),
       ("Penyaringan kualitas objek", "buang sel ganda, terpotong tepi, dan citra kabur sebelum Model A."),
       ("Validasi eksternal", "data dari laboratorium atau alat pencitraan lain."),
       ("Ambang dan kriteria", "sesuaikan dengan kesalahan termahal (mati, terinfeksi, laten); permutasi mengulang seluruh prosedur.")]
for i, (h, b) in enumerate(sar):
    r, c = divmod(i, 4)
    w = 432
    card(S, 64 + c * 452, 150 + r * 340, w, 320, f"{i+1}. {h}", [b], fs=19, tfs=20, accent=GOLD if i == 0 else None)
kpi(S, 64 + 3 * 452, 490, 432, 320, "#1", "saran terpenting", "Tanpa dataset berlabel lengkap, kerangka bertingkat hanya dapat diuji per tahap, bukan sebagai satu rantai.", bigsize=72)
takeaway(S, None, 828, "Saran 1–3 memperbaiki data dan label, saran 4–5 memperbaiki pengukuran optik, dan saran 6–7 memperbaiki evaluasi model.")
source(S, "Sumber: Bab V.2 naskah.")

# ---------------------------------------------------------------- existing slide edits
refs = json.load(open(sys.argv[2], encoding="utf-8"))
half = (len(refs) + 1) // 2
add("node.set", {"ids": [1799], "visible": False})
for j, chunk in enumerate([refs[:half], refs[half:]]):
    text(1773, "\n".join(chunk), 64 + j * 912, 165, w=880, size=16, color=TXT, lh="130%", name=f"Pustaka kolom {j+1}",
         extra={"paragraphSpacing": 9})
add("node.set", {"ids": [1777], "characters": "Daftar Pustaka: rujukan dalam presentasi (nomor sesuai naskah)"})

# Tafsiran: bar label was clipped
add("node.set", {"ids": [2345], "width": 760, "x": 580})

# ---------------------------------------------------------------- order, position, numbering
NS = dict(new_slides)
OLD = {1154: "Sampul", 1231: "Ringkasan Eksekutif", 1189: "Agenda", 1276: "Masalah dan Tujuan", 1443: "Kerangka Bertingkat",
       1916: "Data", 2347: "Contoh Citra", 2374: "Rantai Citra", 1360: "Fitur", 1566: "Validasi", 1812: "Metrik",
       2104: "Model A", 1495: "Model B", 2187: "Model C", 2401: "Matriks Konfusi", 2258: "Tafsiran Fisis",
       2010: "Keputusan Rekayasa", 1655: "Kesimpulan dan Saran", 1773: "Daftar Pustaka", 1800: "Penutup / Tanya Jawab",
       2428: "Cadangan Rumus Fitur", 2455: "Cadangan Aturan Kapsid", 2482: "Cadangan Essig", 2509: "Cadangan Skema Validasi"}
ORDER = [1154, 1231, 1189, "N1", 1276, "N2", 1443, 1916, 2347, 2374, "N3", 1360, "N4", 1566, 1812, "N5", 2104, "N6",
         1495, "N7", 2187, "N8", 2401, "N9", "N10", 2258, 2010, "N11", 1655, "N12", 1773, 1800, 2428, 2455, 2482, 2509]
NOPAGE = {1154, 1189, 1800}
for i, o in enumerate(ORDER):
    num = i + 1
    if isinstance(o, int):
        sid = o; label = OLD[o]
    else:
        key = next(k for k in NS if k.startswith(o + " "))
        sid = ref(NS[key], "ids/0"); label = key.split(" · ", 1)[1]
    add("node.set", {"ids": [sid], "x": (i % 3) * 2040, "y": (i // 3) * 1200, "name": f"{num:02d} · {label}"})
    if o not in NOPAGE:
        pn = nid("p")
        add("node.find", {"root": sid, "name": "Page Number"}, pn)
        add("node.set", {"ids": ref(pn, "ids"), "characters": str(num)})

json.dump(cmds, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False)
json.dump([k for k, _ in new_slides], open(sys.argv[1] + ".slides.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(cmds), "commands;", len(new_slides), "slides")
