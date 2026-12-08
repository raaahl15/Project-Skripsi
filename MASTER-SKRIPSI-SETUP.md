# MASTER SETUP: Sistem Pengerjaan Skripsi ML

> File ini adalah **dasar sistem** proyek skripsi: spesifikasi awal (Langkah 0) + keputusan sistem yang berlaku saat ini.
> Lokasi: root repo `skripsi-ml/` (dipindah ke dalam repo pada 2026-11-03 agar ter-versi dan terbaca dari iPad/cloud).
> **Wajib diperbarui** oleh agent setiap kali ada perubahan sistem (struktur, alur kerja, alat, lokasi file). Catat perubahannya di bagian 10.
> Langkah 0 sudah dijalankan pada 2026-11-03. Riwayat pengerjaan per sesi ada di `docs/RIWAYAT-PENGERJAAN.md`.

---

## Data Proposal Resmi (Simaster UGM - Disetujui)

> **Sumber:** Portal Akademik Simaster UGM (`simaster.ugm.ac.id/akademik/mhs_proposal/`)  
> **Status:** **DISETUJUI** (Pengajuan Tugas Akhir Ke 1)  
> *Pesan Portal:* "Tahap selanjutnya silahkan saudara melakukan bimbingan dengan melakukan pengisian ke catatan bimbingan."

| Field / Parameter | Keterangan |
| :--- | :--- |
| **Topik** | Ekstraksi Fitur & Klasifikasi Citra Sel T CD4 (judul naskah: Klasifikasi Kondisi Sel T CD4 pada Infeksi HIV Berdasarkan Citra Mikroskopi Optik Menggunakan *Machine Learning*) |
| **Judul (ID)** | **KLASIFIKASI KONDISI SEL CD4 PADA INFEKSI HIV BERDASARKAN CITRA IMAGING FLOW CYTOMETRY MENGGUNAKAN MACHINE LEARNING** |
| **Judul (EN)** | **CLASSIFICATION OF CD4 T CELL CONDITIONS IN HIV INFECTION BASED ON IMAGING FLOW CYTOMETRY IMAGES USING MACHINE LEARNING** |
| **Bidang I** | Instrumentasi - Implementasi Kecerdasan Buatan |
| **Bidang II** | Multifisika - Implementasi Sistem Optika |
| **Dosen Pembimbing** | Nopriadi, S.T., M.Sc. |
| **Keywords** | Sel T CD4, Infeksi HIV, Imaging Flow Cytometry, Machine Learning, Analisis Bio-Optik, Morfometri Sel, Explainable AI |

### Deskripsi Penelitian:
> "Penelitian ini bertujuan untuk mengembangkan sistem otomasi klasifikasi status kondisi sel limfosit T CD4 pada infeksi HIV menggunakan pendekatan machine learning berbasis data citra imaging flow cytometry. Sel T CD4 memegang peranan krusial dalam sistem imun adaptif dan merupakan target utama replikasi virus HIV, di mana progresivitas infeksi memicu perubahan fisik, kerusakan integritas membran inti (Lamin B1), hingga kematian sel (apoptosis). Melalui integrasi bidang instrumentasi cerdas dan sistem optika, penelitian ini mengekstraksi fitur bio-optik multi-kanal serta parameter morfometri sel untuk mengidentifikasi kondisi sel sehat, terinfeksi, dan lisis. Model pembelajaran mesin dilatih untuk mengenali pola kompleks tersebut, dilengkapi dengan metode Explainable AI (XAI) seperti Grad-CAM guna memvalidasi korelasi fisis antara representasi fitur visual dengan keputusan prediksi model. Penelitian ini diharapkan dapat berkontribusi pada pengembangan instrumentasi diagnostik medis yang presisi, objektif, dan terotomasi."

### Hasil Wawancara Langkah 0 (2026-11-03)

| # | Pertanyaan | Jawaban |
|---|---|---|
| 1 | Judul | Lihat tabel di atas |
| 2 | Rumusan masalah | [ISI NANTI] |
| 3 | Jenis & lokasi data | Citra imaging flow cytometry (multi-kanal); dataset **belum ada** |
| 4 | Metode/model | Belum ditentukan (Grad-CAM di proposal → kemungkinan CNN) |
| 5 | Metrik | Belum ditentukan |
| 6 | Dosen & preferensi | Nopriadi, S.T., M.Sc.; preferensi belum diketahui |
| 7 | OS | Laptop utama Windows 10; belum ada laptop cadangan (sementara pinjam laptop teman) |
| 8 | Format naskah | **Draf di Google Docs** (per bab), dikonversi ke **LaTeX** setelah bab disetujui |
| 9 | Template kampus | Ada, format LaTeX (belum dimasukkan ke repo) |
| 10 | GitHub | Akun `raaahl15`; repo **publik** `raaahl15/Project-Skripsi` (dibuat pengguna 2026-11-03; dicek via API 2026-11-08, pengguna memilih tetap publik) |
| 11 | GPU | Belum disiapkan → rencana Colab/Kaggle |
| 12 | Deadline | Akhir semester, sekitar Desember 2026 |

---

## 0. Cara Agent Bekerja (WAJIB DIBACA DULU)

1. **Jangan langsung membuat file.** Mulai dengan bagian 1 (wawancara singkat). Tanyakan semua pertanyaan sekaligus, tunggu jawaban pengguna.
2. Setelah jawaban lengkap, tampilkan **rencana** (daftar file dan folder yang akan dibuat), minta konfirmasi, baru eksekusi.
3. **Jangan mengarang** judul, dataset, dosen, atau referensi. Jika data belum ada, isi placeholder `[ISI NANTI]`.
4. **Jangan menyimpan rahasia** (API key, token, password) di file mana pun.
5. Jangan menjalankan `git push` atau membuat repo GitHub tanpa persetujuan eksplisit pengguna.
6. Bahasa komunikasi dengan pengguna: Indonesia. Bahasa kode dan komentar kode: Inggris.
7. Setelah selesai, buat ringkasan: file apa yang dibuat, apa yang masih harus dilakukan manual oleh pengguna.
8a. **Penggunaan AI**: panduan tertulis §4.1 membatasi AI pada penyuntingan bahasa & terjemahan; pembimbing mengizinkan AI untuk semua tahapan (lisan, 2026-11-03). Agent boleh membantu semua tahap dengan batasan di `AGENTS.md` aturan 15 (tanpa literatur/data fiktif; draf AI wajib ditinjau pengguna).
8. **Setiap sesi pengerjaan:** tambahkan entri di `docs/RIWAYAT-PENGERJAAN.md` (tanggal, yang dikerjakan, keputusan, file/Drive yang berubah, langkah berikutnya).
9. **Setiap perubahan sistem:** perbarui file MASTER ini dan catat di bagian 10.

---

## 1. Wawancara Awal (tanyakan sekaligus)

1. Judul skripsi atau kandidat topik ML
2. Rumusan masalah (1-2 kalimat; boleh "belum tahu")
3. Jenis data (time series sensor, citra, teks, tabular) dan lokasinya saat ini
4. Metode atau model yang direncanakan (boleh "belum tahu")
5. Metrik evaluasi yang direncanakan
6. Nama dosen pembimbing dan preferensinya (jika ada)
7. OS laptop utama dan laptop cadangan (Windows / macOS / Linux)
8. Naskah ditulis dengan **Markdown (+Pandoc)** atau **LaTeX**
9. Template naskah kampus: ada atau tidak (jika ada, minta file/format-nya)
10. Username GitHub, dan apakah repo sudah dibuat
11. Kebutuhan GPU: ada atau tidak (untuk menentukan Colab/Kaggle)
12. Deadline penting (seminar proposal, sidang, dll.)

---

## 2. Prinsip Arsitektur

- **GitHub (publik — jangan commit data mentah, token, atau data pribadi selain nama/NIM)** = sumber kebenaran: kode, naskah, konteks agent, hasil kecil.
- **Google Drive** = gudang: dataset, checkpoint model, PDF paper, backup, bootstrap kit.
- **Google Docs** (`Drive/Project-Skripsi/naskah/`) = **draf naskah** per bab, tempat revisi dan komentar dosen. Konvensi: `docs/PANDUAN-GDOCS.md`.
- **LaTeX** (`thesis/` di repo) = **naskah final**, hasil konversi bab yang sudah disetujui, memakai template kampus.
- **Repo git TIDAK boleh berada di folder Drive yang tersinkron** (risiko `.git` korup).
- **Antigravity + Claude Code** = kerja berat di laptop.
- **Claude app (HP/iPad)** = kerja ringan, bimbingan, delegasi ke Claude Code.
- **Colab/Kaggle** = training GPU; hasil di-commit ke repo, checkpoint ke Drive.

---

## 3. Struktur Repo yang Harus Dibuat

```
skripsi-ml/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── docs/
│   ├── STATUS.md
│   ├── REVISI.md
│   ├── PERTANYAAN-DOSEN.md
│   ├── bimbingan/
│   │   └── TEMPLATE.md
│   └── literatur/
│       └── TEMPLATE.md
├── thesis/
│   ├── bab1-pendahuluan.md
│   ├── bab2-tinjauan-pustaka.md
│   ├── bab3-metodologi.md
│   ├── bab4-hasil-pembahasan.md
│   ├── bab5-penutup.md
│   └── refs.bib
├── src/
│   ├── data/
│   ├── models/
│   ├── train.py
│   └── evaluate.py
├── configs/
│   └── baseline.yaml
├── notebooks/
├── results/
├── data/            # kosong, di-gitignore (isi .gitkeep saja)
└── scripts/
    ├── setup.sh
    ├── setup.ps1
    ├── backup.sh
    └── build-thesis.sh
```

Jika pengguna memilih LaTeX, ganti isi `thesis/` dengan `main.tex` + file bab `.tex` + `refs.bib`, dan ganti `build-thesis.sh` dengan perintah `latexmk`.

**Struktur aktual (setelah Langkah 0, LaTeX dipilih)** — tambahan terhadap struktur di atas:
- `MASTER-SKRIPSI-SETUP.md` (file ini), `.gitattributes`
- `docs/RIWAYAT-PENGERJAAN.md`, `docs/PANDUAN-GDOCS.md`, `docs/SETUP-LAPTOP-BARU.md`
- `thesis/main.tex`, `thesis/bab1-pendahuluan.tex`, `bab2-tinjauan-pustaka.tex`, `bab3-pelaksanaan-penelitian.tex`, `bab4-hasil-pembahasan.tex`, `bab5-kesimpulan-saran.tex`, `thesis/refs.bib`, `thesis/figures/`
- File template resmi di `thesis/`: `skripsidtntf.cls`, `skripsi.bst`, `logoUGM.png`, `data_skripsi.tex`, `muka_skripsi.tex`, `packages.tex`, halaman muka (`persembahan`, `motto`, `prakata`, `lambang`, `abstrakind`, `abstrakeng`), `lampiran-a.tex`, `latexmkrc`; salinan asli di `thesis/template-kampus/`
- `docs/PANDUAN-KAMPUS.md` (ringkasan Panduan Pelaksanaan Skripsi TF UGM 2026)
- `scripts/backup.ps1`, `scripts/build-thesis.ps1` (padanan Windows)
- `.github/workflows/build-thesis.yml` (compile PDF otomatis saat push ke `thesis/`)

---

## 4. Template Isi File

### 4.1 `AGENTS.md`

```markdown
# Konteks Skripsi
- Judul: [dari wawancara]
- Masalah: [dari wawancara]
- Metode: [dari wawancara]
- Dataset: [nama, ukuran, lokasi di Drive]
- Metrik: [dari wawancara]
- Dosen pembimbing: [nama] | preferensi: [catatan]
- Deadline: [dari wawancara]

# Aturan Kerja (berlaku untuk semua agent)
1. Awal sesi: baca docs/STATUS.md dan docs/REVISI.md.
2. Akhir sesi: update docs/STATUS.md, lalu commit.
3. Naskah: Indonesia formal akademik. Kode dan komentar: Inggris.
4. Jangan ubah data mentah. Semua eksperimen reproducible (seed tetap, config di configs/).
5. Setiap eksperimen: config disimpan di configs/, hasil di results/.
6. Angka di naskah HARUS berasal dari file di results/. Jangan mengetik angka dari ingatan.
7. Jangan mengarang sitasi. Referensi hanya boleh yang ada di refs.bib dan sudah diverifikasi pengguna.
8. Jangan commit data besar, checkpoint, atau rahasia.
9. Jika tidak yakin, tanya pengguna; jangan berasumsi.
10. Pengguna harus bisa memahami dan membela semua isi: jelaskan alasan di balik setiap keputusan teknis penting.

# Struktur
Lihat README.md. Data besar dan model ada di Google Drive (lokasi dicatat di bagian Dataset).
```

### 4.2 `CLAUDE.md`

```markdown
Baca dan patuhi AGENTS.md di root repo ini sebelum melakukan apa pun.
```

### 4.3 `docs/STATUS.md`

```markdown
# STATUS (update di akhir setiap sesi)
Terakhir diperbarui: YYYY-MM-DD

## Posisi saat ini
- Tahap: [proposal / data / baseline / eksperimen / penulisan / revisi]

## Sudah selesai
-

## Sedang dikerjakan
-

## Berikutnya (maks. 3)
1.

## Blocker / pertanyaan terbuka
-
```

### 4.4 `docs/REVISI.md`

```markdown
# DAFTAR REVISI
Status: todo | doing | done

| # | Tanggal | Dari | Revisi | Bagian | Status |
|---|---------|------|--------|--------|--------|
| 1 |         |      |        |        | todo   |
```

### 4.5 `docs/bimbingan/TEMPLATE.md`

```markdown
# Bimbingan YYYY-MM-DD
## Yang dibawa
-
## Pertanyaan dosen & jawaban
-
## Revisi (pindahkan ke REVISI.md)
-
## Arahan berikutnya & jadwal
-
```

### 4.6 `docs/literatur/TEMPLATE.md`

```markdown
# [Judul paper]
- Penulis / tahun / venue:
- DOI / URL:
- Masalah:
- Metode:
- Dataset & metrik:
- Hasil utama:
- Keterbatasan:
- Relevansi ke skripsiku:
- Status verifikasi: [ ] sudah dibuka & dibaca langsung oleh pengguna
```

### 4.7 `docs/PERTANYAAN-DOSEN.md`

Daftar pertanyaan yang mungkin diajukan (alasan pemilihan model, hyperparameter, split data, metrik, baseline, keterbatasan). Agent mengisi kerangka berdasarkan topik; pengguna melengkapi jawaban dengan pemahamannya sendiri.

### 4.8 `.gitignore` (minimal)

```
data/*
!data/.gitkeep
models/
*.pt
*.pth
*.ckpt
*.h5
.env
.venv/
__pycache__/
.ipynb_checkpoints/
*.bundle
.DS_Store
```

### 4.9 `scripts/setup.sh`

```bash
#!/usr/bin/env bash
set -e
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdir -p data results
echo "Selesai. Ambil data: rclone copy gdrive:Project-Skripsi/data ./data"
```

`scripts/setup.ps1` adalah padanannya untuk Windows PowerShell (`python -m venv .venv`, aktivasi, `pip install -r requirements.txt`).

### 4.10 `scripts/backup.sh`

```bash
#!/usr/bin/env bash
set -e
F=~/skripsi-backup-$(date +%F).bundle
git bundle create "$F" --all
rclone copy "$F" gdrive:Project-Skripsi/backup/
```

### 4.11 `scripts/build-thesis.sh` (Markdown + Pandoc)

```bash
#!/usr/bin/env bash
pandoc thesis/bab*.md -o skripsi.docx --citeproc --bibliography=thesis/refs.bib
```

---

## 5. Struktur Google Drive

Agent tidak mengakses Drive kecuali ada konektor aktif dan pengguna menyetujui.
**Status:** sudah dibuat oleh agent lewat konektor Google Drive pada 2026-11-03 (atas persetujuan pengguna).

```
Drive/Project-Skripsi/
├── 00-BOOTSTRAP/  (salinan setup.sh, setup.ps1, requirements.txt, SETUP-LAPTOP-BARU.md)
├── naskah/        (Google Docs: Bab 1 … Bab 5 — draf naskah; dibagikan ke dosen pembimbing sebagai Commenter)
├── data/raw/  data/processed/
├── models/
├── papers/       (refs.bib, 4 Google Doc pustaka, arsip/, pdf/ — semua PDF pustaka, nama `NN - <kunci>.pdf` menurut nomor daftar pustaka)
├── backup/
└── bimbingan/
```

Link folder & dokumen tercatat di `AGENTS.md` (bagian "Lokasi Google Drive").

Agent juga membuat file `docs/SETUP-LAPTOP-BARU.md` berisi langkah: install Git, Python, Node.js, Antigravity, Claude Code; login akun; `git clone`; `bash scripts/setup.sh`; `rclone copy` data dari Drive; buka di Antigravity atau jalankan `claude`.

---

## 6. Alur Kerja yang Harus Didokumentasikan di README.md

| Situasi | Cara |
|---|---|
| Laptop utama | Antigravity + Claude Code, commit dan push rutin |
| Laptop lain | Clone repo, bootstrap kit dari Drive, rclone data |
| Hanya HP/iPad | `github.dev` untuk edit, Claude app untuk tanya jawab dan delegasi |
| Bimbingan | Naskah terbuka di iPad, tanya Claude via Project, catat ke REVISI.md |
| Menulis & revisi naskah | Google Docs per bab (bisa dari HP/iPad; Claude bisa membaca/mengedit lewat konektor Google Docs) |
| Bab disetujui dosen | Konversi bab itu ke LaTeX (`thesis/`), lihat `docs/PANDUAN-GDOCS.md` |
| Training berat | Colab/Kaggle, mount Drive, commit metrik ke repo |
| GitHub bermasalah | Clone dari `.bundle` di Drive |

Ritme: awal sesi baca STATUS; akhir sesi update STATUS + commit + push; H-1 bimbingan update PDF di Project; setelah bimbingan isi catatan dan REVISI; mingguan jalankan backup.

---

## 7. Peringatan Keamanan

- Jangan login di komputer umum tanpa logout tuntas; untuk komputer umum pakai `github.dev`/Codespaces lalu hapus sesi.
- Rahasia hanya di password manager. Pastikan `.env` ada di `.gitignore`.
- Aktifkan 2FA di GitHub, Google, dan Claude.
- Cek aturan kampus dan dosen soal penggunaan AI dalam skripsi.

---

## 8. Langkah Setelah Agent Selesai (untuk Pengguna)

1. Review semua file yang dibuat; lengkapi placeholder `[ISI NANTI]`.
2. Buat repo private di GitHub, lalu `git remote add origin ...` dan push.
3. Buat struktur folder di Drive; salin bootstrap kit.
4. Aktifkan konektor Google Drive di aplikasi Claude.
5. Buat **Claude Project** untuk skripsi; upload `AGENTS.md`, `STATUS.md`, `REVISI.md`, dan PDF naskah terbaru.
6. Tes dari iPad: buka `github.dev`, edit satu file, commit.
7. Tes laptop lain: clone, jalankan `setup.sh`.

---

## 9. Kriteria Selesai (Definition of Done)

- [ ] Semua file di bagian 3 ada dan berisi template yang benar
- [ ] `AGENTS.md` terisi sesuai wawancara
- [ ] Skrip setup dan backup dapat dijalankan
- [ ] Tidak ada rahasia atau data besar di repo
- [ ] Agent memberi ringkasan + daftar tugas manual untuk pengguna

---

## 10. Log Perubahan Sistem

| Tanggal | Perubahan | Alasan |
|---|---|---|
| 2026-11-03 | Langkah 0 dijalankan: repo `skripsi-ml/` dibuat (LaTeX), commit awal lokal | Setup awal |
| 2026-11-03 | Ditambah GitHub Actions compile PDF, skrip `.ps1` untuk Windows, `.gitattributes` | Revisi dari iPad tetap menghasilkan PDF; laptop utama Windows |
| 2026-11-03 | Naskah: draf di **Google Docs** per bab, LaTeX untuk versi final (konversi per bab setelah disetujui) | Permintaan pengguna: revisi lebih mudah |
| 2026-11-03 | Struktur Drive `Skripsi-ML/` (kini `Project-Skripsi/`) + folder `naskah/` + 5 Google Docs bab dibuat oleh agent | Permintaan pengguna |
| 2026-11-25 | Naskah digabung menjadi **1 Google Doc, 6 tab** (Bab I–V + Skripsi Final; doc Bab 1 dipakai ulang, link tetap), format A4/Times 12/margin & penomoran I.1. dari `skripsidtntf.cls` | Permintaan pengguna |
| 2026-11-03 | Ditambah `docs/RIWAYAT-PENGERJAAN.md`; aturan wajib update riwayat & MASTER tiap sesi | Permintaan pengguna |
| 2026-11-03 | File MASTER dipindah dari `D:\rahul\Project Skripsi\` ke root repo | Agar ter-versi git dan bisa diperbarui dari iPad/cloud |
| 2026-11-03 | Folder Drive diganti nama `Skripsi-ML` → `Project-Skripsi` (ID/link tetap); semua rujukan & path rclone (`gdrive:Project-Skripsi/...`) diperbarui | Pilihan pengguna |
| 2026-11-03 | Remote GitHub: `raaahl15/Project-Skripsi` (private); folder lokal tetap `skripsi-ml/` | Repo dibuat pengguna |
| 2026-11-08 | Koreksi: repo ternyata **publik** (API GitHub); pengguna memutuskan tetap publik | Keputusan pengguna |
| 2026-11-03 | Folder `naskah/` dibagikan ke Pak Nopriadi (nopriadi@ugm.ac.id) sebagai Commenter | Dosen bisa melihat & berkomentar langsung |
| 2026-11-03 | Python: pakai Python 3.13 yang sudah terpasang (bukan 3.12); `.venv` dibuat dengan `setup.ps1` | Sudah tersedia, kompatibel |
| 2026-11-03 | rclone dipasang (winget), remote `gdrive` dikonfigurasi; backup mingguan otomatis ke `Project-Skripsi/backup/`; bootstrap kit diisi | Backup tanpa upload manual |
| 2026-11-03 | `thesis/` memakai template LaTeX resmi DTNTF (`skripsidtntf.cls`, BibTeX `skripsi.bst`, nomencl via `latexmkrc`); salinan asli di `thesis/template-kampus/`; biblatex ditinggalkan | Panduan §4.2 mewajibkan template resmi |
| 2026-11-03 | Struktur bab (LaTeX + Google Docs) mengikuti template: Bab 3 "Pelaksanaan Penelitian", Bab 5 "Kesimpulan dan Saran" | Sesuai template kampus |
| 2026-11-03 | Ditambah `docs/PANDUAN-KAMPUS.md`; **aturan AI §4.1** jadi aturan mengikat agent (AGENTS.md no. 15): agent tidak menulis substansi naskah | Kepatuhan etika akademik kampus |
| 2026-11-03 | Shim untuk bug class resmi di `thesis/packages.tex` (`ulem`; setter `\pembimbingpendamping`/`\nippembimbingpendamping`); class tidak diubah | Class resmi memakai makro yang tidak didefinisikannya |
| 2026-11-03 | Aturan AI (AGENTS.md no. 15) dilonggarkan: pembimbing mengizinkan AI untuk semua tahapan (lisan); batasan tetap: tanpa literatur/data fiktif, draf AI wajib ditinjau pengguna, bantuan dicatat | Konfirmasi pembimbing |
| 2026-11-03 | Ditambah `docs/WORK-ORDER.md` (tracker arahan bimbingan → status → bukti) + notulensi bimbingan 1–4; aturan 17–18 AGENTS.md (WO wajib diperbarui; arah ekstraksi fitur + ML) | Permintaan pengguna; bahan laporan tiap bimbingan |
| 2026-11-04 | Kerja dari iPad: Remote Control (`/remote-control` di VS Code, atau `claude remote-control --name "Skripsi"` di terminal; laptop tetap menyala, sleep = Never) untuk pengolahan data; claude.ai/code (repo) dan aplikasi Claude + konektor Drive untuk naskah. AGENTS.md aturan 19: cek koneksi iPad ↔ laptop dengan perintah nyata | Pengguna sering di luar hanya membawa iPad; data mentah hanya ada di laptop |
| 2026-11-04 | Notebook Google Colab (`notebooks/colab/pilot_skripsi_colab.ipynb`, salinan di Drive `colab/`): clone repo via token Colab Secrets, data dari Drive, hasil ke Drive `results-colab/` | Laptop RAM 7,9 GB terbatas; pemrosesan bisa dipantau dari iPad |
| 2026-11-04 | Struktur bimbingan: folder per bimbingan (BAHAN + HASIL), 1 dokumen per Work Order, template; kembaran Google Docs di Drive `bimbingan/` (peta ID `docs/DRIVE-DOCS.md`) | Permintaan pengguna: bahan & hasil tiap bimbingan serta WO per penugasan dapat ditunjukkan |
| 2026-11-08 | Sinkron repo → Google Docs dengan `scripts/sync_gdocs.py` (Markdown → HTML → `rclone copyto` dengan `--drive-import-formats html --drive-export-formats html`): dokumen lama diperbarui di tempat (ID/link tetap), dokumen baru dibuat; daftar di skrip & `docs/DRIVE-DOCS.md` | Sebelumnya disalin manual; kini satu perintah sebelum tiap bimbingan |
| 2026-11-08 | Slide bimbingan: deck tipe Slides di claude.ai + PDF dicetak Edge headless (gaya B5), PDF disimpan di `docs/bimbingan/B<n>_…/` dan Drive `bimbingan/B<n> - …/` | Bisa dibuka di iPad tanpa internet |
| 2026-11-03 | MiKTeX dipasang di laptop utama; `scripts/build-thesis.ps1` tanpa latexmk/Perl, output `thesis\build\main.pdf`; CI menampilkan error LaTeX sebagai annotation | Kompilasi & debug lokal tanpa menunggu CI |
| 2026-11-28 | **ML final dijalankan di Google Colab**: kode `src/final/` + `configs/final/` di GitHub, data mentah & fitur di Drive `data/raw`/`data/processed`, notebook `notebooks/colab/final_ml_colab.ipynb` meng-*push* `results/final/` ke GitHub (token *fine-grained* read/write di Colab Secrets `GITHUB_TOKEN_RW`) dan menyalin run lengkap + model ke Drive `results-colab/`, `models/`. Laptop tidak dipakai untuk pengolahan data. Rencana: `docs/RENCANA-ML-COLAB.md` | Permintaan pengguna |
| 2026-11-30 | **Naskah aktif pindah ke LaTeX**: Bab I–V, Intisari, Abstract, Lampiran A–B di `thesis/`; tab Google Docs dibekukan; konverter `scripts/gdoc_tab_to_latex.py` (persamaan, tabel, gambar, `\ref`); paket `array, tabularx, longtable, xltabular`; `\emergencystretch` | Tenggat draf 9 Des |
| 2026-11-30 | **Rapi-rapi repo & Drive**: kode lama → `src/_arsip/`, notebook lama → `notebooks/_arsip/`, indeks `results/README.md`; Drive: Doc lama per bab → `naskah/_arsip/`, gambar → `naskah/gambar/`, contoh format skripsi lain → `referensi-format/` (pribadi, keluar dari folder yang dibagikan), PDF draf → `draf-pdf/`, notebook & run pilot → `colab/_arsip/`, `results-colab/_arsip/`; `bimbingan/_uji` dihapus; data mentah lokal Luo/Z8VC dihapus | Permintaan pengguna |
| 2026-12-08 | `scripts/pustaka_checklist.py`: `\%` tidak lagi dibaca sebagai awal komentar (sebelumnya 3 sitasi terlewat, kini 69 pustaka). Verifikasi sitasi per bab dicatat di `docs/literatur/VERIFIKASI-SITASI-BAB<n>.md` (metadata Crossref/DataCite + isi dari PDF/abstrak) | Konfirmasi daftar pustaka sebelum unggah 9 Des |
| 2026-12-08 | Konvensi pustaka: PDF diberi nama `<kunci-bib>.pdf`, baik lokal (`docs/literatur/pdf/`, tidak di-commit) maupun di Drive `papers/pdf-bab<n>/`. Setiap folder bab berisi **semua** PDF yang dipakai bab itu; pustaka yang dipakai di beberapa bab disalin ke tiap folder (diubah 8 Des atas permintaan pengguna). Entri yang lolos verifikasi dipindah dari `refs-kandidat.bib` ke `refs.bib` (Bab I: 20/20). `papers/refs.bib`, `refs-kandidat.bib`, dan GDoc "Verifikasi Sitasi Bab I" ikut disinkron | Permintaan pengguna: nama file seragam, mudah dicari |
| 2026-12-08 | **`refs-kandidat.bib` ditutup**: `main.tex` memakai `\bibliography{refs}` saja; berkas lama diarsipkan ke `docs/literatur/arsip/refs-kandidat-arsip.bib` (Drive: `papers/arsip/`). Pustaka baru langsung masuk `refs.bib` setelah metadata **dan** isinya diverifikasi. `scripts/pustaka_checklist.py` tidak lagi mewajibkan berkas kandidat; GDoc "Daftar Referensi Kandidat" diganti nama jadi "Daftar Referensi" (ID tetap) | Verifikasi selesai, siap penyerahan |
| 2026-12-08 | Verifikasi sitasi selesai untuk seluruh naskah: `docs/literatur/VERIFIKASI-SITASI-BAB1.md`, `-BAB2.md`, `-BAB3-5.md` (ketiganya tersinkron sebagai GDoc di `papers/`). Seluruh pustaka yang lolos ada di `thesis/refs.bib`; `refs-kandidat.bib` tinggal 2 entri tak terpakai dan ditutup sebelum penyerahan. Folder Drive `papers/pdf-bab3/` dibuat | Syarat daftar pustaka sebelum unggah draf 9 Des |
| 2026-12-08 | `docs/RIWAYAT-PENGERJAAN.md` ikut disinkron ke Drive sebagai GDoc "Riwayat Pengerjaan" (`bimbingan/`, ID di `docs/DRIVE-DOCS.md`) | Permintaan pengguna: log sesi bisa dibaca dari luar laptop |
| 2026-12-08 | **PDF pustaka di Drive ditata ulang menurut nomor daftar pustaka**: folder per bab (`papers/pdf-bab1/`, `pdf-bab2/`, `pdf-bab3/`) dihapus, diganti **satu** folder `papers/pdf/` dengan nama `NN - <kunci>.pdf` (NN = urutan `\bibitem` di `thesis/main.bbl`, yaitu nomor dalam kurung siku di naskah). 51 berkas dipindah sisi-server, 15 salinan ganda dibuang ke Trash. Nama lokal tetap `<kunci>.pdf`. Skrip baru `scripts/daftar_pdf_pustaka.py` membuat ulang tabel "Daftar PDF menurut Nomor Daftar Pustaka" di `docs/literatur/DAFTAR-REFERENSI.md` | Permintaan pengguna: pencarian PDF langsung dari nomor sitasi, tanpa menebak bab dan tanpa salinan ganda |
| 2026-12-01 | ML final: **algoritma dipilih per lipatan di lapisan validasi** (`select_by_validation`, hasil `pilih`, config `algorithm_selection`), bukan dari data uji; run `20261201-0836-a147350` | Arahan B8: validasi = memilih model |
| 2026-12-02 | Gambar hasil ML dari `src/final/figures.py` (label bahasa naskah; bisa digambar ulang tanpa melatih ulang); slide bimbingan disusun lokal dengan `scripts/build_slides.py` (deck.json → HTML + PDF Edge headless) | Konsistensi gambar naskah; slide B9–B12 tanpa claude.ai |
| 2026-12-09 | Deck sidang FigCraft diperluas lewat **`figcraft-cli run` headless** (`docs/sidang/figcraft/`: generator perintah, pustaka dari `main.bbl`, PDF raster SIMASTER); file deck dan foto pengguna tetap di luar repo | 12 slide padat sekaligus tanpa ratusan panggilan MCP; dapat diulang |
| 2026-11-30 | Folder bimbingan **B8–B12** (`docs/bimbingan/B<n>_belum-dijadwalkan/` + Drive `bimbingan/B<n> - belum dijadwalkan/`, tersinkron `scripts/sync_gdocs.py`); ganti nama ke tanggal pasti saat dijadwalkan | Syarat 12 catatan SIMASTER |
