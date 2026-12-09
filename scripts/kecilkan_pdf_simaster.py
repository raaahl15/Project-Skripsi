"""Kecilkan PDF naskah untuk lampiran SIMASTER (batas 2.000.000 byte) tanpa menyentuh teks.

Gambar besar (> 60 kB) tanpa transparansi dikodekan ulang sebagai JPEG (lebar maks. 1.200 px,
kualitas 72) langsung pada stream-nya, sehingga tidak ada salinan gambar ganda.

Pakai: python scripts/kecilkan_pdf_simaster.py thesis/main.pdf <tujuan.pdf>
"""
import io
import os
import sys

import pymupdf
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
doc = pymupdf.open(src)
smasks = set()
for x in range(1, doc.xref_length()):
    k = doc.xref_get_key(x, "SMask")
    if k[0] == "xref":
        smasks.add(int(k[1].split()[0]))

for x in range(1, doc.xref_length()):
    if doc.xref_get_key(x, "Subtype")[1] != "/Image" or x in smasks:
        continue
    sm = doc.xref_get_key(x, "SMask")
    size = len(doc.xref_stream_raw(x)) + (len(doc.xref_stream_raw(int(sm[1].split()[0]))) if sm[0] == "xref" else 0)
    if size < 60_000:
        continue
    # Halaman naskah berlatar putih, jadi gambar bertransparansi digabung dengan latar putih
    # lalu SMask-nya dibuang: tampilannya sama, ukurannya jauh lebih kecil.
    pix = pymupdf.Pixmap(doc, x)
    if pix.alpha or sm[0] == "xref":
        rgba = Image.frombytes("RGBA" if pix.alpha else pix.colorspace.n == 3 and "RGB" or "L", (pix.width, pix.height), pix.samples)
        if sm[0] == "xref" and not pix.alpha:
            mask = pymupdf.Pixmap(doc, int(sm[1].split()[0]))
            rgba = rgba.convert("RGB")
            rgba.putalpha(Image.frombytes("L", (mask.width, mask.height), mask.samples).resize(rgba.size))
        rgba = rgba.convert("RGBA")
        pil = Image.new("RGB", rgba.size, "white")
        pil.paste(rgba, mask=rgba.split()[3])
        doc.xref_set_key(x, "SMask", "null")
    else:
        pil = Image.open(io.BytesIO(doc.extract_image(x)["image"])).convert("RGB")
    pil.thumbnail((1200, 1200))
    buf = io.BytesIO()
    pil.save(buf, "JPEG", quality=72)
    doc.update_stream(x, buf.getvalue(), compress=False)
    doc.xref_set_key(x, "Filter", "/DCTDecode")
    doc.xref_set_key(x, "DecodeParms", "null")
    doc.xref_set_key(x, "Width", str(pil.width))
    doc.xref_set_key(x, "Height", str(pil.height))
    doc.xref_set_key(x, "ColorSpace", "/DeviceRGB")
    doc.xref_set_key(x, "BitsPerComponent", "8")

doc.save(dst, garbage=4, deflate=True, clean=True)
print(len(doc), "hlm", os.path.getsize(dst), "byte", dst)
