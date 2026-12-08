import json, sys, re
p = sys.argv[1]
r = json.load(open(p, encoding="utf-8"))
fix = {
 1: "[1] UNAIDS (2026). Global HIV & AIDS statistics – Fact sheet (data tahun 2025).",
 2: "[2] Kementerian Kesehatan RI (2025). Berani Tes, Berani Lindungi Diri, Kemenkes Targetkan Eliminasi HIV dan IMS Tahun 2030. Rilis berita, 20 Juni 2025.",
 8: "[8] Natasha S. Barteneva dkk. (2012). Imaging flow cytometry: Coping with heterogeneity in biological systems. Journal of Histochemistry & Cytochemistry",
 18: "[18] Swetha Ananth (2024). Spatial resolution of HIV-1 post-entry steps in resting CD4 T cells [dataset]. heiDATA",
 19: "[19] Yiyang Lu dkk. (2022). Time-lapse fluorescence microscopy images and gene expression data of single T-cells infected with a minimal HIV feedback circuit under 1,806 drug treatments [dataset]. Illinois Data Bank",
 20: "[20] Katharina Essig dkk. (2022). An imaging flow cytometry dataset for profiling the immunological synapse of therapeutic antibodies [dataset]. Dryad",
 23: "[23] Yiyang Lu dkk. (2021). Screening for gene expression fluctuations reveals latency-promoting agents of HIV. Proceedings of the National Academy of Sciences",
 65: "[65] Hamamatsu Photonics (2026). ORCA-Flash4.0 V3 digital CMOS camera C13440-20CU. Spesifikasi produk",
}
out = []
for s in r:
    n = int(re.match(r"\[(\d+)\]", s).group(1))
    out.append(fix.get(n, s))
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False)
print(len(out))
