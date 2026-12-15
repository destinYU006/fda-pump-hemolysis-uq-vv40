"""Check Full_Cohort ML LRT p-value of exp_combined in Stage 2 Mechanistic LMM."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(r"C:\Users\destin-mini\.t3\projects\niw")
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_aneurysm_2015_lmm import fit_lmm

df = pd.read_csv(ROOT / "data" / "aneurysm_cfd_2015" / "aneurysm_2015_tidy.csv")
for c in ["sac_awss_Pa", "sac_awss_norm", "sac_mwss_Pa", "sac_mwss_norm", "mca_diameter_mm", "mca_flow_rate_mLs"]:
    df[f"log_{c}"] = np.log(df[c].where(df[c] > 0))

mech_specs = [
    ("case_id", True),
    ("log_mca_flow_rate_mLs", False),
    ("log_mca_diameter_mm", False),
    ("mca_outflow_division", False),
    ("temporal_scheme_lbl", True),
    ("outflow_bc_lbl", True),
    ("rheology_lbl", True),
    ("exp_combined", False),
]
cols = ["team_id"] + [c for c, _ in mech_specs]
for tgt in ["log_sac_awss_Pa", "log_sac_awss_norm", "log_sac_mwss_Pa", "log_sac_mwss_norm"]:
    sub = df[cols + [tgt]].dropna().copy()
    m_full = fit_lmm(sub, tgt, mech_specs, method="ML")
    m_red = fit_lmm(sub, tgt, [s for s in mech_specs if s[0] != "exp_combined"], method="ML")
    lr = max(0.0, 2.0 * (m_full["loglik"] - m_red["loglik"]))
    p = float(stats.chi2.sf(lr, 1))
    print(f"Full Cohort {tgt}: exp_combined chi2={lr:.3f}, p={p:.4f}")
