import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#333333"

mc_df = pd.read_csv("results/piv_monte_carlo_summary.csv")
fig11 = pd.read_csv("data/ponnaluri2023_fig11_digitized.csv")
cfd = fig11[fig11["source"] != "Experiments"]

# Compute exact per-condition CV (%) across C1..C4, C6 for fHb, RIH1, RIH2
cv_stats = {}
for m in ["fHb", "RIH1", "RIH2"]:
    sub = cfd[(cfd["metric"] == m) & (cfd["condition"] != 5)]
    cvs = [g["value"].std(ddof=1) / g["value"].mean() * 100.0 for _, g in sub.groupby("condition")]
    cv_stats[m] = (np.mean(cvs), np.min(cvs), np.max(cvs))
    print(f"{m}: mean={cv_stats[m][0]:.1f}%, range=[{cv_stats[m][1]:.1f}%, {cv_stats[m][2]:.1f}%]")

fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.1))

cats = [
    "Nozzle Exp.\nInter-Lab\n(Herbertson 2015)",
    "Nozzle Exp.\nRel. Ratio\n(6 vs 5 L/min)",
    "Nozzle Exp.\nSame-Day\nRepeatability",
    "Pump CFD\nAbsolute fHb\n(Ponnaluri 2023)",
    "Pump CFD\nRel. RIH1\n(fHb/fHb5)",
    "Pump CFD\nRel. RIH2\n(MIH/MIH5)",
]
vals = [
    69.5,
    18.6,
    18.0,
    cv_stats["fHb"][0],
    cv_stats["RIH1"][0],
    cv_stats["RIH2"][0],
]
# Asymmetric error bars showing [min, max] range across conditions/benchmarks (0 where single value)
err_low = [
    69.5 - 54.0,
    0.0,
    0.0,
    cv_stats["fHb"][0] - cv_stats["fHb"][1],
    cv_stats["RIH1"][0] - cv_stats["RIH1"][1],
    cv_stats["RIH2"][0] - cv_stats["RIH2"][1],
]
err_high = [
    85.0 - 69.5,
    0.0,
    0.0,
    cv_stats["fHb"][2] - cv_stats["fHb"][0],
    cv_stats["RIH1"][2] - cv_stats["RIH1"][0],
    cv_stats["RIH2"][2] - cv_stats["RIH2"][0],
]
cols = ["#7f8c8d", "#95a5a6", "#bdc3c7", "#d9534f", "#5bc0de", "#5cb85c"]

bars = axes[0].bar(range(len(cats)), vals, yerr=[err_low, err_high], capsize=5,
                   error_kw={"elinewidth": 1.4, "ecolor": "#222222"},
                   color=cols, edgecolor="black", width=0.58)
for idx, (b, v, eh) in enumerate(zip(bars, vals, err_high)):
    y_txt = v + eh + 5
    lbl = f"{v:.1f}%" if eh == 0 else f"{v:.1f}%\n[{v-err_low[idx]:.0f}–{v+eh:.0f}%]"
    axes[0].text(b.get_x() + b.get_width()/2, y_txt, lbl, ha="center", va="bottom", fontweight="bold", fontsize=8.0)

axes[0].axvline(2.5, color="black", linestyle="--", linewidth=1.0, alpha=0.6)
axes[0].text(1.0, 265, "FDA Nozzle\n(Experimental)", ha="center", fontsize=9, fontweight="bold", color="#555555")
axes[0].text(4.0, 265, "FDA Blood Pump\n(Inter-Lab CFD)", ha="center", fontsize=9, fontweight="bold", color="#222222")
axes[0].set_xticks(range(len(cats)))
axes[0].set_xticklabels(cats, fontsize=8)
axes[0].set_ylabel("Coefficient of Variation, CV (%) [Mean & Range]")
axes[0].set_title("(a) Dual-Benchmark Dispersion: Nozzle (Exp.) vs. Blood Pump (CFD)\n(Error Bars Show Min–Max Range Across Operating Conditions)")
axes[0].set_ylim(0, 295)
axes[0].grid(axis="y", linestyle=":", alpha=0.5)

# Panel B: Independent 10,000-Sample PIV Monte Carlo Uncertainty (u_log10 across C1..C6)
conds = mc_df["Condition"].values
w = 0.26
axes[1].bar(conds - w, mc_df["u_log10_RegimeA_Full"], width=w, color="#d9534f", edgecolor="black", label="Regime A: Unconstrained Constants (HO/ZT/GW)")
axes[1].bar(conds, mc_df["u_log10_RegimeB_LockedHO"], width=w, color="#f0ad4e", edgecolor="black", label="Regime B: Locked Porcine Constants (HO)")
axes[1].bar(conds + w, mc_df["u_log10_RIH_A"].values, width=w, color="#5bc0de", edgecolor="black", label="Regime C: Relative Normalization (RIH, under Regime A)")

axes[1].set_xticks(conds)
axes[1].set_xticklabels([f"C{c}" for c in conds])
axes[1].set_xlabel("FDA Blood Pump Operating Condition (PIV Blade Passage Q1)")
axes[1].set_ylabel(r"Monte Carlo Standard Uncertainty $u_{\log_{10}}$ [decades]")
axes[1].set_title("(b) Independent 10,000-Sample PIV Monte Carlo Propagation\n(Locking Constants or Normalizing RIH Cuts $u_{\\log_{10}}$ by 5–6×)")
axes[1].set_ylim(0, 0.90)
axes[1].legend(fontsize=8, loc="upper left")
axes[1].grid(axis="y", linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig("results/fig4_dual_benchmark_and_piv_mc.png", dpi=220)
plt.close()
print("Saved results/fig4_dual_benchmark_and_piv_mc.png")
