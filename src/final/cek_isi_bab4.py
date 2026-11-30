"""Angka pendukung tanda [ISI] Bab IV (jalankan di Colab setelah ekstraksi; data di Drive).

  python -m src.final.cek_isi_bab4 --data-root /content/drive/MyDrive/Project-Skripsi --out results/final/cek_isi_bab4.md

1. Model B: jumlah sel terpapar (+Vpx/-Vpx) dan Mock tanpa titik kapsid sama sekali (inti + perinuklear = 0), per figure.
2. Model C: rerata/median fitur I_slope, I_end, I_fold per kelas (laten/aktif/ditekan), untuk cek arah tafsiran IV.2.1.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import yaml


def md(df):
    try:
        return df.to_markdown(index=False)
    except ImportError:  # tabulate missing
        return '```\n' + df.to_string(index=False) + '\n```'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-root", required=True)
    ap.add_argument("--out", default="results/final/cek_isi_bab4.md")
    a = ap.parse_args()
    root = Path(a.data_root)
    lines = ["# Angka pendukung [ISI] Bab IV", "", "Dibuat oleh `src/final/cek_isi_bab4.py` dari data Drive `data/processed/`.", ""]

    cb = yaml.safe_load(open("configs/final/model_B.yaml", encoding="utf-8"))
    df = pd.read_csv(root / cb["data"]["cells"])
    df = df[df.figure.astype(str).isin([str(f) for f in cb["data"]["figures"]])]
    df = df[df.condition.isin(cb["data"]["positive"] + cb["data"]["negative"])].copy()
    df["tanpa_kapsid"] = (df.ca_puncta_nucleus.fillna(0) + df.ca_puncta_perinuclear.fillna(0)) == 0
    df["kelompok"] = np.where(df.condition.isin(cb["data"]["positive"]), "terpapar", "Mock")
    t = df.groupby(["figure", "kelompok"]).agg(n=("tanpa_kapsid", "size"), tanpa_kapsid=("tanpa_kapsid", "sum")).reset_index()
    tot = df.groupby("kelompok").agg(n=("tanpa_kapsid", "size"), tanpa_kapsid=("tanpa_kapsid", "sum")).reset_index()
    tot.insert(0, "figure", "total")
    t = pd.concat([t, tot])
    lines += ["## 1. Model B: sel tanpa titik kapsid (inti + perinuklear = 0)", "", md(t), ""]

    cc = yaml.safe_load(open("configs/final/model_C.yaml", encoding="utf-8"))
    dc = pd.read_csv(root / cc["data"]["cells"]).replace([np.inf, -np.inf], np.nan)
    names = {"untreated": "laten", "TNF": "aktif", "Alp": "ditekan"}
    dc = dc[dc.condition.isin(cc["data"]["condition_to_class"])]
    dc["kelas"] = dc.condition.map(names)
    cols = [c for c in ["I_slope", "I_end", "I_fold"] if c in dc.columns]
    s = dc.groupby("kelas")[cols].agg(["mean", "median"]).round(4)
    s.columns = [f"{c}_{k}" for c, k in s.columns]
    lines += ["## 2. Model C: arah fitur lintasan GFP per kelas", "", md(s.reset_index()), ""]

    Path(a.out).write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
