import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("results", exist_ok=True)
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#333333"

# ==============================================================================
# PART 1: Ponnaluri et al. (2023) Interlaboratory Data
# ==============================================================================
fig11 = pd.read_csv("data/ponnaluri2023_fig11_digitized.csv")
meta = pd.read_csv("data/ponnaluri2023_table3_metadata.csv")

cfd = fig11[fig11["source"] != "Experiments"].merge(
    meta, left_on="source", right_on="participant_id", how="left"
)
exp = fig11[fig11["source"] == "Experiments"].copy()

fhb_cfd = cfd[cfd["metric"] == "fHb"].copy()
fhb_exp = exp[exp["metric"] == "fHb"].set_index("condition")["value"]
fhb_cfd["exp_fHb"] = fhb_cfd["condition"].map(fhb_exp)
fhb_cfd["log10_fHb"] = np.log10(fhb_cfd["value"])
fhb_cfd["log10_ratio"] = np.log10(fhb_cfd["value"] / fhb_cfd["exp_fHb"])

# Total SS decomposition
ss_tot_p = np.sum((fhb_cfd["log10_fHb"] - fhb_cfd["log10_fHb"].mean()) ** 2)
ss_cond_p = sum(len(g) * (g["log10_fHb"].mean() - fhb_cfd["log10_fHb"].mean()) ** 2 for _, g in fhb_cfd.groupby("condition"))
ss_lab_p = sum(len(g) * (g["log10_fHb"].mean() - fhb_cfd["log10_fHb"].mean()) ** 2 for _, g in fhb_cfd.groupby("source"))
ss_int_p = ss_tot_p - ss_cond_p - ss_lab_p

print("=== PART 1: PONNALURI 2023 INTERLABORATORY DECOMPOSITION ===")
print(f"Total SD(log10 fHb) = {fhb_cfd['log10_fHb'].std(ddof=1):.3f} dec | Lab={100*ss_lab_p/ss_tot_p:.1f}%, Cond={100*ss_cond_p/ss_tot_p:.1f}%, Int={100*ss_int_p/ss_tot_p:.1f}%")

# ==============================================================================
# PART 2: Yu et al. (2017) Orthogonal 3x3x3 Factorial ANOVA
# ==============================================================================
yu = pd.read_csv("data/yu2017_table3.csv")
yu_exp = yu[yu["model"] == "Exp"].iloc[0]
yu_fact = yu[yu["model"].isin(["A", "C", "D"])].copy()

long_rows = []
for _, r in yu_fact.iterrows():
    for sr_col, sr_val in [("sr_250", 250), ("sr_600", 600), ("sr_1000", 1000)]:
        long_rows.append({
            "model": r["model"],
            "params": r["params"],
            "stress": r["stress"],
            "shear_rate": sr_val,
            "val": r[sr_col],
            "exp_val": yu_exp[sr_col],
            "log10_err": np.log10(r[sr_col] / yu_exp[sr_col]),
        })
ydf = pd.DataFrame(long_rows)

# Exact orthogonal ANOVA SS on log10_err (balanced 3x3x3x3 = 81 obs)
grand_mean = ydf["log10_err"].mean()
ss_tot_y = np.sum((ydf["log10_err"] - grand_mean) ** 2)
ss_model = sum(len(g) * (g["log10_err"].mean() - grand_mean) ** 2 for _, g in ydf.groupby("model"))
ss_params = sum(len(g) * (g["log10_err"].mean() - grand_mean) ** 2 for _, g in ydf.groupby("params"))
ss_stress = sum(len(g) * (g["log10_err"].mean() - grand_mean) ** 2 for _, g in ydf.groupby("stress"))
ss_sr = sum(len(g) * (g["log10_err"].mean() - grand_mean) ** 2 for _, g in ydf.groupby("shear_rate"))
ss_res_y = ss_tot_y - (ss_model + ss_params + ss_stress + ss_sr)

print("\n=== PART 2: YU 2017 ORTHOGONAL FACTORIAL ANOVA (N=81, Models A/C/D x HO/ZT/GW x sb/sp/svm) ===")
print(f"Total SD(log10 CFD/Exp) = {ydf['log10_err'].std(ddof=1):.3f} dec (95% GUM factor = {10**(2*ydf['log10_err'].std(ddof=1)):.1f}x)")
print(f"  Formulation (A/C/D)      : {100*ss_model/ss_tot_y:.1f}%")
print(f"  Power-Law Constants (HO/ZT/GW): {100*ss_params/ss_tot_y:.1f}%")
print(f"  Scalar Stress (sb/sp/svm): {100*ss_stress/ss_tot_y:.1f}%")
print(f"  Shear Rate (250/600/1000): {100*ss_sr/ss_tot_y:.1f}%")
print(f"  Interactions / Residual  : {100*ss_res_y/ss_tot_y:.1f}%")

# Save ANOVA table
anova_df = pd.DataFrame([
    {"Factor": "Formulation (Model A vs C vs D)", "SS_log10": round(ss_model, 3), "Variance_Share_pct": round(100*ss_model/ss_tot_y, 1)},
    {"Factor": "Power-Law Constants (HO vs ZT vs GW)", "SS_log10": round(ss_params, 3), "Variance_Share_pct": round(100*ss_params/ss_tot_y, 1)},
    {"Factor": "Scalar Stress Definition (sb vs sp vs svm)", "SS_log10": round(ss_stress, 3), "Variance_Share_pct": round(100*ss_stress/ss_tot_y, 1)},
    {"Factor": "Shear Rate Regime (250-1000 s^-1)", "SS_log10": round(ss_sr, 3), "Variance_Share_pct": round(100*ss_sr/ss_tot_y, 1)},
    {"Factor": "Interactions & Residual", "SS_log10": round(ss_res_y, 3), "Variance_Share_pct": round(100*ss_res_y/ss_tot_y, 1)},
])
anova_df.to_csv("results/yu2017_orthogonal_anova.csv", index=False)

# ==============================================================================
# PART 3: Two-Tier Cross-Study GUM Standard Uncertainty Hierarchy
# ==============================================================================
def cov_to_ulog10(cov):
    return np.log10(np.e) * np.sqrt(np.log(1.0 + cov ** 2))

# Compute exact pure single-factor (ceteris paribus) u_log10 from Yu 2017 balanced 3x3x3x3 matrix
def pure_single_factor_u(df_in, target_col, hold_cols):
    # RMS of sample SD across all cells where hold_cols are fixed
    vars_list = [g["log10_err"].var(ddof=1) for _, g in df_in.groupby(hold_cols)]
    return float(np.sqrt(np.mean(vars_list)))

u_yu_form = pure_single_factor_u(ydf, "model", ["params", "stress", "shear_rate"])
u_yu_const = pure_single_factor_u(ydf, "params", ["model", "stress", "shear_rate"])
u_yu_stress = pure_single_factor_u(ydf, "stress", ["model", "params", "shear_rate"])

# 6-lab RIH1 computed directly from digitized fHb(Ci)/fHb(C5) across all 6 fHb-reporting labs
fhb_piv = fhb_cfd.pivot(index="condition", columns="source", values="value")
rih1_6 = fhb_piv.div(fhb_piv.loc[5], axis=1)
rih1_6_long = rih1_6.drop(index=5).reset_index().melt(id_vars="condition", var_name="source", value_name="value").dropna()
rih1_exp_map = (exp[exp["metric"] == "fHb"].set_index("condition")["value"] / exp[(exp["metric"] == "fHb") & (exp["condition"] == 5)]["value"].iloc[0]).to_dict()
rih1_6_long["exp_val"] = rih1_6_long["condition"].map(rih1_exp_map)
rih1_6_long["log10_err"] = np.log10(rih1_6_long["value"] / rih1_6_long["exp_val"])
u_rih_6 = float(rih1_6_long["log10_err"].std(ddof=1))

rih_all = cfd[(cfd["metric"].isin(["RIH1", "RIH2"])) & (cfd["condition"] != 5)].copy()
rih_exp_map = exp[exp["metric"].isin(["RIH1", "RIH2"])].set_index(["metric", "condition"])["value"].to_dict()
rih_all["exp_val"] = [rih_exp_map[(m, c)] for m, c in zip(rih_all["metric"], rih_all["condition"])]
rih_all["log10_err"] = np.log10(rih_all["value"] / rih_all["exp_val"])
u_rih = float(rih_all["log10_err"].std(ddof=1))

# Load PIV MC Regime B mean u_log10 if available
piv_mc_u = 0.144
if os.path.exists("results/piv_monte_carlo_summary.csv"):
    mc_tmp = pd.read_csv("results/piv_monte_carlo_summary.csv")
    piv_mc_u = float(mc_tmp["u_log10_RegimeB_LockedHO"].mean())

hierarchy = [
    # Tier A: Multi-Factor Benchmarks
    {"Tier": "Tier A: Multi-Factor", "Source": "All-Factor Blind Spread (Ponnaluri 2023 fHb)", "Category": "Multi-Factor", "u_log10_decades": round(fhb_cfd["log10_ratio"].std(ddof=1), 3), "GUM_95x_Factor": round(10**(2*fhb_cfd["log10_ratio"].std(ddof=1)), 1), "Study": "Ponnaluri 2023"},
    {"Tier": "Tier A: Multi-Factor", "Source": "Hemolysis Module Combined (Yu 2017)", "Category": "Multi-Factor", "u_log10_decades": round(ydf["log10_err"].std(ddof=1), 3), "GUM_95x_Factor": round(10**(2*ydf["log10_err"].std(ddof=1)), 1), "Study": "Yu 2017"},
    {"Tier": "Tier A: Multi-Factor", "Source": "Inter-Lab Spread Using RIH (Ponnaluri 2023)", "Category": "Multi-Factor", "u_log10_decades": round(u_rih, 3), "GUM_95x_Factor": round(10**(2*u_rih), 2), "Study": "Ponnaluri 2023"},
    # Tier B: Single-Factor / Input-Group Controlled Sensitivities
    {"Tier": "Tier B: Single-Factor", "Source": "Hemolysis Formulation Only (Yu 2017 A/C/D)", "Category": "Single: Model Form", "u_log10_decades": round(u_yu_form, 3), "GUM_95x_Factor": round(10**(2*u_yu_form), 1), "Study": "Yu 2017"},
    {"Tier": "Tier B: Single-Factor", "Source": "Power-Law Constants Only (HO/ZT/GW, Yu 2017)", "Category": "Single: Constants", "u_log10_decades": round(u_yu_const, 3), "GUM_95x_Factor": round(10**(2*u_yu_const), 1), "Study": "Yu 2017"},
    {"Tier": "Tier B: Single-Factor", "Source": "Scalar Stress Definition Only (Yu 2017 σb/σp/σvm)", "Category": "Single: Scalar Stress", "u_log10_decades": round(u_yu_stress, 3), "GUM_95x_Factor": round(10**(2*u_yu_stress), 2), "Study": "Yu 2017"},
    {"Tier": "Tier B: Single-Factor", "Source": "Porcine Constant + Flow Inputs (Mohammadi 2022)", "Category": "Single: Physical", "u_log10_decades": 0.193, "GUM_95x_Factor": 2.43, "Study": "Mohammadi 2022"},
    {"Tier": "Tier B: Single-Factor", "Source": "5 Physical/Operational Inputs (Karimi 2021)", "Category": "Single: Physical", "u_log10_decades": round(cov_to_ulog10(0.405), 3), "GUM_95x_Factor": round(10**(2*cov_to_ulog10(0.405)), 2), "Study": "Karimi 2021"},
    {"Tier": "Tier B: Single-Factor", "Source": "Viscosity, Flow & PIV Noise (This Study)", "Category": "Single: Physical", "u_log10_decades": round(piv_mc_u, 3), "GUM_95x_Factor": round(10**(2*piv_mc_u), 2), "Study": "This Study"},
    {"Tier": "Tier B: Single-Factor", "Source": "RANS Global NIH Mesh GCI (Good & Manning 2020)", "Category": "Single: Numerical", "u_log10_decades": round(np.log10(1.103) / 2.0, 3), "GUM_95x_Factor": 1.10, "Study": "Good & Manning 2020"},
    {"Tier": "Tier B: Single-Factor", "Source": "LES Mesh Resolution (Xiang 2023)", "Category": "Single: Numerical", "u_log10_decades": round(np.log10(1.0192), 4), "GUM_95x_Factor": 1.04, "Study": "Xiang 2023"},
    {"Tier": "Tier B: Single-Factor", "Source": "C5 Inlet Boundary Conditions (Xiang 2023)", "Category": "Single: Numerical", "u_log10_decades": round(np.log10(1.0091), 4), "GUM_95x_Factor": 1.02, "Study": "Xiang 2023"},
]

hier_df = pd.DataFrame(hierarchy)
hier_df.to_csv("results/cross_study_gum_hierarchy.csv", index=False)
print("\n=== PART 3: TWO-TIER CROSS-STUDY GUM UNCERTAINTY HIERARCHY ===")
print(hier_df.to_string(index=False))

# ==============================================================================
# FIGURE 1: Interlaboratory Bias & Dispersion Collapse (fHb vs RIH)
# ==============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12.5, 5.0))
part_order = ["P2", "P4", "P23", "P1", "P11", "P3s"]
short_turb = {"k-omega SST": "k-ω SST", "Realizable k-e": "Realiz. k-ε", "Spalart-Allmaras": "S-A", "Unknown": "Unknown"}
short_hem = {"L power law": "L-PL", "E power law": "E-PL", "Strain-based": "Strain"}
labels, means, stds = [], [], []
for p in part_order:
    g = fhb_cfd[fhb_cfd["source"] == p]
    m = meta[meta["participant_id"] == p].iloc[0]
    labels.append(f"{p}\n({short_turb[m['turbulence_model']]}\n{short_hem[m['hemolysis_model']]}, {m['time_integration'][0]})")
    means.append(g["log10_ratio"].mean())
    stds.append(g["log10_ratio"].std(ddof=1))

x = np.arange(len(part_order))
colors = ["#38b4d4", "#f3d71d", "#b1006a", "#005fff", "#e81322", "#00b752"]
axes[0].bar(x, means, yerr=stds, capsize=5, color=colors, edgecolor="black", alpha=0.88)
axes[0].axhline(0, color="black", linestyle="--", linewidth=1.2, label="Experimental Mean (0 decades)")
axes[0].axhspan(-0.3, 0.3, color="gray", alpha=0.15, label="±2× Factor Band")
axes[0].set_xticks(x)
axes[0].set_xticklabels(labels, fontsize=8.5)
axes[0].set_ylabel(r"$\log_{10}(\mathrm{fHb}_{\mathrm{CFD}} / \mathrm{fHb}_{\mathrm{Exp}})$  [decades]")
axes[0].set_title("(a) Interlaboratory Bias Across Modeling Choices\n(Same Turbulence Model k-ω SST Spans >2 Decades)")
axes[0].legend(fontsize=8.5, loc="upper left")
axes[0].text(
    0.98, 0.04,
    "Abbreviations:\nE-PL / L-PL: Eulerian / Lagrangian power law\nS / T: Steady / Transient; S-A: Spalart–Allmaras\nRealiz. k-ε: Realizable k-ε",
    transform=axes[0].transAxes, ha="right", va="bottom", fontsize=7.3,
    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#bbbbbb", alpha=0.90),
)
axes[0].grid(axis="y", linestyle=":", alpha=0.5)

metrics = ["Absolute fHb\n(6 Labs, N=29)", "Relative RIH1\n(Same 6 Labs, N=29)", "Relative RIH2\n(MIH/MIH5, N=25)"]
mean_cvs = [
    np.mean([g["value"].std(ddof=1) / g["value"].mean() * 100.0 for _, g in cfd[(cfd["metric"] == "fHb") & (cfd["condition"] != 5)].groupby("condition")]),
    np.mean([g["value"].std(ddof=1) / g["value"].mean() * 100.0 for _, g in rih1_6_long.groupby("condition")]),
    np.mean([g["value"].std(ddof=1) / g["value"].mean() * 100.0 for _, g in cfd[(cfd["metric"] == "RIH2") & (cfd["condition"] != 5)].groupby("condition")]),
]

bars = axes[1].bar(metrics, mean_cvs, color=["#d9534f", "#5bc0de", "#5cb85c"], edgecolor="black", width=0.55)
for bar, val in zip(bars, mean_cvs):
    axes[1].text(bar.get_x() + bar.get_width()/2, val + 4, f"{val:.1f}%", ha="center", va="bottom", fontweight="bold")
axes[1].set_ylabel("Mean Interlaboratory CV (%) across C1–C4, C6")
axes[1].set_title("(b) Dispersion Collapse: Absolute fHb vs. Relative RIH\n(Canceling Pre-factor C Reduces CV ~3×)")
axes[1].set_ylim(0, max(mean_cvs) * 1.18)
axes[1].grid(axis="y", linestyle=":", alpha=0.5)
plt.tight_layout()
plt.savefig("results/fig1_interlab_dispersion_and_rih.png", dpi=220)
plt.close()

# ==============================================================================
# FIGURE 2: Condition-by-Condition Profiles (fHb log scale vs RIH1/RIH2)
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.2))
markers = {"Experiments": "s", "P1": "o", "P2": "^", "P3s": "D", "P4": "v", "P11": "P", "P23": "X", "P5": "*", "P14": "<"}
cmap = {"Experiments": "black", "P1": "#005fff", "P2": "#38b4d4", "P3s": "#00b752", "P4": "#d4af00", "P5": "#ed7d2f", "P11": "#e81322", "P14": "#dc57dc", "P23": "#b1006a"}

for ax, mname, title, is_log in [
    (axes[0], "fHb", "(a) Absolute fHb (mg/dL)", True),
    (axes[1], "RIH1", "(b) Relative Index RIH1 (fHb/fHb5)", False),
    (axes[2], "RIH2", "(c) Relative Index RIH2 (MIH/MIH5)", False),
]:
    sub = fig11[fig11["metric"] == mname]
    for src, g in sub.groupby("source"):
        g = g.sort_values("condition")
        lw = 2.4 if src == "Experiments" else 1.4
        ls = "-" if src == "Experiments" else "--"
        ax.plot(g["condition"], g["value"], marker=markers.get(src, "o"), color=cmap.get(src, "gray"),
                linewidth=lw, linestyle=ls, markersize=6, label=src, alpha=0.9)
    if is_log:
        ax.set_yscale("log")
        ax.set_ylabel("fHb (mg/dL) [log scale]")
    else:
        ax.axhline(1.0, color="gray", linestyle=":", alpha=0.6)
        ax.set_ylabel(f"{mname} (normalized to C5)")
    ax.set_xticks(range(1, 7))
    ax.set_xticklabels([f"C{i}" for i in range(1, 7)])
    ax.set_xlabel("FDA Pump Operating Condition")
    ax.set_title(title)
    ax.grid(True, linestyle=":", alpha=0.5)

axes[1].text(
    0.58, 0.96,
    "Note: Only P1, P11, P23\nreported RIH1 in [10]\n(P2, P3s, P4 reported RIH2).",
    transform=axes[1].transAxes, ha="center", va="top", fontsize=7.5,
    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#bbbbbb", alpha=0.90),
)

# Place shared legend cleanly above the 3 panels across all 3 subplots so every curve appears
leg_dict = {}
for ax in axes:
    h_list, l_list = ax.get_legend_handles_labels()
    for h, l in zip(h_list, l_list):
        if l not in leg_dict:
            leg_dict[l] = h
order_pref = ["Experiments", "P1", "P2", "P3s", "P4", "P5", "P11", "P14", "P23"]
handles = [leg_dict[k] for k in order_pref if k in leg_dict]
labels_leg = [k for k in order_pref if k in leg_dict]
fig.legend(handles, labels_leg, loc="upper center", ncol=9, fontsize=8.5, frameon=True, bbox_to_anchor=(0.5, 0.99))
plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig("results/fig2_condition_profiles_fhb_vs_rih.png", dpi=220)
plt.close()

# ==============================================================================
# FIGURE 3: Orthogonal 3-Way ANOVA (Yu 2017) + Cross-Study GUM Hierarchy
# ==============================================================================
fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2))

# Panel A: Orthogonal 3-way ANOVA shares (Yu 2017)
f_labels = [
    "Formulation\n(A / C / D)",
    "Constants\n(HO / ZT / GW)",
    "Scalar Stress\n(σb / σp / σvm)",
    "Shear Rate\n(250–1000 s⁻¹)",
    "Interaction\n& Residual"
]
f_vals = anova_df["Variance_Share_pct"].values
f_cols = ["#4e79a7", "#e15759", "#f28e2b", "#76b7b2", "#bab0ac"]
bars_a = axes[0].bar(range(len(f_labels)), f_vals, color=f_cols, edgecolor="black", width=0.6)
for bar, val in zip(bars_a, f_vals):
    axes[0].text(bar.get_x() + bar.get_width()/2, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontweight="bold", fontsize=9)
axes[0].set_xticks(range(len(f_labels)))
axes[0].set_xticklabels(f_labels, fontsize=8.5)
axes[0].set_ylabel("Share of Total Variance in log10(CFD/Exp) [%]")
axes[0].set_title("(a) Exact 4-Way ANOVA Variance Decomposition\n(Yu et al., 2017 Balanced 3×3×3×3 Factorial, N=81)")
axes[0].set_ylim(0, max(f_vals) * 1.18)
axes[0].grid(axis="y", linestyle=":", alpha=0.5)

# Panel B: Two-Tier Cross-Study GUM Standard Uncertainty Hierarchy (u_log10)
tier_b = hier_df[hier_df["Tier"] == "Tier B: Single-Factor"].sort_values("u_log10_decades", ascending=True)
tier_a = hier_df[hier_df["Tier"] == "Tier A: Multi-Factor"].sort_values("u_log10_decades", ascending=True)
h_plot = pd.concat([tier_b, tier_a], ignore_index=True)

y_pos = np.arange(len(h_plot))
cat_cols = {
    "Multi-Factor": "#343a40",
    "Single: Model Form": "#4e79a7",
    "Single: Constants": "#e15759",
    "Single: Scalar Stress": "#f28e2b",
    "Single: Physical": "#f1c40f",
    "Single: Numerical": "#5cb85c",
}
b_cols = [cat_cols[c] for c in h_plot["Category"]]
bars_b = axes[1].barh(y_pos, h_plot["u_log10_decades"], color=b_cols, edgecolor="black", height=0.65)
for bar, val, fac in zip(bars_b, h_plot["u_log10_decades"], h_plot["GUM_95x_Factor"]):
    axes[1].text(val + 0.02, bar.get_y() + bar.get_height()/2, f"{val:.3f} dec ({fac}×)", va="center", fontsize=8.2)

split_y = len(tier_b) - 0.5
axes[1].axhline(split_y, color="black", linestyle="--", linewidth=1.2)
axes[1].text(1.98, split_y + 0.50, "Tier A: Multi-Factor Benchmarks", ha="right", va="center", fontsize=8.5, fontweight="bold", color="#343a40", bbox=dict(boxstyle="round,pad=0.25", facecolor="#f0f0f0", edgecolor="#343a40", alpha=0.85))
axes[1].text(1.98, 2.0, "Tier B: Single-Factor /\nInput-Group Sensitivities", ha="right", va="center", fontsize=8.5, fontweight="bold", color="#2c5e3b", bbox=dict(boxstyle="round,pad=0.3", facecolor="#f4f9f4", edgecolor="#2c5e3b", alpha=0.85))

axes[1].set_yticks(y_pos)
axes[1].set_yticklabels(h_plot["Source"], fontsize=8.0)
axes[1].set_xlabel(r"GUM Standard Uncertainty $u_{\log_{10}}$ [decades]")
axes[1].set_title("(b) Two-Tier GUM Uncertainty Hierarchy\n(Multi-Factor Benchmarks vs. Controlled Sensitivities)")
axes[1].set_xlim(0, 2.05)
axes[1].grid(axis="x", linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig("results/fig3_uq_hierarchy_and_anova.png", dpi=220)
plt.close()
print("\nGenerated fig1, fig2, fig3 in results/ successfully.")
