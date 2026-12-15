import os
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

os.makedirs("results", exist_ok=True)

# 1. Load digitized Fig 11 and Table 3 metadata
fig11 = pd.read_csv("data/ponnaluri2023_fig11_digitized.csv")
meta = pd.read_csv("data/ponnaluri2023_table3_metadata.csv")

# Merge CFD predictions with metadata (exclude Experiments for CFD-only analysis)
cfd = fig11[fig11["source"] != "Experiments"].merge(
    meta, left_on="source", right_on="participant_id", how="left"
)
exp = fig11[fig11["source"] == "Experiments"].copy()

# Compute log10(fHb) for absolute hemolysis
fhb_cfd = cfd[cfd["metric"] == "fHb"].copy()
fhb_cfd["log10_fHb"] = np.log10(fhb_cfd["value"])

fhb_exp = exp[exp["metric"] == "fHb"].set_index("condition")["value"]
fhb_cfd["exp_fHb"] = fhb_cfd["condition"].map(fhb_exp)
fhb_cfd["log10_ratio_to_exp"] = np.log10(fhb_cfd["value"] / fhb_cfd["exp_fHb"])

# 2. GUM-style Interlaboratory Dispersion Summary by Condition (Absolute fHb)
cond_stats = []
for cond, grp in fhb_cfd.groupby("condition"):
    y = grp["log10_fHb"].values
    n = len(y)
    mu_log = np.mean(y)
    sd_log = np.std(y, ddof=1)
    # GUM expanded uncertainty (k=2) on log10 scale -> multiplicative factor 10^(2*sd_log)
    k = 2.0
    factor_95 = 10.0 ** (k * sd_log)
    cond_stats.append({
        "Condition": cond,
        "N_labs": n,
        "Exp_fHb_mg_dL": round(fhb_exp.loc[cond], 2),
        "CFD_GeomMean_mg_dL": round(10 ** mu_log, 2),
        "CFD_Min_mg_dL": round(grp["value"].min(), 2),
        "CFD_Max_mg_dL": round(grp["value"].max(), 2),
        "Max_Min_Ratio": round(grp["value"].max() / grp["value"].min(), 1),
        "SD_log10": round(sd_log, 3),
        "Var_log10": round(sd_log ** 2, 3),
        "GUM_95pct_Factor_10^2s": round(factor_95, 1),
    })
cond_df = pd.DataFrame(cond_stats)
cond_df.to_csv("results/fhb_interlab_dispersion_by_condition.csv", index=False)

# 3. Variance Decomposition of log10(fHb) using sequential/marginal R^2 (OLS / ANOVA)
# Note: Because observational round-robin data is non-orthogonal, we compute:
#   (a) Single-factor marginal R^2 (variance explained by each factor alone)
#   (b) Nested/hierarchical variance decomposition:
#       1. Operating Condition (C1..C6)
#       2. Turbulence Model (k-omega SST, Realizable k-e, Spalart-Allmaras, Unknown)
#       3. Hemolysis Model Class (L power law, E power law, Strain-based)
#       4. Time Integration (Steady vs Transient)
#       5. Mesh Resolution (log10(num_cells_M))
#       6. Within-class Residual (unreported power-law constants C, alpha, beta + scalar stress def + solver)
from itertools import permutations

def ols_r2(df_in, cols):
    if not cols:
        return 0.0
    X_parts = [np.ones((len(df_in), 1))]
    for c in cols:
        if pd.api.types.is_string_dtype(df_in[c]) or df_in[c].dtype == object or str(df_in[c].dtype) == "category":
            dummies = pd.get_dummies(df_in[c], drop_first=True, dtype=float)
            if not dummies.empty:
                X_parts.append(dummies.values)
        else:
            X_parts.append(df_in[[c]].values.astype(float))
    X = np.hstack(X_parts)
    y = df_in["log10_fHb"].values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    y_hat = X @ beta
    ss_res = np.sum((y - y_hat) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    return max(0.0, 1.0 - ss_res / ss_tot)

# First, remove Operating Condition effect by analyzing log10(fHb / fHb_exp)
# AND also analyze raw log10(fHb) with Condition included.
# Using log10_ratio_to_exp isolates *modeling/interlaboratory* variance!
fhb_cfd["log10_cells"] = np.log10(fhb_cfd["num_cells_M"])

# Marginal R^2 on log10_ratio_to_exp (modeling error relative to experiment)
def ols_r2_target(df_in, cols, target="log10_ratio_to_exp"):
    if not cols:
        return 0.0
    X_parts = [np.ones((len(df_in), 1))]
    for c in cols:
        if pd.api.types.is_string_dtype(df_in[c]) or df_in[c].dtype == object or str(df_in[c].dtype) == "category":
            dummies = pd.get_dummies(df_in[c], drop_first=True, dtype=float)
            if not dummies.empty:
                X_parts.append(dummies.values)
        else:
            X_parts.append(df_in[[c]].values.astype(float))
    X = np.hstack(X_parts)
    y = df_in[target].values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    y_hat = X @ beta
    ss_res = np.sum((y - y_hat) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    return max(0.0, 1.0 - ss_res / ss_tot)

factors = ["turbulence_model", "hemolysis_model", "time_integration", "log10_cells"]
# Notice: In this 6-participant fHb subset, let's check collinearity!
# P1: SST, L, Steady, 2.2M
# P2: Realizable k-e, E, Transient, 11.1M
# P3s: SST, E, Steady, 18.5M
# P4: SA, Strain, Steady, 10.9M
# P11: SST, L, Transient, 19.1M
# P23: Unknown, E, Steady, 11.1M
# Because there are 6 participants and 4 factors (with multiple levels), a full additive model saturates participant-level degrees of freedom!
# Therefore, we compute:
# 1. Marginal (one-way) variance explained for each factor individually.
# 2. Within-participant (condition-to-condition) vs Between-participant (modeling choice) variance!
# 3. Within-(SST + L power law) spread (P1 vs P11) and within-(SST) spread (P1 vs P3s vs P11)!

ss_tot_raw = np.sum((fhb_cfd["log10_fHb"] - fhb_cfd["log10_fHb"].mean()) ** 2)
ss_cond = 0.0
for cond, grp in fhb_cfd.groupby("condition"):
    ss_cond += len(grp) * (grp["log10_fHb"].mean() - fhb_cfd["log10_fHb"].mean()) ** 2

ss_part = 0.0
for src, grp in fhb_cfd.groupby("source"):
    ss_part += len(grp) * (grp["log10_fHb"].mean() - fhb_cfd["log10_fHb"].mean()) ** 2

print("=== 1. TOTAL VARIANCE DECOMPOSITION OF log10(fHb) (N = %d predictions, 6 labs x 6 conds) ===" % len(fhb_cfd))
print(f"Total SS(log10 fHb): {ss_tot_raw:.3f} (Total SD = {fhb_cfd['log10_fHb'].std(ddof=1):.3f} decades)")
print(f"  - Operating Condition (C1-C6) share: {100*ss_cond/ss_tot_raw:.1f}%")
print(f"  - Inter-Laboratory (Participant) share: {100*ss_part/ss_tot_raw:.1f}%")
print(f"  - Condition x Lab Interaction / Residual: {100*(ss_tot_raw - ss_cond - ss_part)/ss_tot_raw:.1f}%")

print("\n=== 2. ONE-WAY MARGINAL R^2 ON INTER-LAB BIAS log10(CFD / Exp) ===")
for f in factors:
    r2 = ols_r2_target(fhb_cfd, [f], "log10_ratio_to_exp")
    print(f"  - {f:20s}: R^2 = {100*r2:.1f}%")

# Compute within-group variance when Turbulence Model is fixed to k-omega SST (P1, P3s, P11)
sst_sub = fhb_cfd[fhb_cfd["turbulence_model"] == "k-omega SST"]
ss_sst_tot = np.sum((sst_sub["log10_ratio_to_exp"] - sst_sub["log10_ratio_to_exp"].mean()) ** 2)
print(f"\nWithin k-omega SST subset (P1, P3s, P11): SD(log10 CFD/Exp) = {sst_sub['log10_ratio_to_exp'].std(ddof=1):.3f} decades")
for src, grp in sst_sub.groupby("source"):
    print(f"  {src} ({grp['hemolysis_model'].iloc[0]}, {grp['time_integration'].iloc[0]}, {grp['num_cells_M'].iloc[0]}M): mean log10(CFD/Exp) = {grp['log10_ratio_to_exp'].mean():+.3f} (factor {10**grp['log10_ratio_to_exp'].mean():.2f}x)")

# 4. Compare Absolute fHb vs Relative RIH1 & RIH2 (excluding Condition 5 = 1.0)
print("\n=== 3. ABSOLUTE (fHb) vs RELATIVE (RIH1, RIH2) INTER-LAB DISPERSION (C1-C4, C6) ===")
for metric_name in ["fHb", "RIH1", "RIH2"]:
    sub = cfd[(cfd["metric"] == metric_name) & (cfd["condition"] != 5)].copy()
    exp_sub = exp[(exp["metric"] == metric_name) & (exp["condition"] != 5)].set_index("condition")["value"]
    sub["exp_val"] = sub["condition"].map(exp_sub)
    sub["rel_err_pct"] = 100.0 * (sub["value"] - sub["exp_val"]) / sub["exp_val"]
    sub["abs_log10_err"] = np.abs(np.log10(sub["value"] / sub["exp_val"]))
    # Inter-lab CV per condition
    cvs = []
    for c, g in sub.groupby("condition"):
        cvs.append(g["value"].std(ddof=1) / g["value"].mean())
    print(f"  {metric_name:5s}: N_obs={len(sub):2d}, N_labs={sub['source'].nunique()}, Mean Inter-Lab CV={100*np.mean(cvs):.1f}%, Median |log10(CFD/Exp)|={sub['abs_log10_err'].median():.3f} decades")

# 5. Generate 2-panel summary figure for the report
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Panel A: Inter-lab spread of log10(CFD / Exp) by Participant (annotated with Turbulence + Hemolysis + Time)
part_order = ["P2", "P4", "P23", "P1", "P11", "P3s"]
short_turb = {"k-omega SST": "k-ω SST", "Realizable k-e": "Realiz. k-ε", "Spalart-Allmaras": "S-A", "Unknown": "Unknown"}
short_hem = {"L power law": "L-PL", "E power law": "E-PL", "Strain-based": "Strain"}
labels = []
means = []
stds = []
for p in part_order:
    g = fhb_cfd[fhb_cfd["source"] == p]
    m = meta[meta["participant_id"] == p].iloc[0]
    t_lbl = short_turb.get(m["turbulence_model"], m["turbulence_model"])
    h_lbl = short_hem.get(m["hemolysis_model"], m["hemolysis_model"])
    labels.append(f"{p}\n({t_lbl}\n{h_lbl}, {m['time_integration'][0]})")
    means.append(g["log10_ratio_to_exp"].mean())
    stds.append(g["log10_ratio_to_exp"].std(ddof=1))

x = np.arange(len(part_order))
colors = ["#38b4d4", "#f3d71d", "#b1006a", "#005fff", "#e81322", "#00b752"]
axes[0].bar(x, means, yerr=stds, capsize=5, color=colors, edgecolor="black", alpha=0.85)
axes[0].axhline(0, color="black", linestyle="--", linewidth=1.2, label="Experimental Mean (0 decades)")
axes[0].axhspan(-0.3, 0.3, color="gray", alpha=0.15, label="±2x Factor Band")
axes[0].set_xticks(x)
axes[0].set_xticklabels(labels, fontsize=8)
axes[0].set_ylabel(r"$\log_{10}(\mathrm{fHb}_{\mathrm{CFD}} / \mathrm{fHb}_{\mathrm{Exp}})$  [decades]")
axes[0].set_title("(a) Interlaboratory Bias Across Modeling Choices\n(Same Turbulence Model SST Spans >2 Decades)")
axes[0].legend(fontsize=8, loc="upper left")
axes[0].grid(axis="y", linestyle=":", alpha=0.5)

# Panel B: Variance Decomposition Summary (Total log10 fHb Variance vs RIH1/RIH2 CV)
decomp_labels = [
    "Unexplained / Lab Implementation\n(Power-law C,α,β + Scalar Stress)",
    "Turbulence Model\n(Marginal R² on Bias)",
    "Hemolysis Class\n(L vs E vs Strain, Marginal R²)",
    "Operating Condition\n(C1–C6, Share of Total SS)"
]
# Wait: plot clean decomposition of Total SS(log10 fHb):
# Condition share vs Inter-lab explained by (Turbulence/Hemolysis) vs Within-class (C, alpha, beta, scalar stress)
# Even cleaner: plot two bars or pie/horizontal bar of Modeling Bias Variance Decomposition:
# Within k-omega SST (P1, P3s, P11) accounts for huge variance!
# Let's plot Inter-Lab CV (%) comparison: fHb vs RIH1 vs RIH2
metrics = ["Absolute fHb\n(Includes Empirical C)", "Relative RIH1\n(fHb / fHb5)", "Relative RIH2\n(MIH / MIH5)"]
mean_cvs = []
for metric_name in ["fHb", "RIH1", "RIH2"]:
    sub = cfd[(cfd["metric"] == metric_name) & (cfd["condition"] != 5)]
    cvs = [g["value"].std(ddof=1) / g["value"].mean() * 100.0 for _, g in sub.groupby("condition")]
    mean_cvs.append(np.mean(cvs))

bars = axes[1].bar(metrics, mean_cvs, color=["#d9534f", "#5bc0de", "#5cb85c"], edgecolor="black", width=0.55)
for bar, val in zip(bars, mean_cvs):
    axes[1].text(bar.get_x() + bar.get_width()/2, val + 4, f"{val:.1f}%", ha="center", va="bottom", fontweight="bold")
axes[1].set_ylabel("Mean Interlaboratory CV (%) across C1–C4, C6")
axes[1].set_title("(b) Dispersion Collapse: Absolute fHb vs. Relative RIH\n(Canceling Empirical Pre-factor C Reduces CV ~4x)")
axes[1].set_ylim(0, max(mean_cvs) * 1.18)
axes[1].grid(axis="y", linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig("results/fda_pump_uncertainty_decomposition.png", dpi=200)
print("\nSaved results/fda_pump_uncertainty_decomposition.png")
