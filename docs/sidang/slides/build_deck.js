// Slide sidang skripsi (15 menit, 15 slide) -> Slide_Sidang_Rahul.pptx
// Jalankan dari folder ini (PowerShell):  $env:NODE_PATH = (Resolve-Path node_modules).Path; node build_deck.js
// Angka dari results/final (run 20261201-0836-a147350) dan naskah (thesis/*.tex, 5 Des 2026).
const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const RDS = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa6");
const SKILL = "C:/Users/Qenuarally/.claude/skills/synced/994c9442-88c0-4d01-a137-aabf0c7c5d9d_baf7e088-c07f-4406-a28c-1421b3a33b6c/pptx";
const { applyTheme } = require(path.join(SKILL, "scripts/apply_theme.js"));

const OUT = "Slide_Sidang_Rahul.pptx";
const A = (f) => path.join(__dirname, "assets", f);

// Warna slide bimbingan (navy & emas UGM) + pendukung
const HEX = { navy: "0B3D6B", gold: "F2C200", ink: "1B2A3A", pale: "F2F5F9", line: "9FB3CF", mid: "3E7CB1",
  red: "C0392B", soft: "5A6778", white: "FFFFFF", ice: "CFDDEE", goldT: "FBEFC4", redT: "F8DEDA", blueT: "DCE6F2" };
const THEME = {
  name: "Sidang Rahul", headFontFace: "Poppins", bodyFontFace: "Poppins",
  colors: { dk1: HEX.ink, lt1: HEX.white, dk2: HEX.navy, lt2: HEX.pale, accent1: HEX.navy, accent2: HEX.gold,
    accent3: HEX.mid, accent4: HEX.red, accent5: HEX.line, accent6: HEX.soft, hlink: HEX.navy, folHlink: HEX.soft },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Sidang Skripsi - Klasifikasi Kondisi Sel T CD4";
pres.author = "Rahul Ghulam Hidayatulloh";
const C = pres.SchemeColor;
const S = pres.shapes;

async function icon(name, hex) {
  const svg = RDS.renderToStaticMarkup(React.createElement(fa[name], { color: "#" + hex, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

// ---------- Layouts ----------
const SECTIONS = ["Pendahuluan", "Metode", "Hasil", "Kesimpulan"];
const NAVX = [0.6, 1.85, 2.85, 3.7];
const NAVW = [1.15, 0.9, 0.75, 1.2];
function navObjects(active) {
  return SECTIONS.map((s, i) => ({
    text: {
      text: s,
      options: {
        x: NAVX[i], y: 7.02, w: NAVW[i], h: 0.28, margin: 0, fontSize: 10, valign: "middle",
        bold: i === active, color: i === active ? C.text2 : C.accent5,
        underline: i === active ? { style: "sng", color: HEX.gold } : undefined,
      },
    },
  }));
}
function footerRight(dark) {
  return {
    text: {
      text: "Sidang Skripsi · Teknik Fisika UGM",
      options: { x: 8.75, y: 7.02, w: 3.5, h: 0.28, margin: 0, fontSize: 10, align: "right", valign: "middle",
        color: dark ? C.accent5 : C.accent6 },
    },
  };
}
for (let i = 0; i < SECTIONS.length; i++) {
  pres.defineSlideMaster({
    title: "KONTEN_" + SECTIONS[i].toUpperCase(),
    background: { color: HEX.white },
    margin: [0.4, 0.6, 0.6, 0.6],
    objects: [
      { image: { x: 12.33, y: 0.3, w: 0.58, h: 0.6, path: A("logo_ugm.png") } },
      ...navObjects(i),
      footerRight(false),
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 11.4, h: 0.95, fontSize: 24,
        bold: false, color: C.text2, valign: "top", align: "left", margin: 0 }, text: "" } },
    ],
    slideNumber: { x: 12.4, y: 7.02, w: 0.5, h: 0.28, fontSize: 10, color: C.accent6, align: "right" },
  });
}
pres.defineSlideMaster({
  title: "GELAP",
  background: { color: HEX.navy },
  objects: [
    footerRight(true),
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 11.2, h: 0.95, fontSize: 26,
      bold: true, color: C.background1, valign: "top", align: "left", margin: 0 }, text: "" } },
  ],
  slideNumber: { x: 12.4, y: 7.02, w: 0.5, h: 0.28, fontSize: 10, color: C.accent5, align: "right" },
});
pres.defineSlideMaster({
  title: "SAMPUL",
  background: { color: HEX.navy },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 1.75, w: 8.6, h: 2.3, fontSize: 30,
      bold: true, color: C.background1, valign: "top", align: "left", margin: 0 }, text: "" } },
  ],
});

// ---------- Helpers ----------
function T(slide, text, o) {
  slide.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 14, color: C.text1, valign: "top",
    fit: "none" }, o));
}
function darkLogo(slide) { // lingkaran putih + logo; bentuk di layout hilang saat impor ke Google Slides
  slide.addShape(S.OVAL, { x: 12.2, y: 0.22, w: 0.82, h: 0.82, fill: { color: C.background1 }, line: { color: C.background1 },
    objectName: "latar logo" });
  slide.addImage({ path: A("logo_ugm.png"), x: 12.33, y: 0.33, w: 0.58, h: 0.6 });
}
// "k" + subskrip "p" (huruf ₚ tidak ada di Poppins)
const KP = (pre, post, o = {}) => [{ text: pre + "k", options: Object.assign({}, o) },
  { text: "p", options: Object.assign({ subscript: true }, o) }, { text: post, options: Object.assign({}, o) }];
function title(slide, label, msg) {
  slide.addText([{ text: label + ": ", options: { bold: true } }, { text: msg }], { placeholder: "title" });
}
function card(slide, x, y, w, h, o = {}) {
  const opt = { x, y, w, h, rectRadius: 0.08, fill: { color: o.fill || C.background2 },
    line: { color: o.line || C.accent5, width: o.lineW || 0.75 }, objectName: o.name || "kartu" };
  slide.addShape(S.ROUNDED_RECTANGLE, opt);
}
function band(slide, x, y, w, text, o = {}) { // pita judul kartu
  slide.addShape(S.ROUNDED_RECTANGLE, { x, y, w, h: o.h || 0.4, rectRadius: 0.06,
    fill: { color: o.fill || C.text2 }, line: { color: o.fill || C.text2 }, objectName: "pita" });
  T(slide, text, { x: x + 0.1, y, w: w - 0.2, h: o.h || 0.4, fontSize: o.fs || 13, bold: true,
    color: o.color || C.background1, align: "center", valign: "middle" });
}
function circleNum(slide, x, y, n, o = {}) {
  const d = o.d || 0.42;
  slide.addShape(S.OVAL, { x, y, w: d, h: d, fill: { color: o.fill || C.accent2 }, line: { color: o.fill || C.accent2 },
    objectName: "nomor" });
  T(slide, String(n), { x, y, w: d, h: d, fontSize: o.fs || 14, bold: true, color: o.color || C.text2,
    align: "center", valign: "middle" });
}
function iconCircle(slide, img, x, y, d, fill) {
  slide.addShape(S.OVAL, { x, y, w: d, h: d, fill: { color: fill || C.text2 }, line: { color: fill || C.text2 },
    objectName: "lingkaran ikon" });
  const p = d * 0.25;
  slide.addImage({ data: img, x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p });
}
function chevron(slide, x, y, w, h, fill) {
  slide.addShape(S.CHEVRON, { x, y, w, h, fill: { color: fill || C.accent5 }, line: { color: fill || C.accent5 },
    objectName: "panah" });
}
function takeaway(slide, x, y, w, h, label, text) { // kotak "Poin kunci"
  card(slide, x, y, w, h, { fill: C.text2, line: C.text2, name: "poin kunci" });
  T(slide, label, { x: x + 0.25, y, w: 1.7, h, fontSize: 14, bold: true, color: C.accent2, valign: "middle" });
  T(slide, text, { x: x + 2.0, y, w: w - 2.25, h, fontSize: 14, color: C.background1, valign: "middle" });
}
function cell(text, o = {}) {
  return { text, options: Object.assign({ fontFace: "Poppins", fontSize: 12, color: HEX.ink, valign: "middle", margin: [3, 5, 3, 5] }, o) };
}
const B = { type: "solid", pt: 0.75, color: HEX.line };
const H = (t) => cell(t, { bold: true, color: HEX.white, fill: { color: HEX.navy }, fontSize: 13, align: "center" });
const L = (t) => cell(t, { bold: true, color: HEX.navy, fill: { color: HEX.pale } });
function stats4(slide, st) { // 4 angka di bawah matriks konfusi
  st.forEach((v, i) => {
    const x = 0.6 + (i % 2) * 2.25, y = 3.95 + Math.floor(i / 2) * 0.92;
    T(slide, v[0], { x, y, w: 2.1, h: 0.55, fontSize: i === 0 ? 30 : 24, bold: true, color: v[2] });
    T(slide, v[1], { x, y: y + 0.55, w: 2.1, h: 0.28, fontSize: 12, color: C.text1 });
  });
}
function cmTable(slide, x, y, w, rowsLab, colsLab, m, fnCells, fpCells, colW) {
  const head = [cell("Sebenarnya \\ Prediksi", { bold: true, fontSize: 11, color: HEX.soft, fill: { color: HEX.pale } }),
    ...colsLab.map((c2) => H(c2))];
  const body = rowsLab.map((r, i) => [L(r), ...m[i].map((v, j) => {
    const key = i + "," + j;
    const diag = i === j;
    const fill = diag ? HEX.blueT : fnCells.includes(key) ? HEX.redT : fpCells.includes(key) ? HEX.goldT : HEX.white;
    const color = fnCells.includes(key) ? HEX.red : HEX.navy;
    return cell(v, { align: "center", fontSize: 14, bold: diag || fnCells.includes(key), color, fill: { color: fill } });
  })]);
  slide.addTable([head, ...body], { x, y, w, colW, border: B, rowH: 0.62 });
}

async function main() {
  const ic = {};
  for (const [k, n, c] of [
    ["virus", "FaVirus", HEX.white], ["flask", "FaFlask", HEX.white], ["mic", "FaMicroscope", HEX.white],
    ["eye", "FaEye", HEX.white], ["hand", "FaHand", HEX.white], ["scale", "FaScaleUnbalanced", HEX.white],
    ["layer", "FaLayerGroup", HEX.white], ["sun", "FaSun", HEX.white], ["dot", "FaCircleDot", HEX.white],
    ["wave", "FaChartLine", HEX.white],
  ]) ic[k] = await icon(n, c);

  // ===== 1. Sampul =====
  pres.addSection({ title: "Pendahuluan" });
  let s = pres.addSlide({ masterName: "SAMPUL", sectionTitle: "Pendahuluan" });
  s.addShape(S.OVAL, { x: 0.7, y: 0.55, w: 0.95, h: 0.95, fill: { color: C.background1 }, line: { color: C.background1 },
    objectName: "latar logo" });
  s.addImage({ path: A("logo_ugm.png"), x: 0.83, y: 0.66, w: 0.7, h: 0.73 });
  T(s, "SIDANG SKRIPSI", { x: 1.9, y: 0.68, w: 6, h: 0.32, fontSize: 14, bold: true, color: C.accent2, charSpacing: 3 });
  T(s, "Departemen Teknik Nuklir dan Teknik Fisika · Universitas Gadjah Mada", { x: 1.9, y: 1.0, w: 8, h: 0.3,
    fontSize: 12, color: C.accent5 });
  s.addText("Klasifikasi Kondisi Sel T CD4 pada Infeksi HIV Berdasarkan Citra Mikroskopi Optik Menggunakan Machine Learning",
    { placeholder: "title" });
  T(s, "Rahul Ghulam Hidayatulloh", { x: 0.7, y: 4.75, w: 7, h: 0.45, fontSize: 20, bold: true, color: C.background1 });
  T(s, "23/519760/TK/57266", { x: 0.7, y: 5.2, w: 7, h: 0.32, fontSize: 14, color: C.accent5 });
  T(s, [{ text: "Pembimbing: ", options: { bold: true, color: C.accent2 } },
    { text: "Ir. Nopriadi, S.T., M.Sc., Ph.D., IPM", options: { color: C.background1 } }],
    { x: 0.7, y: 5.75, w: 8, h: 0.32, fontSize: 14 });
  T(s, "Desember 2026", { x: 0.7, y: 6.6, w: 4, h: 0.3, fontSize: 12, color: C.accent5 });
  const tiers = [["A", "Hidup atau mati"], ["B", "Terinfeksi atau tidak"], ["C", "Aktif · laten · ditekan"]];
  tiers.forEach(([m, t], i) => {
    const y = 1.9 + i * 1.45;
    s.addShape(S.OVAL, { x: 10.05, y, w: 1.0, h: 1.0, fill: { color: C.text2 }, line: { color: C.accent2, width: 2.5 },
      objectName: "model " + m });
    T(s, m, { x: 10.05, y, w: 1.0, h: 1.0, fontSize: 30, bold: true, color: C.accent2, align: "center", valign: "middle" });
    T(s, "Model " + m, { x: 11.2, y: y + 0.18, w: 1.9, h: 0.3, fontSize: 12, bold: true, color: C.accent2 });
    T(s, t, { x: 11.2, y: y + 0.48, w: 1.95, h: 0.5, fontSize: 12, color: C.background1 });
    if (i < 2) s.addShape(S.LINE, { x: 10.55, y: y + 1.0, w: 0, h: 0.45, line: { color: C.accent2, width: 1.5, endArrowType: "triangle" } });
  });
  s.addNotes("Assalamualaikum. Saya Rahul, akan memaparkan skripsi tentang klasifikasi kondisi sel T CD4 pada infeksi HIV " +
    "dari citra mikroskopi optik dengan machine learning. Kondisi sel dinilai bertingkat oleh tiga model: A hidup atau mati, " +
    "B terinfeksi atau tidak, C keadaan ekspresi gen HIV.");

  // ===== 2. Inti temuan (BLUF) =====
  s = pres.addSlide({ masterName: "GELAP", sectionTitle: "Pendahuluan" });
  darkLogo(s);
  s.addText("Inti temuan: fitur fisis dan machine learning klasik mengenali kondisi sel pada data yang belum pernah dilihat",
    { placeholder: "title" });
  const bluf = [
    ["Model A · hidup atau mati", "0,863", "sensitivitas sel mati", "122 dari 891 sel mati terlewat", "ROC AUC 0,955"],
    ["Model B · terinfeksi atau tidak", "0,639", "sensitivitas sel terinfeksi", "spesifisitas 1,000 (tidak ada salah tuduh)", "ROC AUC 0,828"],
    ["Model C · aktif, laten, ditekan", "0,704", "sensitivitas sel laten", "aktif 0,782 · ditekan 0,833", "ROC AUC 0,907"],
  ];
  bluf.forEach((b, i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.75, 3.8, 3.35, { fill: C.background1, line: C.background1, name: "kartu hasil" });
    band(s, x + 0.25, 1.95, 3.3, b[0], { fs: 12, fill: C.text2 });
    T(s, b[1], { x: x + 0.3, y: 2.55, w: 3.2, h: 0.95, fontSize: 48, bold: true, color: C.text2 });
    T(s, b[2], { x: x + 0.3, y: 3.5, w: 3.2, h: 0.35, fontSize: 14, bold: true, color: C.text1 });
    T(s, b[3], { x: x + 0.3, y: 3.9, w: 3.2, h: 0.55, fontSize: 12, color: C.accent6 });
    T(s, b[4], { x: x + 0.3, y: 4.55, w: 3.2, h: 0.35, fontSize: 13, bold: true, color: C.accent3 });
  });
  T(s, [{ text: "Sensitivitas = metrik utama, ", options: { bold: true, color: C.accent2 } },
    { text: "karena sel yang terlewat (FN) adalah kesalahan paling merugikan.", options: { color: C.background1 } }],
    { x: 0.6, y: 5.4, w: 12, h: 0.4, fontSize: 16 });
  T(s, "Semua angka dari data uji berupa percobaan, donor, atau plate yang tidak dipakai melatih · target ROC AUC ≥ 0,80 " +
    "tercapai di ketiga model · uji permutasi label p < 0,01", { x: 0.6, y: 5.9, w: 12, h: 0.6, fontSize: 13, color: C.accent5 });
  s.addNotes("Saya mulai dari hasil akhirnya. Pada data yang belum pernah dilihat model, sensitivitas sel mati 0,863, " +
    "sel terinfeksi 0,639, dan sel laten 0,704. Sensitivitas saya jadikan metrik utama karena kesalahan paling berbahaya " +
    "adalah sel yang terlewat. Ketiga model memenuhi target ROC AUC 0,80 dan lebih baik dari kebetulan.");

  // ===== 3. Situasi =====
  s = pres.addSlide({ masterName: "KONTEN_PENDAHULUAN", sectionTitle: "Pendahuluan" });
  title(s, "Situasi", "virus jauh di bawah batas resolusi cahaya, sehingga sel harus diberi penanda berpendar");
  const steps = [
    ["virus", "1 · Virus sangat kecil", "Virion HIV ±100 nm, sedangkan batas resolusi d = 0,61 λ / NA ≈ 0,26–0,72 µm"],
    ["flask", "2 · Diberi penanda", "Antibodi anti-kapsid berpendar, reporter GFP, pewarna Live-Dead"],
    ["mic", "3 · Dicitrakan", "Mikroskop konfokal, widefield time-lapse, imaging flow cytometry"],
    ["eye", "4 · Dinilai", "Menghitung titik kapsid di inti, mengamati intensitas dan bentuk sel"],
  ];
  steps.forEach((st, i) => {
    const x = 0.6 + i * 3.1;
    card(s, x, 1.55, 2.75, 3.3, { name: "langkah " + (i + 1) });
    iconCircle(s, ic[st[0]], x + 0.95, 1.8, 0.85);
    T(s, st[1], { x: x + 0.2, y: 2.85, w: 2.35, h: 0.4, fontSize: 15, bold: true, color: C.text2, align: "center" });
    T(s, st[2], { x: x + 0.2, y: 3.3, w: 2.35, h: 1.4, fontSize: 13, color: C.text1, align: "center" });
    if (i < 3) chevron(s, x + 2.8, 3.0, 0.25, 0.4, C.accent2);
  });
  takeaway(s, 0.6, 5.2, 12.1, 1.3, "Poin kunci",
    "Informasi penting ada pada letak dan bentuk sinyal di citra (titik kapsid di dalam inti, perubahan tekstur, " +
    "perubahan intensitas terhadap waktu), bukan sekadar terang atau gelap.");
  s.addNotes("Bagaimana selama ini sel terinfeksi dikenali? Virusnya sekitar 100 nanometer, jauh di bawah batas resolusi " +
    "cahaya 0,61 lambda per NA. Karena itu bagian yang dicari diberi penanda berpendar, dicitrakan dengan mikroskop, " +
    "lalu citranya dinilai, misalnya dengan menghitung titik kapsid di dalam inti.");

  // ===== 4. Masalah =====
  s = pres.addSlide({ masterName: "KONTEN_PENDAHULUAN", sectionTitle: "Pendahuluan" });
  title(s, "Masalah", "penilaian citra masih manual, subjektif, dan tidak dapat diperbesar skalanya");
  const probs = [
    ["hand", "Manual dan lambat", "Titik kapsid di dalam inti dikurasi satu per satu pada setiap irisan-z di Fiji.", "Ananth dkk., 2024"],
    ["scale", "Subjektif", "Ambang ditetapkan sembarang: “an arbitrary threshold of 35”. Penilai berbeda dapat memberi hasil berbeda.", "Ananth dkk., 2024"],
    ["layer", "Tidak skalabel", "Analisis citra sel dikerjakan “in a highly manual and subjective manner” dan “not scalable”.", "Hennig dkk., 2017"],
  ];
  probs.forEach((p, i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.55, 3.8, 2.85, { name: "masalah " + (i + 1) });
    iconCircle(s, ic[p[0]], x + 0.25, 1.75, 0.7, C.accent4);
    T(s, p[1], { x: x + 1.1, y: 1.87, w: 2.5, h: 0.45, fontSize: 16, bold: true, color: C.accent4, valign: "middle" });
    T(s, p[2], { x: x + 0.25, y: 2.65, w: 3.3, h: 1.2, fontSize: 13, color: C.text1 });
    T(s, p[3], { x: x + 0.25, y: 3.95, w: 3.3, h: 0.3, fontSize: 11, italic: true, color: C.accent6 });
  });
  band(s, 0.6, 4.7, 3.2, "Rumusan masalah", { fs: 14 });
  const rm = ["Bagaimana mengekstraksi fitur fisis yang dapat ditafsirkan dari citra sel T CD4?",
    "Bagaimana kinerja ML klasik pada percobaan, donor, atau plate yang berbeda?",
    "Fitur apa yang paling membedakan kondisi sel, dan apa arti fisisnya?"];
  rm.forEach((r, i) => {
    const x = 0.6 + i * 4.1;
    circleNum(s, x, 5.3, i + 1);
    T(s, r, { x: x + 0.55, y: 5.25, w: 3.3, h: 1.1, fontSize: 13, color: C.text1 });
  });
  s.addNotes("Masalahnya, penilaian citra itu masih manual. Pada penelitian rujukan saya, Ananth 2024, titik kapsid dikurasi " +
    "satu per satu di setiap irisan-z dengan ambang yang ditetapkan sembarang. Hennig 2017 menyebut cara ini manual, " +
    "subjektif, dan tidak skalabel. Dari situ muncul tiga rumusan masalah.");

  // ===== 5. Tujuan & kerangka =====
  s = pres.addSlide({ masterName: "KONTEN_PENDAHULUAN", sectionTitle: "Pendahuluan" });
  title(s, "Tujuan", "klasifikasi bertingkat tiga model, setiap model dilatih di datasetnya sendiri");
  const tuj = ["Mengekstraksi fitur fisis beserta definisi fisis dan rumus matematisnya",
    "Membangun model ML bertingkat dengan target ROC AUC ≥ 0,80 pada data uji baru",
    "Mengevaluasi dengan validasi bersarang per kelompok; sensitivitas sebagai metrik utama",
    "Mengidentifikasi fitur terpenting dan menafsirkan arti fisisnya"];
  band(s, 0.6, 1.55, 5.6, "Empat tujuan penelitian", { fs: 14 });
  tuj.forEach((t, i) => {
    const y = 2.2 + i * 0.95;
    circleNum(s, 0.6, y, i + 1);
    T(s, t, { x: 1.15, y: y - 0.05, w: 5.05, h: 0.85, fontSize: 14, color: C.text1 });
  });
  const cas = [["Citra sel tunggal", null], ["Model A · hidup atau mati", "Essig · brightfield"],
    ["Model B · terinfeksi atau tidak", "heiDATA · fluoresensi kapsid"],
    ["Model C · aktif, laten, ditekan", "Illinois · lintasan GFP"]];
  const outs = [null, "mati", "tidak terinfeksi", null];
  cas.forEach((c2, i) => {
    const y = 1.55 + i * 1.18;
    card(s, 6.9, y, 3.9, 0.82, { fill: i === 0 ? C.background2 : C.text2, line: i === 0 ? C.accent5 : C.text2, name: "tahap " + i });
    T(s, c2[0], { x: 7.05, y: y + (c2[1] ? 0.08 : 0.2), w: 3.6, h: 0.4, fontSize: 14, bold: true,
      color: i === 0 ? C.text2 : C.background1, align: "center" });
    if (c2[1]) T(s, c2[1], { x: 7.05, y: y + 0.45, w: 3.6, h: 0.3, fontSize: 12, color: C.accent2, align: "center" });
    if (i < 3) s.addShape(S.LINE, { x: 8.85, y: y + 0.82, w: 0, h: 0.36, line: { color: C.text2, width: 1.5, endArrowType: "triangle" } });
    if (outs[i]) {
      s.addShape(S.LINE, { x: 10.8, y: y + 0.41, w: 0.45, h: 0, line: { color: C.accent6, width: 1.25, endArrowType: "triangle" } });
      card(s, 11.3, y + 0.13, 1.45, 0.56, { fill: C.background1, line: C.accent6, name: "keluaran" });
      T(s, outs[i], { x: 11.3, y: y + 0.13, w: 1.45, h: 0.56, fontSize: 12, color: C.text1, align: "center", valign: "middle" });
    }
  });
  T(s, "Dataset tidak digabung: model gabungan hanya mengenali asal dataset (akurasi 0,99–1,00), bukan kondisi sel.",
    { x: 6.9, y: 6.25, w: 5.9, h: 0.6, fontSize: 12, italic: true, color: C.accent6 });
  s.addNotes("Tujuannya empat, sesuai rumusan masalah. Kondisi sel disusun bertingkat: Model A hidup atau mati, sel hidup " +
    "masuk Model B terinfeksi atau tidak, sel terinfeksi masuk Model C aktif, laten, atau ditekan. Dataset tidak digabung " +
    "karena saat digabung model hanya mengenali asal datasetnya.");

  // ===== 6. Data & rantai pembentukan citra =====
  pres.addSection({ title: "Metode" });
  s = pres.addSlide({ masterName: "KONTEN_METODE", sectionTitle: "Metode" });
  title(s, "Data", "tiga dataset publik dengan rantai pembentukan citra yang berbeda");
  const chain = ["Objek & penanda", "Optik (NA)", "Sensor", "Digitalisasi", "Rekonstruksi", "Fitur", "Model"];
  chain.forEach((c2, i) => {
    const x = 0.6 + i * 1.75;
    card(s, x, 1.5, 1.5, 0.5, { fill: i >= 5 ? C.accent2 : C.text2, line: i >= 5 ? C.accent2 : C.text2, name: "rantai" });
    T(s, c2, { x: x + 0.05, y: 1.5, w: 1.4, h: 0.5, fontSize: 11, bold: true, color: i >= 5 ? C.text2 : C.background1,
      align: "center", valign: "middle" });
    if (i < 6) chevron(s, x + 1.53, 1.62, 0.18, 0.26, C.accent5);
  });
  const rows6 = [
    [H("Tahap"), H("Essig · Model A"), H("heiDATA · Model B"), H("Illinois · Model C")],
    [L("Instrumen"), cell("ImageStreamX Mk II (imaging flow cytometry)"), cell("Konfokal spinning disk UltraVIEW VoX"), cell("Widefield Nikon Ti, time-lapse")],
    [L("Objektif"), cell("60×, NA 0,9"), cell("100× imersi minyak"), cell("10×, NA 0,45")],
    [L("Sensor"), cell("CCD mode TDI (sel bergerak)"), cell("Tidak dilaporkan di paper sumber"), cell("sCMOS Flash4.0, eksposur 100 ms")],
    [L("Piksel di sampel"), cell("0,3 µm"), cell("0,133 µm · 16 bit"), cell("0,646 µm · 16 bit")],
    [L("Rekonstruksi"), cell("Satu citra per sel"), cell("z-stack 0,2 µm → proyeksi intensitas maksimum"), cell("192 bingkai / 48 jam → lintasan GFP per sel")],
    [L("Data berlabel"), cell("2.173 sel · 4 percobaan"), cell("100 sel · 2 percobaan"), cell("32.253 sel · 7 plate")],
  ];
  s.addTable(rows6, { x: 0.6, y: 2.3, w: 12.1, colW: [2.2, 3.3, 3.3, 3.3], border: B, rowH: 0.5 });
  T(s, "Ukuran piksel di sampel = piksel sensor / perbesaran (Illinois: 6,5 µm / 10 ≈ 0,65 µm). Illinois di bawah Nyquist, " +
    "tetapi cukup karena fiturnya intensitas seluruh sel.", { x: 0.6, y: 6.05, w: 12.1, h: 0.6, fontSize: 12, italic: true, color: C.accent6 });
  s.addNotes("Datanya tiga dataset publik. Pembedanya ada pada cara citra terbentuk: Essig dari imaging flow cytometry " +
    "dengan CCD mode TDI, heiDATA dari konfokal spinning disk 100 kali, Illinois dari mikroskop widefield time-lapse 48 jam. " +
    "Ukuran piksel di sampel adalah piksel sensor dibagi perbesaran.");

  // ===== 7. Fitur fisis =====
  s = pres.addSlide({ masterName: "KONTEN_METODE", sectionTitle: "Metode" });
  title(s, "Fitur", "41 fitur fisis yang rumus dan arti fisisnya dapat dijelaskan");
  const feat = [
    ["dot", "heiDATA · 13 fitur", "Bentuk inti, intensitas Lamin B1, titik kapsid",
      [["Sirkularitas = 4πA / P²", "1 = lingkaran sempurna; turun bila inti tidak bulat"],
        ["Titik kapsid (LoG, σ 1–3 piksel)", "Bercak seukuran PSF; jumlah titik = batas bawah jumlah kapsid"]]],
    ["sun", "Essig · 19 fitur", "Bentuk, intensitas relatif latar, tekstur, gradien",
      [["Energi GLCM = Σ p(i,j)²", "Keteraturan tekstur antarpiksel bertetangga"],
        ["Gradien RMS = √( rerata |∇I|² )", "Ketajaman perubahan indeks bias di dalam sel"]]],
    ["wave", "Illinois · 9 fitur", "Tingkat, arah, dan fluktuasi intensitas GFP",
      [[KP("dI/dt = ", " − γI"), "Kemiringan = laju produksi − degradasi reporter"],
        ["Rasio akhir / awal intensitas", "Arah perubahan ekspresi selama 19 jam"]]],
  ];
  feat.forEach((f, i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.55, 3.8, 5.1, { name: "fitur " + i });
    iconCircle(s, ic[f[0]], x + 0.25, 1.75, 0.65);
    T(s, f[1], { x: x + 1.05, y: 1.75, w: 2.6, h: 0.35, fontSize: 15, bold: true, color: C.text2 });
    T(s, f[2], { x: x + 1.05, y: 2.1, w: 2.6, h: 0.5, fontSize: 11, color: C.accent6 });
    f[3].forEach((r, j) => {
      const y = 2.85 + j * 1.85;
      card(s, x + 0.2, y, 3.4, 0.6, { fill: C.background1, line: C.accent2, lineW: 1.25, name: "rumus" });
      T(s, r[0], { x: x + 0.3, y, w: 3.2, h: 0.6, fontSize: 13, bold: true, color: C.text2, align: "center", valign: "middle" });
      T(s, r[1], { x: x + 0.25, y: y + 0.72, w: 3.3, h: 0.9, fontSize: 13, color: C.text1 });
    });
  });
  s.addNotes("Dari setiap sel diekstraksi fitur fisis, total 41. Contohnya sirkularitas 4 pi A per P kuadrat, jumlah titik " +
    "kapsid yang dideteksi dengan Laplacian of Gaussian, energi GLCM untuk tekstur, dan kemiringan lintasan GFP yang " +
    "artinya laju produksi dikurangi degradasi.");

  // ===== 8. Latih / validasi / uji =====
  s = pres.addSlide({ masterName: "KONTEN_METODE", sectionTitle: "Metode" });
  title(s, "Validasi", "data uji selalu percobaan, donor, atau plate yang tidak pernah dilihat model");
  band(s, 0.6, 1.55, 6.6, "Validasi silang bersarang per kelompok", { fs: 14 });
  T(s, "Lapisan luar · leave-one-group-out", { x: 0.6, y: 2.15, w: 6.6, h: 0.3, fontSize: 13, bold: true, color: C.text2 });
  ["Kelompok 1", "Kelompok 2", "Kelompok 3", "Kelompok 4"].forEach((g, i) => {
    const uji = i === 3;
    card(s, 0.6 + i * 1.68, 2.5, 1.55, 0.75, { fill: uji ? C.accent2 : C.text2, line: uji ? C.accent2 : C.text2, name: "kelompok" });
    T(s, [{ text: uji ? "UJI" : "LATIH", options: { bold: true, breakLine: true } }, { text: g, options: { fontSize: 11 } }],
      { x: 0.6 + i * 1.68, y: 2.5, w: 1.55, h: 0.75, fontSize: 13, color: uji ? C.text2 : C.background1, align: "center", valign: "middle" });
  });
  T(s, "diulang sampai setiap kelompok pernah menjadi data uji (A 4 · B 2 · C 7 lipatan)",
    { x: 0.6, y: 3.33, w: 6.6, h: 0.3, fontSize: 11, italic: true, color: C.accent6 });
  s.addShape(S.LINE, { x: 3.0, y: 3.68, w: 0, h: 0.35, line: { color: C.text2, width: 1.5, endArrowType: "triangle" } });
  T(s, "Lapisan dalam · hanya di data latih, 3 lipatan", { x: 0.6, y: 4.08, w: 6.6, h: 0.3, fontSize: 13, bold: true, color: C.text2 });
  ["latih", "latih", "VALIDASI"].forEach((g, i) => {
    const v = i === 2;
    card(s, 0.6 + i * 1.68, 4.43, 1.55, 0.55, { fill: v ? C.background1 : C.accent3, line: C.accent3, lineW: 1.5, name: "lipatan dalam" });
    T(s, g, { x: 0.6 + i * 1.68, y: 4.43, w: 1.55, h: 0.55, fontSize: 12, bold: true, color: v ? C.accent3 : C.background1, align: "center", valign: "middle" });
  });
  T(s, "→ pilih hiperparameter dan algoritma (balanced accuracy validasi) → latih ulang di seluruh data latih → uji sekali",
    { x: 0.6, y: 5.1, w: 6.6, h: 0.6, fontSize: 12, color: C.text1 });
  const roles = [["Latih", "Menaksir parameter model (bobot regresi logistik, percabangan pohon)"],
    ["Validasi", "Memilih hiperparameter dan algoritma; mencegah overfitting"],
    ["Uji", "Mengukur kinerja akhir satu kali; tidak ikut memilih apa pun"]];
  roles.forEach((r, i) => {
    const y = 1.55 + i * 1.1;
    card(s, 7.6, y, 5.1, 0.95, { name: "peran data" });
    T(s, r[0], { x: 7.8, y, w: 1.3, h: 0.95, fontSize: 16, bold: true, color: i === 2 ? C.accent4 : C.text2, valign: "middle" });
    T(s, r[1], { x: 9.1, y, w: 3.45, h: 0.95, fontSize: 13, color: C.text1, valign: "middle" });
  });
  T(s, "Regresi logistik, random forest, SVM = model yang divalidasi, bukan metode validasinya.",
    { x: 7.6, y: 4.95, w: 5.1, h: 0.7, fontSize: 12, italic: true, color: C.accent6 });
  takeaway(s, 0.6, 5.85, 12.1, 0.9, "Mengapa per kelompok?",
    "Efek batch: fitur inti Lamin B1 memberi 0,73–0,90 bila dibagi acak per sel, tetapi 0,42–0,52 lintas percobaan.");
  s.addNotes("Latih untuk menaksir parameter, validasi untuk memilih model, uji untuk mengukur sekali di akhir; datanya " +
    "berbeda. Metodenya validasi silang bersarang per kelompok: lapisan luar menyisihkan satu percobaan, donor, atau plate " +
    "sebagai data uji; lapisan dalam tiga lipatan di data latih untuk memilih hiperparameter dan algoritma. Dibagi per " +
    "kelompok karena efek batch: kalau dibagi acak per sel nilainya semu.");

  // ===== 9. Metrik =====
  s = pres.addSlide({ masterName: "KONTEN_METODE", sectionTitle: "Metode" });
  title(s, "Metrik", "sensitivitas dipilih karena hanya rumusnya yang langsung dan murni memuat FN");
  T(s, "Contoh Model B (positif = terinfeksi)", { x: 0.6, y: 1.55, w: 5.4, h: 0.3, fontSize: 13, bold: true, color: C.text2 });
  const q = [["TP", "Terinfeksi, diprediksi terinfeksi", HEX.blueT, HEX.navy], ["FN", "Dibilang sehat, ternyata terinfeksi", HEX.redT, HEX.red],
    ["FP", "Dibilang terinfeksi, ternyata sehat", HEX.goldT, HEX.ink], ["TN", "Sehat, diprediksi sehat", HEX.blueT, HEX.navy]];
  T(s, "Prediksi: terinfeksi", { x: 1.75, y: 1.95, w: 2.1, h: 0.3, fontSize: 11, bold: true, color: C.accent6, align: "center" });
  T(s, "Prediksi: sehat", { x: 3.95, y: 1.95, w: 2.1, h: 0.3, fontSize: 11, bold: true, color: C.accent6, align: "center" });
  T(s, "Sebenarnya terinfeksi", { x: 0.6, y: 2.3, w: 1.1, h: 1.45, fontSize: 11, bold: true, color: C.accent6, valign: "middle" });
  T(s, "Sebenarnya sehat", { x: 0.6, y: 3.85, w: 1.1, h: 1.45, fontSize: 11, bold: true, color: C.accent6, valign: "middle" });
  [[0, 0, 0], [1, 0, 1], [2, 1, 0], [3, 1, 1]].forEach(([k, r, c2]) => {
    const x = 1.75 + c2 * 2.2, y = 2.3 + r * 1.55;
    card(s, x, y, 2.1, 1.45, { fill: q[k][2], line: q[k][3], lineW: k === 1 ? 2 : 0.75, name: "sel konfusi " + q[k][0] });
    T(s, q[k][0], { x, y: y + 0.15, w: 2.1, h: 0.5, fontSize: 24, bold: true, color: q[k][3], align: "center" });
    T(s, q[k][1], { x: x + 0.1, y: y + 0.7, w: 1.9, h: 0.65, fontSize: 11, color: C.text1, align: "center" });
  });
  const ok = (b) => cell(b ? "✓" : "–", { align: "center", bold: true, color: b ? HEX.red : HEX.soft, fontSize: 13 });
  const hl = { fill: { color: HEX.goldT }, bold: true };
  const rows9 = [
    [H("Metrik"), H("Rumus"), H("Memuat FN?"), H("Memuat FP?")],
    [cell("Sensitivitas", hl), cell("TP / (TP + FN)", hl), cell("✓ hanya FN", Object.assign({ align: "center", color: HEX.red }, hl)), cell("–", Object.assign({ align: "center" }, hl))],
    [cell("Spesifisitas"), cell("TN / (TN + FP)"), ok(false), ok(true)],
    [cell("Presisi"), cell("TP / (TP + FP)"), ok(false), ok(true)],
    [cell("Akurasi"), cell("(TP + TN) / semua"), cell("tercampur TN", { align: "center", color: HEX.soft }), ok(true)],
    [cell("F1"), cell("2TP / (2TP + FP + FN)"), cell("tercampur FP", { align: "center", color: HEX.soft }), ok(true)],
  ];
  s.addTable(rows9, { x: 6.5, y: 1.55, w: 6.2, colW: [1.45, 2.25, 1.35, 1.15], border: B, rowH: 0.52 });
  card(s, 6.5, 4.85, 6.2, 0.75, { fill: C.background1, line: C.accent2, lineW: 1.5, name: "rumus utama" });
  T(s, "Sensitivitas sel terinfeksi = 39 / (39 + 22) = 0,639", { x: 6.5, y: 4.85, w: 6.2, h: 0.75, fontSize: 16, bold: true,
    color: C.text2, align: "center", valign: "middle" });
  takeaway(s, 0.6, 5.85, 12.1, 0.9, "Pasangannya",
    "Spesifisitas selalu dilaporkan. Balanced accuracy (rata-rata sensitivitas tiap kelas) dipakai memilih model di " +
    "validasi agar model “semua positif” tidak terpilih.");
  s.addNotes("Di bidang kesehatan yang paling berbahaya adalah FN: dibilang sehat, ternyata terinfeksi. Dari rumusnya, " +
    "sensitivitas TP per TP plus FN adalah satu-satunya yang penyebutnya hanya sel positif, jadi setiap FN pasti menurunkan " +
    "nilainya. Presisi tidak memuat FN, akurasi dan F1 mencampurnya dengan TN atau FP. Spesifisitas tetap dilaporkan agar " +
    "model yang menyatakan semua sel positif tidak terlihat bagus.");

  // ===== 10. Model A =====
  pres.addSection({ title: "Hasil" });
  s = pres.addSlide({ masterName: "KONTEN_HASIL", sectionTitle: "Hasil" });
  title(s, "Model A", "86% sel mati terdeteksi dari citra brightfield; 122 dari 891 terlewat");
  cmTable(s, 0.6, 1.6, 4.4, ["Mati", "Hidup"], ["Mati", "Hidup"], [["769", "122 (FN)"], ["87 (FP)", "1.195"]], ["0,1"], ["1,0"], [1.6, 1.4, 1.4]);
  T(s, "Matriks konfusi gabungan 4 lipatan uji (per percobaan)", { x: 0.6, y: 3.55, w: 4.4, h: 0.3, fontSize: 11, italic: true, color: C.accent6 });
  stats4(s, [["0,863", "Sensitivitas sel mati", C.text2], ["0,932", "Spesifisitas", C.accent3],
    ["0,955", "ROC AUC", C.accent3], ["0,898", "Balanced accuracy", C.accent3]]);
  band(s, 5.6, 1.6, 7.1, "Citra brightfield Essig (garis hijau = mask sel)", { fs: 13 });
  T(s, "Hidup", { x: 5.6, y: 2.2, w: 1.0, h: 1.55, fontSize: 14, bold: true, color: C.text2, valign: "middle" });
  s.addImage({ path: A("sel_hidup.png"), x: 6.6, y: 2.2, w: 5.2, h: 1.54 });
  T(s, "Mati", { x: 5.6, y: 3.95, w: 1.0, h: 1.55, fontSize: 14, bold: true, color: C.accent4, valign: "middle" });
  s.addImage({ path: A("sel_mati.png"), x: 6.6, y: 3.95, w: 5.2, h: 1.54 });
  takeaway(s, 0.6, 5.95, 12.1, 0.85, "Fitur terpenting",
    "Energi dan homogenitas GLCM, intensitas maksimum, gradien: membran dan struktur internal sel mati rusak sehingga pola indeks bias berubah.");
  s.addNotes("Model A membedakan sel hidup dan mati dari citra brightfield saja. Sensitivitas sel mati 0,863: dari 891 sel " +
    "mati, 122 terlewat. Spesifisitas 0,932 dan ROC AUC 0,955. Karena AUC tinggi, ambang bisa digeser untuk menurunkan FN. " +
    "Fitur terpentingnya tekstur GLCM dan gradien, yang mencerminkan perubahan indeks bias saat sel rusak.");

  // ===== 11. Model B =====
  s = pres.addSlide({ masterName: "KONTEN_HASIL", sectionTitle: "Hasil" });
  title(s, "Model B", "tidak pernah salah tuduh, tetapi 22 dari 61 sel terpapar terlewat");
  cmTable(s, 0.6, 1.6, 4.4, ["Terinfeksi", "Tidak"], ["Terinfeksi", "Tidak"], [["39", "22 (FN)"], ["0 (FP)", "39"]], ["0,1"], ["1,0"], [1.6, 1.4, 1.4]);
  T(s, "Gabungan 2 lipatan uji (percobaan 1G dan S3B)", { x: 0.6, y: 3.55, w: 4.4, h: 0.3, fontSize: 11, italic: true, color: C.accent6 });
  stats4(s, [["0,639", "Sensitivitas sel terinfeksi", C.accent4], ["1,000", "Spesifisitas", C.accent3],
    ["0,828", "ROC AUC", C.accent3], ["0,820", "Balanced accuracy", C.accent3]]);
  band(s, 5.6, 1.6, 7.1, "Mengapa 22 sel terlewat?", { fs: 13 });
  const fnB = [["15", "sel terpapar tanpa titik kapsid sama sekali", "Label = kondisi paparan, bukan bukti infeksi per sel"],
    ["7", "sel dengan sedikit titik kapsid", "Di bawah ambang yang dipelajari dari percobaan 1G"]];
  fnB.forEach((f, i) => {
    const y = 2.15 + i * 1.0;
    T(s, f[0], { x: 5.6, y, w: 0.9, h: 0.85, fontSize: 32, bold: true, color: C.accent4, valign: "middle" });
    T(s, f[1], { x: 6.55, y: y + 0.08, w: 6.1, h: 0.35, fontSize: 14, bold: true, color: C.text1 });
    T(s, f[2], { x: 6.55, y: y + 0.45, w: 6.1, h: 0.35, fontSize: 12, color: C.accent6 });
  });
  T(s, "Balanced accuracy lintas percobaan menurut set fitur", { x: 5.6, y: 4.2, w: 7.1, h: 0.3, fontSize: 13, bold: true, color: C.text2 });
  [["Titik kapsid", 0.820, HEX.navy], ["Kapsid + inti", 0.522, HEX.line], ["Inti Lamin B1", 0.418, HEX.line]].forEach((b, i) => {
    const y = 4.6 + i * 0.38;
    T(s, b[0], { x: 5.6, y, w: 1.6, h: 0.3, fontSize: 12, color: C.text1, valign: "middle" });
    s.addShape(S.RECTANGLE, { x: 7.25, y: y + 0.03, w: 4.4 * b[1], h: 0.24, fill: { color: b[2] }, line: { color: b[2] }, objectName: "batang" });
    T(s, b[1].toFixed(3).replace(".", ","), { x: 7.3 + 4.4 * b[1], y, w: 0.8, h: 0.3, fontSize: 12, bold: true, color: C.text2, valign: "middle" });
  });
  takeaway(s, 0.6, 5.95, 12.1, 0.85, "Poin kunci",
    "Sinyal optik langsung dari virus (kapsid) bertahan lintas percobaan; fitur inti Lamin B1 tidak, karena bergantung kondisi akuisisi.");
  s.addNotes("Model B tidak pernah salah tuduh: semua 39 sel Mock benar, spesifisitas 1. Tetapi 22 dari 61 sel terpapar " +
    "terlewat, sensitivitas 0,639. Lima belas di antaranya sama sekali tidak memperlihatkan kapsid, karena label heiDATA " +
    "adalah kondisi paparan, bukan bukti infeksi per sel. Fitur kapsid bertahan lintas percobaan, fitur inti tidak.");

  // ===== 12. Model C =====
  s = pres.addSlide({ masterName: "KONTEN_HASIL", sectionTitle: "Hasil" });
  title(s, "Model C", "sel laten, kelas yang paling penting, justru paling sering terlewat");
  band(s, 0.6, 1.6, 5.2, "Sensitivitas per kelas", { fs: 13 });
  [["Laten", 0.704, HEX.red], ["Aktif", 0.782, HEX.navy], ["Ditekan", 0.833, HEX.navy]].forEach((b, i) => {
    const y = 2.25 + i * 0.75;
    T(s, b[0], { x: 0.6, y, w: 1.1, h: 0.5, fontSize: 14, bold: true, color: i === 0 ? C.accent4 : C.text1, valign: "middle" });
    s.addShape(S.RECTANGLE, { x: 1.75, y: y + 0.08, w: 3.3, h: 0.34, fill: { color: HEX.pale }, line: { color: HEX.pale }, objectName: "latar batang" });
    s.addShape(S.RECTANGLE, { x: 1.75, y: y + 0.08, w: 3.3 * b[1], h: 0.34, fill: { color: b[2] }, line: { color: b[2] }, objectName: "batang" });
    T(s, b[1].toFixed(3).replace(".", ","), { x: 5.1, y, w: 0.7, h: 0.5, fontSize: 14, bold: true, color: C.text2, valign: "middle" });
  });
  T(s, [{ text: "Balanced accuracy 0,773 · ROC AUC 0,907", options: { bold: true, breakLine: true } },
    { text: "32.253 sel · 7 plate · peluang acak 0,33" }], { x: 0.6, y: 4.6, w: 5.2, h: 0.7, fontSize: 13, color: C.text2 });
  band(s, 6.3, 1.6, 6.4, "Matriks konfusi (baris = sebenarnya)", { fs: 13 });
  const cm3 = [["10.483", "3.113", "1.289"], ["2.067", "7.518", "25"], ["1.223", "71", "6.464"]];
  const lab3 = ["Laten", "Aktif", "Ditekan"];
  const rows12 = [[cell("", { fill: { color: HEX.pale } }), ...lab3.map((l) => H(l))],
    ...cm3.map((r, i) => [L(lab3[i]), ...r.map((v, j) => cell(v, { align: "center", fontSize: 14, bold: i === j,
      color: i === 0 && j !== 0 ? HEX.red : HEX.navy,
      fill: { color: i === j ? HEX.blueT : i === 0 ? HEX.redT : HEX.white } }))])];
  s.addTable(rows12, { x: 6.3, y: 2.15, w: 6.4, colW: [1.6, 1.6, 1.6, 1.6], border: B, rowH: 0.6 });
  T(s, "Aktif dan ditekan hampir tidak pernah tertukar (96 sel): kesalahan tersusun sepanjang satu sumbu, dengan laten di tengah.",
    { x: 6.3, y: 4.65, w: 6.4, h: 0.7, fontSize: 12, italic: true, color: C.accent6 });
  takeaway(s, 0.6, 5.85, 12.1, 0.9, "Poin kunci",
    "Ekspresi gen HIV bersifat stokastik: sebagian sel laten menyala sendiri dan sebagian sel yang diberi TNF tidak merespons.");
  s.addNotes("Model C membedakan aktif, laten, dan ditekan dari lintasan GFP. Sensitivitas laten 0,704, terendah, padahal " +
    "sel laten adalah reservoir. Kesalahannya tersusun sepanjang satu sumbu: aktif dan ditekan hampir tidak pernah tertukar. " +
    "Penyebabnya ekspresi gen HIV yang stokastik, sementara label ditentukan dari perlakuan sumur.");

  // ===== 13. Tafsiran fisis =====
  s = pres.addSlide({ masterName: "KONTEN_HASIL", sectionTitle: "Hasil" });
  title(s, "Tafsiran fisis", "fitur terpenting setiap model berasal dari mekanisme kontras optiknya");
  const phys = [
    ["sun", "Model A · brightfield", "Serapan dan beda indeks bias", "Energi & homogenitas GLCM, gradien",
      "Membran dan struktur internal rusak → pola indeks bias berubah"],
    ["dot", "Model B · fluoresensi kapsid", "Emisi fluorofor pada kapsid", "Jumlah titik kapsid di inti dan perinuklear",
      "Kapsid < batas Rayleigh → tampak sebagai bercak PSF; jumlah titik = batas bawah"],
    ["wave", "Model C · reporter GFP", "Intensitas ∝ jumlah protein reporter", "Kemiringan lintasan intensitas GFP",
      KP("dI/dt = ", " − γI: positif = gen aktif, negatif = ditekan")],
  ];
  const rowLab = ["Sumber kontras", "Fitur terpenting", "Arti fisis"];
  phys.forEach((p, i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.55, 3.8, 4.1, { name: "tafsiran " + i });
    iconCircle(s, ic[p[0]], x + 0.25, 1.72, 0.6);
    T(s, p[1], { x: x + 0.95, y: 1.72, w: 2.75, h: 0.6, fontSize: 14, bold: true, color: C.text2, valign: "middle" });
    [p[2], p[3], p[4]].forEach((t, j) => {
      const y = 2.5 + j * 1.0;
      T(s, rowLab[j], { x: x + 0.25, y, w: 3.3, h: 0.28, fontSize: 11, bold: true, color: C.accent3 });
      T(s, t, { x: x + 0.25, y: y + 0.28, w: 3.35, h: 0.68, fontSize: 13, color: C.text1, bold: j === 1 });
    });
  });
  takeaway(s, 0.6, 5.85, 12.1, 0.9, "Sebaliknya",
    "Fitur intensitas dan ukuran inti Lamin B1 tidak bertahan lintas percobaan, karena intensitas bergantung daya laser, eksposur, dan pewarnaan.");
  s.addNotes("Fitur terpenting setiap model bisa dijelaskan dari fisika pembentukan citranya. Brightfield: kontras dari " +
    "indeks bias, sel mati mengubah teksturnya. Fluoresensi kapsid: kapsid lebih kecil dari batas Rayleigh sehingga tampak " +
    "sebagai bercak PSF. Reporter GFP: kemiringan intensitas sama dengan laju produksi dikurangi degradasi.");

  // ===== 14. Keputusan rekayasa =====
  s = pres.addSlide({ masterName: "KONTEN_HASIL", sectionTitle: "Hasil" });
  title(s, "Keputusan rekayasa", "setiap pilihan menimbang ketelitian, waktu, dan biaya");
  const tag = (t) => cell(t, { align: "center", bold: true, fontSize: 11, color: HEX.navy,
    fill: { color: t === "Ketelitian" ? HEX.blueT : t === "Waktu" ? HEX.goldT : HEX.redT } });
  const rows14 = [
    [H("Keputusan"), H("Aspek"), H("Alternatif"), H("Pertimbangan"), H("Pilihan")],
    [L("Representasi data"), tag("Ketelitian"), cell("Deep learning dari piksel"), cell("Data berlabel sedikit (Model B 100 sel), tanpa GPU, keputusan harus dapat ditafsirkan"), cell("Fitur fisis + ML klasik", { bold: true })],
    [L("Pembagian data"), tag("Ketelitian"), cell("Acak per sel"), cell("Nilai semu akibat efek batch (0,73–0,90 → 0,42–0,52)"), cell("Per kelompok", { bold: true })],
    [L("Pemilihan algoritma"), tag("Ketelitian"), cell("Nilai tertinggi di data uji"), cell("Terlalu optimistis, hingga 0,049 pada Model B"), cell("Di lapisan validasi", { bold: true })],
    [L("Algoritma Model C"), tag("Waktu"), cell("Regresi logistik saja"), cell("Random forest +0,040 balanced accuracy; 23–25 menit vs 2–3 menit"), cell("Ketiganya dibandingkan", { bold: true })],
    [L("Sumber & komputasi"), tag("Biaya"), cell("Akuisisi sendiri, laptop"), cell("Biakan sel HIV dan mikroskop tidak terjangkau; data puluhan GB"), cell("Data publik + Google Colab", { bold: true })],
  ];
  s.addTable(rows14, { x: 0.6, y: 1.55, w: 12.1, colW: [2.1, 1.3, 2.4, 4.1, 2.2], border: B, rowH: [0.5, 0.68, 0.68, 0.68, 0.68, 0.68] });
  takeaway(s, 0.6, 6.05, 12.1, 0.75, "Rincian",
    "Tabel lengkap (9 keputusan) ada di naskah, Tabel 3.4 Pertimbangan Rekayasa.");
  s.addNotes("Setiap pilihan metode adalah keputusan rekayasa. Misalnya fitur fisis dipilih karena data berlabel sedikit, " +
    "tanpa GPU, dan harus dapat ditafsirkan. Algoritma dipilih di lapisan validasi karena memilih dengan data uji terlalu " +
    "optimistis. Random forest di Model C lebih teliti 0,040 tetapi sepuluh kali lebih lama.");

  // ===== 15. Kesimpulan & saran =====
  pres.addSection({ title: "Kesimpulan" });
  s = pres.addSlide({ masterName: "GELAP", sectionTitle: "Kesimpulan" });
  darkLogo(s);
  s.addText("Kesimpulan dan saran", { placeholder: "title" });
  const kes = [
    "41 fitur fisis diekstraksi otomatis dari tiga jenis citra; label pewarna sesuai label ahli (ROC AUC 0,994–1,000) dan ekstraksi sendiri sesuai data penulis (r = 0,985).",
    "Pada data yang tidak dipakai melatih, sensitivitas 0,863 (sel mati), 0,639 (sel terinfeksi), dan 0,704 (sel laten); ROC AUC ≥ 0,80 dan uji permutasi p < 0,01.",
    "Fitur terpenting adalah tekstur brightfield, jumlah titik kapsid, dan kemiringan intensitas GFP, sesuai mekanisme kontras optik masing-masing.",
  ];
  kes.forEach((k, i) => {
    const y = 1.55 + i * 1.35;
    circleNum(s, 0.6, y, i + 1, { d: 0.5, fs: 16 });
    T(s, k, { x: 1.3, y: y - 0.05, w: 6.3, h: 1.2, fontSize: 14, color: C.background1 });
  });
  card(s, 8.1, 1.5, 4.6, 3.15, { fill: C.background1, line: C.background1, name: "saran" });
  band(s, 8.35, 1.7, 4.1, "Keterbatasan dan saran", { fs: 13 });
  T(s, [
    { text: "Rantai utuh A → B → C belum diuji pada satu dataset", options: { bullet: true, breakLine: true } },
    { text: "Label heiDATA = paparan, bukan infeksi per sel", options: { bullet: true, breakLine: true } },
    { text: "Saran: dataset dengan label lengkap, deteksi kapsid lebih sensitif, dan geser ambang untuk menaikkan sensitivitas", options: { bullet: true } },
  ], { x: 8.4, y: 2.35, w: 4.1, h: 2.2, fontSize: 13, color: C.text1, paraSpaceAfter: 8 });
  T(s, "Terima kasih", { x: 0.6, y: 5.95, w: 6, h: 0.55, fontSize: 24, bold: true, color: C.accent2 });
  s.addNotes("Kesimpulannya tiga, menjawab tiga rumusan masalah. Keterbatasan utamanya: rantai utuh belum bisa diuji pada " +
    "satu dataset, dan label heiDATA adalah paparan. Saran saya dataset dengan label lengkap dan deteksi kapsid yang lebih " +
    "sensitif. Terima kasih.");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
}
main().catch((e) => { console.error(e); process.exit(1); });
