import pymupdf
import pandas as pd
import numpy as np

print("==========================================================")
print("1. VERIFYING PONNALURI 2023 FIG 11 MATHEMATICAL CONSISTENCY")
print("   (Does digitized RIH1 == digitized fHb(Ci) / fHb(C5)?)")
print("==========================================================")
f11 = pd.read_csv("data/ponnaluri2023_fig11_digitized.csv")
fhb = f11[f11["metric"] == "fHb"].pivot(index="condition", columns="source", values="value")
rih1 = f11[f11["metric"] == "RIH1"].pivot(index="condition", columns="source", values="value")

for src in ["Experiments", "P1", "P11", "P23"]:
    if src in fhb.columns and src in rih1.columns:
        ratio = fhb[src] / fhb.loc[5, src]
        diff = (rih1[src] - ratio).abs()
        print(f"\nSource: {src}")
        comp = pd.DataFrame({
            "fHb": fhb[src].round(2),
            "fHb/fHb5": ratio.round(3),
            "RIH1_fig11b": rih1[src].round(3),
            "AbsDiff": diff.round(3)
        })
        print(comp.to_string())

print("\n==========================================================")
print("2. VERIFYING YU 2017 TABLE 3 EXACT NUMBERS IN PDF")
print("==========================================================")
yu_doc = pymupdf.open("data/literature/aor.12871.pdf")
yu_txt = yu_doc[10].get_text()
yu_df = pd.read_csv("data/yu2017_table3.csv")
missing_yu = 0
for _, r in yu_df.iterrows():
    for col in ["sr_250", "sr_600", "sr_1000"]:
        val_str = f"{r[col]:.5f}"
        if val_str not in yu_txt:
            print(f"  MISMATCH Yu2017: {r['model']} {r['params']} {r['stress']} {col}={val_str}")
            missing_yu += 1
print(f"Yu 2017 Table 3: Checked {len(yu_df)*3} numbers -> {missing_yu} mismatches.")

print("\n==========================================================")
print("3. VERIFYING WU 2023 (Bioeng) EXACT NUMBERS IN PDF")
print("==========================================================")
wu_doc = pymupdf.open("data/literature/2023_Bioeng_InletBC_LES.pdf")
wu_txt = wu_doc[6].get_text() + "\n" + wu_doc[8].get_text()
wu_df = pd.read_csv("data/bioeng2023_sensitivity_extracted.csv")
missing_wu = 0
for _, r in wu_df.iterrows():
    p_str = f"{r['pressure_head_mmHg']:.2f}"
    if p_str not in wu_txt:
        print(f"  MISMATCH Wu2023 P: {p_str}")
        missing_wu += 1
    if r["HI_diff_pct"] != 0.0:
        h_str = f"{abs(r['HI_diff_pct']):.2f}"
        if h_str not in wu_txt:
            print(f"  MISMATCH Wu2023 HI_diff: {h_str}")
            missing_wu += 1
print(f"Wu 2023: Checked {len(wu_df)} rows -> {missing_wu} mismatches.")

print("\n==========================================================")
print("4. VERIFYING QUOTED NUMBERS IN MOHAMMADI, KARIMI, GOOD, MORRISON")
print("==========================================================")
checks = [
    ("data/literature/j.apm.2022.05.016.pdf", [18, 19, 21], ["4 8 . 4%", "4 8 . 3%", "43 . 4%", "0 . 99", "1 . 6 8", "0 . 70", "0.49", "0.09", "0.45", "0.018"]),
    ("data/literature/s10237-021-01482-0.pdf", [13, 14], ["1.49", "2.08", "1.00", "0.92", "1.21", "1.04", "70%"]),
    ("data/literature/good2020.pdf", [4, 6, 7, 11, 12], ["1.8e−8", "1.991", "9.6%", "6.4%", "10.3%", "2.1%", "0.00436", "0.00309", "0.00592", "0.0059", "621", "527", "16%"]),
    ("data/literature/mat.0000000000000996.pdf", [6, 9], ["40%", "0.4", "0.55", "0.25"]),
]
for pdf_path, pages, tokens in checks:
    d = pymupdf.open(pdf_path)
    txt = "\n".join(d[p-1].get_text() for p in pages)
    miss = [t for t in tokens if t not in txt]
    print(f"  {pdf_path}: {len(tokens)-len(miss)}/{len(tokens)} verified" + (f" | MISSING: {miss}" if miss else " (ALL EXACT)"))
