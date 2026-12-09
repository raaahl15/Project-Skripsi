"""Gambar contoh citra ketiga dataset untuk Bab III (thesis/figures/contoh-dataset.jpg).

Masukan:
- docs/sidang/slides/assets/sel_hidup.png, sel_mati.png: sel Essig berlabel ahli, kanal brightfield,
  garis hijau = mask dataset.
- thesis/figures/contoh-heidata.png: kanal kapsid heiDATA percobaan 1G (+Vpx, -Vpx, Mock) pada skala
  intensitas yang sama, diekspor dari slide "Contoh Citra" deck sidang.
- thesis/figures/contoh-illinois.png: sumur demo K16 bingkai 0, 76, 191, lingkaran hijau = deteksi sendiri,
  diekspor dari slide yang sama.
Judul panel bawaan yang terpotong di bagian atas ekspor slide dibuang (crop), lalu diberi judul baru.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "docs/sidang/slides/assets"
F = ROOT / "thesis/figures"


def thirds(path, top=44):
    im = Image.open(path).convert("RGB")
    im = im.crop((0, top, im.width, im.height))
    w = im.width / 3
    return [im.crop((round(i * w), 0, round((i + 1) * w), im.height)) for i in range(3)]


hidup = Image.open(A / "sel_hidup.png").convert("RGB")
mati = Image.open(A / "sel_mati.png").convert("RGB")
hei = thirds(F / "contoh-heidata.png")
ill = thirds(F / "contoh-illinois.png")

fig = plt.figure(figsize=(6.3, 5.6), dpi=300)
gs = fig.add_gridspec(3, 6, height_ratios=[0.36, 1, 1], hspace=0.22, wspace=0.06)

ax = fig.add_subplot(gs[0, 0:3]); ax.imshow(hidup); ax.set_title("Hidup", fontsize=8); ax.axis("off")
ax = fig.add_subplot(gs[0, 3:6]); ax.imshow(mati); ax.set_title("Mati", fontsize=8); ax.axis("off")
fig.axes[0].text(-0.03, 1.12, "(a)", transform=fig.axes[0].transAxes, fontsize=9, fontweight="bold", ha="right")

for j, (im, t) in enumerate(zip(hei, ["+Vpx", "−Vpx", "Mock"])):
    ax = fig.add_subplot(gs[1, 2 * j:2 * j + 2]); ax.imshow(im); ax.set_title(t, fontsize=8); ax.axis("off")
fig.axes[2].text(-0.03, 1.06, "(b)", transform=fig.axes[2].transAxes, fontsize=9, fontweight="bold", ha="right")

for j, (im, t) in enumerate(zip(ill, ["Bingkai 0", "Bingkai 76", "Bingkai 191"])):
    ax = fig.add_subplot(gs[2, 2 * j:2 * j + 2]); ax.imshow(im); ax.set_title(t, fontsize=8); ax.axis("off")
fig.axes[5].text(-0.03, 1.06, "(c)", transform=fig.axes[5].transAxes, fontsize=9, fontweight="bold", ha="right")

png = F / "contoh-dataset.png"
fig.savefig(png, bbox_inches="tight", pad_inches=0.02, facecolor="white")
out = F / "contoh-dataset.jpg"  # JPEG supaya PDF lengkap tetap < 2 MB untuk SIMASTER
Image.open(png).convert("RGB").save(out, quality=90)
print(out)
