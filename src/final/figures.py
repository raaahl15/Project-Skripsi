"""Thesis figures for the final models, with Indonesian labels matching the thesis text and Lampiran A.

Used by src/final/run.py after every run. Can also redraw the figures of an existing run without retraining:
    python -m src.final.figures --dir results/final
(reads metrics.json, oof_predictions_best.csv and importance.csv of every results/final/model_*).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd
from sklearn.metrics import roc_curve

ALGO = {"logreg": "regresi logistik", "rf": "random forest", "svm": "SVM", "pilih": "model utama"}
SCHEME = {"per_percobaan": "per percobaan", "per_donor": "per donor", "per_plate": "per plate"}
CLASS = {"tidak_terinfeksi": "tidak terinfeksi"}
TITLE = {"A": "Model A: hidup dan mati (Essig)", "B": "Model B: tidak terinfeksi dan terinfeksi (heiDATA)",
         "C": "Model C: laten, aktif, dan ditekan (Illinois)"}
FEATURE = {  # names as in Lampiran A
    "BF_n_obj": "Jumlah objek", "BF_area": "Luas", "BF_perimeter": "Keliling", "BF_major_axis": "Sumbu mayor",
    "BF_minor_axis": "Sumbu minor", "BF_eccentricity": "Eksentrisitas", "BF_solidity": "Soliditas",
    "BF_circularity": "Sirkularitas", "BF_mean": "Rerata intensitas", "BF_std": "Simpangan baku intensitas",
    "BF_max": "Intensitas maksimum", "BF_sum": "Jumlah intensitas", "BF_p90": "Persentil ke-90 intensitas",
    "BF_rim_inner_ratio": "Rasio tepi/dalam", "BF_glcm_contrast": "Kontras GLCM",
    "BF_glcm_homogeneity": "Homogenitas GLCM", "BF_glcm_energy": "Energi GLCM", "BF_glcm_correlation": "Korelasi GLCM",
    "BF_gradient_rms": "Gradien RMS",
    "ca_puncta_nucleus": "Titik kapsid di dalam inti", "ca_puncta_perinuclear": "Titik kapsid di sekitar inti",
    "area_um2": "Luas inti", "perimeter_um": "Keliling inti", "eq_diameter_um": "Diameter setara",
    "major_axis_um": "Sumbu mayor", "minor_axis_um": "Sumbu minor", "eccentricity": "Eksentrisitas",
    "solidity": "Soliditas", "circularity": "Sirkularitas", "lamin_mean": "Rerata intensitas Lamin B1",
    "lamin_std": "Simpangan baku Lamin B1", "lamin_rim_core_ratio": "Rasio tepi/tengah Lamin B1",
    "I_mean": "Rerata intensitas", "I_std": "Simpangan baku intensitas", "I_cv": "Koefisien variasi",
    "I_slope": "Kemiringan", "I_start": "Intensitas awal", "I_end": "Intensitas akhir",
    "I_fold": "Rasio akhir/awal", "I_resid_std": "Simpangan baku residu", "I_ac1": "Autokorelasi residu jeda 1",
}


def _num(v):
    return f"{v:.3f}".replace(".", ",")


def _comma_axes(ax, *axes):
    """Decimal comma on tick labels (Indonesian convention, as in the thesis text)."""
    fmt = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
    for a in axes:
        getattr(ax, f"{a}axis").set_major_formatter(fmt)


def _cls(c):
    return CLASS.get(c, c)


def model_label(name, chosen_counts=None):
    if name == "pilih" and chosen_counts:
        return "model utama (" + ", ".join(f"{ALGO.get(k, k)} {v}" for k, v in chosen_counts.items()) + " lipatan)"
    return ALGO.get(name, name)


def plot_cm(cm, classes, title, path):
    cm = np.array(cm)
    names = [_cls(c) for c in classes]
    norm = cm / cm.sum(1, keepdims=True).clip(min=1)
    fig, ax = plt.subplots(figsize=(1.4 * len(classes) + 2.0, 1.25 * len(classes) + 1.6))
    ax.imshow(norm, cmap="Blues", vmin=0, vmax=1)
    for (i, j), v in np.ndenumerate(cm):
        ax.text(j, i, f"{v:,}".replace(",", ".") + f"\n({norm[i, j] * 100:.0f}%)", ha="center", va="center", fontsize=9,
                color="white" if norm[i, j] > 0.5 else "black")
    ax.set_xticks(range(len(names)), names, fontsize=8)
    ax.set_yticks(range(len(names)), names, fontsize=8)
    ax.set_xlabel("Kelas prediksi"); ax.set_ylabel("Kelas sebenarnya"); ax.set_title(title, fontsize=9)
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def plot_roc(y, P, classes, title, path, main_label, other_auc=None):
    """ROC of the main model; for two classes the pooled AUC of every compared algorithm is listed in the legend."""
    fig, ax = plt.subplots(figsize=(4.8, 4.3))
    K = len(classes)
    if K == 2:
        fpr, tpr, _ = roc_curve(y, P[:, 1])
        ax.plot(fpr, tpr, lw=2.2, color="#0B3D6B", label=f"{main_label}")
        for name, auc in (other_auc or {}).items():
            ax.plot([], [], " ", label=f"{ALGO.get(name, name)}: AUC {_num(auc)}")
    else:
        for c in range(K):
            fpr, tpr, _ = roc_curve((y == c).astype(int), P[:, c])
            ax.plot(fpr, tpr, label=f"{_cls(classes[c])} vs lainnya")
    ax.plot([0, 1], [0, 1], "--", color="gray", lw=0.8)
    ax.set_xlabel("Laju positif palsu (1 − spesifisitas)"); ax.set_ylabel("Laju positif benar (sensitivitas)")
    ax.set_title(title, fontsize=9); ax.legend(fontsize=7, loc="lower right")
    _comma_axes(ax, "x", "y")
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def plot_importance(imp, title, path, top=15):
    items = sorted(imp.items(), key=lambda kv: kv[1]["mean"], reverse=True)[:top][::-1]
    fig, ax = plt.subplots(figsize=(5.6, 0.32 * len(items) + 1.3))
    ax.barh([FEATURE.get(k, k) for k, _ in items], [v["mean"] for _, v in items],
            xerr=[v["sd"] or 0 for _, v in items], color="#4C72B0", ecolor="gray", capsize=2)
    ax.axvline(0, color="black", lw=0.6)
    ax.set_xlabel("Penurunan balanced accuracy saat fitur diacak"); ax.set_title(title, fontsize=9)
    ax.tick_params(axis="y", labelsize=8)
    _comma_axes(ax, "x")
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def titles(model, scheme, best, chosen_counts=None):
    head = TITLE.get(model, f"Model {model}")
    sch = SCHEME.get(scheme, scheme)
    lab = model_label(best, chosen_counts)
    return {"cm": f"{head}\nskema {sch}, {lab}", "roc": f"{head}\nkurva ROC, skema {sch}",
            "imp": f"{head}\nkepentingan fitur, {ALGO.get(best, best)}, skema {sch}", "label": lab}


def redraw(d: Path):
    m = json.loads((d / "metrics.json").read_text(encoding="utf-8"))
    cfg, best = m["config"], m["best_model"]
    classes = cfg["classes"]
    fs, sc = cfg["main_feature_set"], cfg["main_scheme"]
    res = m["results"]
    r = res[f"{fs} | {sc} | {best}"]
    sel = m.get("selection") or {}
    t = titles(cfg["model"], sc, best, sel.get("chosen_counts"))
    plot_cm(r["pooled"]["cm"], classes, t["cm"], d / "confusion_matrix.png")
    oof = pd.read_csv(d / "oof_predictions_best.csv")
    P = oof[[f"p_{c}" for c in classes]].to_numpy()
    others = {k.split(" | ")[2]: v["pooled"]["roc_auc"] for k, v in res.items()
              if k.startswith(f"{fs} | {sc} | ") and k.split(" | ")[2] != best}
    plot_roc(oof["y_true"].to_numpy(), P, classes, t["roc"], d / "roc.png",
             f"{t['label']}: AUC {_num(r['pooled']['roc_auc'])}", others)
    if "importance" in r:
        plot_importance(r["importance"], t["imp"], d / "importance.png")
    print("gambar diperbarui:", d)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", default="results/final"); a = ap.parse_args()
    for d in sorted(Path(a.dir).glob("model_*")):
        if (d / "metrics.json").exists():
            redraw(d)


if __name__ == "__main__":
    main()
