import json
MAIN = [(1154, "Sampul"), (2601, "Latar Belakang"), (1276, "Masalah dan Tujuan"), (1443, "Kerangka Bertingkat"),
        (1916, "Data"), (2374, "Rantai Citra"), (1360, "Fitur"), (1566, "Validasi"), (1812, "Metrik"),
        (2104, "Model A"), (1495, "Model B"), (2187, "Model C"), (2401, "Matriks Konfusi"), (2258, "Tafsiran Fisis"),
        (2010, "Keputusan Rekayasa"), (1655, "Kesimpulan"), (4532, "Saran"), (1800, "Penutup / Tanya Jawab")]
LAMP = [(1231, "Ringkasan Eksekutif"), (2753, "Rumusan dan Batasan"), (2347, "Contoh Citra"), (2902, "Praproses"),
        (3026, "Model Klasifikasi"), (3192, "Data Hasil Ekstraksi"), (3404, "Model A Rinci"), (3608, "Model B Rinci"),
        (3798, "Model C Rinci"), (4010, "Perbandingan Algoritma"), (4204, "Validasi dan Ketahanan"),
        (4392, "Keterbatasan"), (2428, "Cadangan Rumus Fitur"), (2455, "Cadangan Aturan Kapsid"),
        (2482, "Cadangan Essig"), (2509, "Cadangan Skema Validasi"), (1773, "Daftar Pustaka")]
NOPAGE = {1154, 1800}
c = [{"command": "edit.delete", "params": {"ids": [1189]}},
     {"command": "page.add", "as": "pg", "params": {"name": "06 · Lampiran Sidang"}}]
def place(lst, prefix, page):
    for i, (sid, label) in enumerate(lst):
        num = f"{prefix}{i+1}" if prefix else str(i + 1)
        if page:
            c.append({"command": "node.reparent", "params": {"ids": [sid], "parent": page}})
        name = f"{prefix}{i+1:02d} · {label}" if prefix else f"{i+1:02d} · {label}"
        c.append({"command": "node.set", "params": {"ids": [sid], "x": (i % 3) * 2040, "y": (i // 3) * 1200, "name": name}})
        if sid not in NOPAGE:
            a = f"p{prefix}{i}"
            c.append({"command": "node.find", "as": a, "params": {"root": sid, "name": "Page Number"}})
            c.append({"command": "node.set", "params": {"ids": {"$ref": a, "field": "ids"}, "characters": num}})
place(MAIN, "", None)
place(LAMP, "L", {"$ref": "pg"})
json.dump(c, open(__file__.replace("split18.py", "split18.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(len(c))
