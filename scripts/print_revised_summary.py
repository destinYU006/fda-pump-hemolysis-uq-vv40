"""Print clean summary tables from revised CSVs for verification before plotting/writing."""
from pathlib import Path
import pandas as pd
import numpy as np

RES = Path(r"C:\Users\destin-mini\.t3\projects\niw\results\aneurysm_2015")
loto = pd.read_csv(RES / "revised_loto_all_metrics.csv")
print("=== LOTO Submission 34 vs All Others ===")
for tgt, g in loto.groupby("target"):
    s34 = g[g["dropped_submission"].astype(str) == "34"].iloc[0]
    oth = g[g["dropped_submission"].astype(str) != "34"]
    print(
        f"{tgt:18s} | S1: S34={s34['stage1_ratio']:.3f}, others=[{oth['stage1_ratio'].min():.3f}, {oth['stage1_ratio'].max():.3f}]"
        f" | S2: S34={s34['stage2_ratio']:.3f}, others=[{oth['stage2_ratio'].min():.3f}, {oth['stage2_ratio'].max():.3f}]"
    )

disp = pd.read_csv(RES / "revised_dispersion_by_case.csv")
print("\n=== Dispersion Mean across 5 Cases (Full vs QC) ===")
print(disp.groupby(["cohort", "metric"])[["n", "iqr", "iqr_pct_of_median", "semi_iqr_pct_of_median", "cv_pct"]].mean().round(3).to_string())

df = pd.read_csv(r"C:\Users\destin-mini\.t3\projects\niw\data\aneurysm_cfd_2015\aneurysm_2015_tidy.csv")
for c in ["mca_diameter_mm", "mca_flow_rate_mLs"]:
    df[f"log_{c}"] = np.log(df[c].where(df[c] > 0))
df_qc = df[df["team_id"].astype(str) != "34"].dropna(subset=["log_mca_flow_rate_mLs", "log_mca_diameter_mm", "mca_outflow_division", "sac_awss_Pa"]).copy()
print("\n=== Raw Correlations (QC n=125) ===")
print(df_qc[["log_mca_flow_rate_mLs", "log_mca_diameter_mm", "mca_outflow_division"]].corr().round(3))
for col in ["log_mca_flow_rate_mLs", "log_mca_diameter_mm", "mca_outflow_division"]:
    df_qc[col + "_dm"] = df_qc[col] - df_qc.groupby("case_id")[col].transform("mean")
print("\n=== Case-Demeaned Correlations (QC n=125) ===")
print(df_qc[["log_mca_flow_rate_mLs_dm", "log_mca_diameter_mm_dm", "mca_outflow_division_dm"]].corr().round(3))
print("\n=== MCA Reynolds Number (QC n=125) ===")
print(df_qc["mca_reynolds"].describe().round(1))
