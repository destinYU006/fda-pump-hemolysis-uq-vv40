import os
import numpy as np
import pandas as pd
import openpyxl

os.makedirs("results", exist_ok=True)
rng = np.random.default_rng(42)

# Operating conditions C1..C6 (Q in L/min)
CONDITIONS = {
    1: {"Q": 2.5, "rpm": 2500},
    2: {"Q": 2.5, "rpm": 3500},
    3: {"Q": 4.5, "rpm": 3500},
    4: {"Q": 6.0, "rpm": 2500},
    5: {"Q": 6.0, "rpm": 3500},
    6: {"Q": 7.0, "rpm": 3500},
}

# Literature power-law parameter sets: (C, alpha, beta) for tau in Pa, t in s
PARAM_SETS = {
    "HO": (1.8e-8, 1.991, 0.765),   # Heuser & Opitz (1980), porcine
    "ZT": (1.228e-7, 1.9918, 0.6606),  # Zhang et al. (2011), ovine
    "GW": (3.62e-7, 2.416, 0.785),   # Giersiepen et al. (1990), human
}

def load_piv_grid(cond):
    path = f"data/fda_benchmarks/Blood Pump/Data/Blade Passage (Q1)/Mean_velocity_blade_passage_quad1_C{cond}_2022.xlsx"
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    def sheet_to_arr(name):
        ws = wb[name]
        rows = list(ws.iter_rows(values_only=True))
        # First row is X coords, first col is Y coords
        data = []
        for r in rows[1:]:
            row_vals = []
            for v in r[1:]:
                try:
                    row_vals.append(float(v))
                except (TypeError, ValueError):
                    row_vals.append(np.nan)
            data.append(row_vals)
        return np.array(data, dtype=float)
    mean_u = sheet_to_arr("Mean")
    std_u = sheet_to_arr("Stdev")
    wb.close()
    return mean_u, std_u

# Compute 2D spatial velocity gradient magnitude |grad U| on dx = dy = 0.0003 m
dx = 0.0003
piv_stats = {}
for c in range(1, 7):
    u_mean, u_std = load_piv_grid(c)
    gy, gx = np.gradient(u_mean, dx, dx)
    grad_mag = np.sqrt(gx ** 2 + gy ** 2)
    valid = np.isfinite(grad_mag) & np.isfinite(u_std) & (grad_mag > 0)
    piv_stats[c] = {
        "n_nodes": int(valid.sum()),
        "grad_mean": grad_mag[valid],
        "u_std_rel": np.nanmedian(u_std[valid] / np.maximum(u_mean[valid], 0.1)),
        "mean_shear_rate": float(np.mean(grad_mag[valid])),
        "p95_shear_rate": float(np.percentile(grad_mag[valid], 95)),
    }
    print(f"C{c}: valid PIV nodes={piv_stats[c]['n_nodes']}, mean |grad U|={piv_stats[c]['mean_shear_rate']:.1f} s^-1, p95={piv_stats[c]['p95_shear_rate']:.1f} s^-1, med PIV rel SD={100*piv_stats[c]['u_std_rel']:.1f}%")

# 10,000-sample Monte Carlo propagation
N_MC = 10000
# Pre-sample parameter sets for Regime A (uniformly across HO, ZT, GW + within-set jitter)
set_keys = rng.choice(["HO", "ZT", "GW"], size=N_MC)
C_A = np.array([PARAM_SETS[k][0] for k in set_keys]) * rng.lognormal(0.0, 0.20, size=N_MC)
alpha_A = np.array([PARAM_SETS[k][1] for k in set_keys]) * rng.normal(1.0, 0.03, size=N_MC)
beta_A = np.array([PARAM_SETS[k][2] for k in set_keys]) * rng.normal(1.0, 0.05, size=N_MC)

# Regime B: Locked Heuser-Opitz constants
C_B = np.full(N_MC, PARAM_SETS["HO"][0])
alpha_B = np.full(N_MC, PARAM_SETS["HO"][1])
beta_B = np.full(N_MC, PARAM_SETS["HO"][2])

# Porcine blood viscosity mu ~ N(4.06, 0.58^2) cP = 0.00406 +- 0.00058 Pa.s (Herbertson 2015 Table 1)
mu_mc = np.clip(rng.normal(0.00406, 0.00058, size=N_MC), 0.0020, 0.0070)
# Flow rate jitter ~4% CV (Herbertson 2015)
q_mult = np.clip(rng.normal(1.0, 0.04, size=N_MC), 0.8, 1.2)
# Residence time baseline at C5 (6 L/min): ~0.2 s
t5_base = 0.20

# To evaluate fast over N_MC samples, use 200-bin quantile representation of |grad U| per condition
mc_abs_A = {}
mc_abs_B = {}
for c in range(1, 7):
    g_arr = piv_stats[c]["grad_mean"]
    qs = np.percentile(g_arr, np.linspace(0.5, 99.5, 100))  # (100,)
    # PIV velocity-gradient uncertainty multiplier
    piv_mult = np.clip(rng.normal(1.0, piv_stats[c]["u_std_rel"], size=N_MC), 0.5, 1.8)
    t_c = t5_base * (CONDITIONS[5]["Q"] / (CONDITIONS[c]["Q"] * q_mult))  # (N_MC,)
    # tau matrix: (N_MC, 100)
    tau = (mu_mc[:, None] * piv_mult[:, None]) * qs[None, :]
    phi_A = np.mean(C_A[:, None] * (tau ** alpha_A[:, None]) * (t_c[:, None] ** beta_A[:, None]), axis=1)
    phi_B = np.mean(C_B[:, None] * (tau ** alpha_B[:, None]) * (t_c[:, None] ** beta_B[:, None]), axis=1)
    mc_abs_A[c] = phi_A
    mc_abs_B[c] = phi_B

rows = []
for c in range(1, 7):
    logA = np.log10(mc_abs_A[c])
    logB = np.log10(mc_abs_B[c])
    rih_A = mc_abs_A[c] / mc_abs_A[5]
    rih_B = mc_abs_B[c] / mc_abs_B[5]
    u_A = float(np.std(logA, ddof=1))
    u_B = float(np.std(logB, ddof=1))
    u_rih_A = float(np.std(np.log10(rih_A), ddof=1)) if c != 5 else 0.0
    u_rih_B = float(np.std(np.log10(rih_B), ddof=1)) if c != 5 else 0.0
    rows.append({
        "Condition": c,
        "u_log10_RegimeA_Full": round(u_A, 3),
        "GUM95_Factor_A": round(10 ** (2 * u_A), 1),
        "u_log10_RegimeB_LockedHO": round(u_B, 3),
        "GUM95_Factor_B": round(10 ** (2 * u_B), 2),
        "u_log10_RIH_A": round(u_rih_A, 3),
        "RIH_A_Mean": round(float(np.mean(rih_A)), 3),
        "RIH_A_SD": round(float(np.std(rih_A, ddof=1)), 3),
        "RIH_B_Mean": round(float(np.mean(rih_B)), 3),
        "RIH_B_SD": round(float(np.std(rih_B, ddof=1)), 3),
    })

mc_df = pd.DataFrame(rows)
mc_df.to_csv("results/piv_monte_carlo_summary.csv", index=False)
print("\n=== 10,000-SAMPLE PIV MONTE CARLO SUMMARY ===")
print(mc_df.to_string(index=False))
