# 🩸 Why Do Blood Pump CFD Hemolysis Predictions Disagree by 10,000×?

> **Uncertainty Decomposition of Hemolysis Predictions for the FDA Benchmark Blood Pump with Nozzle Experimental Comparators Under ASME V&V40**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Standard: ASME V&V 40](https://img.shields.io/badge/Credibility-ASME%20V%26V%2040%20%7C%20VVUQ%2040.1--2026-teal.svg)](#4-what-this-means-for-fda-submissions-asme-vv-40--vvuq-401-2026)

---

## 🎯 The $10,000\times$ Mystery in Computational Blood Damage

Imagine 24 experienced CFD teams around the world simulating **the exact same centrifugal blood pump** at **the exact same operating conditions** using **the exact same FDA benchmark geometry**.

- When predicting **pressure head**, almost everyone nails it within two experimental standard deviations.
- When predicting **hemolysis (free hemoglobin, fHb)**, the numbers explode across **3 to 4 orders of magnitude**—from `0.41 mg/dL` to `5,371 mg/dL` (`3,699×` to `10,054×` spread at the exact same flow rate and RPM!).

Because teams freely mixed solvers, turbulence models, meshes, and unreported empirical constants, the original FDA round-robin study (Ponnaluri et al., 2023) concluded it was *"unable to isolate the effect of individual modeling choices."*

**This repository cracks open that black box.** Using a metrological **GUM-inspired logarithmic uncertainty budget ($u_{\log_{10}}$ in decades)** across eight peer-reviewed benchmarks and a **10,000-sample Monte Carlo propagation on official FDA PIV velocity fields**, we separate the real error drivers from computational noise.

---

## 🔍 Four Takeaways That Change How You Run Blood-Damage CFD

### 1. Don't Blame the Turbulence Model First—Watch Out for Observational Confounding
A naive regression on the blinded FDA pump data makes `turbulence_model` look like the culprit ($R^2 = 70.5\%$). **It's a statistical mirage.** When we stratify within the three labs that all used the **exact same $k\text{-}\omega$ SST** turbulence model (`P1`, `P11`, `P3s`), their predictions *still* span **2.2 decades** (`0.87×` to `135.59×` of the experimental mean). Overall, **94.0%** of total $\log_{10}(\mathrm{fHb})$ variance sits between laboratories, versus only **2.0%** from pump operating conditions (`C1–C6`).

![Interlaboratory Dispersion and RIH Collapse](results/fig1_interlab_dispersion_and_rih.png)

### 2. Where the Variance Actually Lives (Orthogonal 3-Way ANOVA)
Using balanced $3 \times 3 \times 3$ factorial data ($N = 81$) extracted from Yu et al. (2017) on an identical flow field, exact 3-way ANOVA partitions the controlled variance cleanly:
- **54.0%** — Hemolysis model **formulation** (e.g., Eulerian/Lagrangian integration form)
- **30.2%** — Empirical **power-law constants** $(C, \alpha, \beta)$ (porcine Heuser–Opitz vs. ovine Zhang vs. human Giersiepen)
- **3.6%** — **Scalar stress invariant** ($\sigma_b$ vs. $\sigma_p$ vs. $\sigma_{vm}$)

Together, constitutive choices explain **87.8%** of controlled variance—before a single mesh cell is refined.

### 3. Stop Polishing 1% Details While Ignoring 84% Constitutive Uncertainty
Putting all eight studies on one common logarithmic scale ($u_{\log_{10}}$) reveals a **35- to 250-fold gap** between constitutive choices and reported numerical sensitivities:

| Tier & Uncertainty Source | Standard Uncertainty $u_{\log_{10}}$ | Nominal 95% Factor ($10^{2u}$) |
| :--- | :---: | :---: |
| **Tier A:** Blinded all-factor inter-lab spread (Ponnaluri 2023) | `1.332 dec` (`1.333` raw) | `460.4×` (`482×–1,146×` by cond.) |
| **Tier A:** Combined hemolysis module (Yu 2017) | `1.066 dec` | `135.5×` |
| **Tier B:** Hemolysis formulation only (Yu 2017) | `0.976 dec` | `89.6×` |
| **Tier B:** Power-law constants only (Yu 2017) | `0.746 dec` | `31.0×` |
| **Tier B:** Viscous scalar stress definition (Yu 2017) | `0.249 dec` | `3.15×` |
| **Tier B:** Physical/viscosity inputs (Karimi 2021 / PIV MC) | `0.144–0.169 dec` | `1.94×–2.18×` |
| **Tier B:** RANS global NIH mesh GCI (Good & Manning 2020) | `0.021 dec` | `1.10×` |
| **Tier B:** LES mesh & C5 inlet BC (Xiang et al. 2023) | `0.0039–0.0083 dec` | `1.02×–1.04×` |

![Two-Tier GUM Uncertainty Hierarchy and Orthogonal ANOVA](results/fig3_uq_hierarchy_and_anova.png)

### 4. Relative Normalization (`RIH`) Helps—But Single-Point Calibration Isn't Enough
Normalizing each CFD submission to nominal Condition 5 ($\mathrm{RIH}_1 = \mathrm{fHb}/\mathrm{fHb}_5$, $\mathrm{RIH}_2 = \mathrm{MIH}/\mathrm{MIH}_5$) cancels the empirical pre-factor $C$:
- Mean interlaboratory CV drops from **210.2%** down to **63.3%–84.2%** (`u_log10 = 0.350 dec`), landing right inside the **54%–85% CV** interlaboratory scatter of *actual* multi-lab *in vitro* FDA nozzle experiments (Herbertson et al., 2015)—though still **3.4–4.5× wider** than paired experimental ratios (**18.6% CV**).
- **Watch out for off-design traps:** Even after aligning at Condition 5, **5 out of 8 CFD submissions** missed the high-flow hemolysis surge at Condition 6 (`7.0 L/min, 3500 rpm`), staying flat below `1.0` while experiments jumped to `3.09–3.69`.
- Our illustrative **10,000-sample Monte Carlo propagation** on official FDA Quadrant-1 PIV velocity fields confirms the same 5–6× collapse: unconstrained constants yield `0.650–0.738 dec`, whereas locking porcine constants (`0.137–0.153 dec`) or normalizing to `RIH` (`0.099–0.121 dec`) keeps uncertainty tightly bounded.

---

## 🛡️ What This Means for FDA Submissions (ASME V&V 40 / VVUQ 40.1-2026)

1. **Reframe the Context of Use (COU):** Consistent with the worst-case ranking paradigm in **ASME VVUQ 40.1-2026**, replace uncalibrated absolute `fHb` safety thresholds with **comparator-based relative ranking (`RIH`)** or worst-case condition identification.
2. **Separate Calibration from Validation (FDA 2023 8-Category Guidance):** Baseline alignment at Condition 5 is **Category 2 (Model Calibration)**—never validation. True **Category 3 (Bench Validation)** and **Category 6 (Emergent Behavior)** must test off-design low-flow recirculation (`C1, C2`) and high-flow surge (`C6`), propagating `C5` experimental uncertainty into all ratios.
3. **Lock Model Form & Exclude Unvalidated Reynolds Stress:** Explicitly lock species-matched $(C, \alpha, \beta)$ and viscous scalar-stress invariants, avoid inflating shear stress with unvalidated RANS Reynolds stresses, and propagate **Category 8** blood-viscosity UQ (`0.144–0.169 dec`).
4. **Enforce V&V 40 Use Error Controls:** Standardize machine-readable parameter lockfiles and unit audits to prevent reporting/unit mismatches.

---

## 📂 Repository Structure

- **`data/`**: Digitized and extracted benchmark tables (`ponnaluri2023_fig11_digitized.csv`, `ponnaluri2023_table3_metadata.csv`, `yu2017_table3.csv`, `bioeng2023_sensitivity_extracted.csv`, `consolidated_evidence_matrix.csv`, `NIWpaper_references.ris`).
- **`scripts/`**: Reproducible Python pipelines:
  - `analyze_uncertainty.py` — Variance decomposition and confounding audit of Ponnaluri et al. (2023)
  - `run_full_synthesis.py` — Orthogonal 3-way ANOVA (Yu et al., 2017) and two-tier GUM uncertainty hierarchy (Figures 1–3)
  - `piv_monte_carlo_uq.py` — 10,000-sample Monte Carlo sensitivity propagation on FDA Quadrant-1 PIV velocity fields
  - `generate_fig4.py` — Dual-benchmark nozzle vs. pump CV comparison and PIV propagation plot (Figure 4)
  - `make_300dpi_figs.py` — Exports 300 DPI submission figures
  - `build_submission_docx.py` — Builds formatted `Title_Page.docx`, `Main_Manuscript.docx`, and `Cover_Letter.docx` with automated citation-order and prose audits
- **`results/`**: Summary CSV tables and figures.
- **`submission_Artificial_Organs/`**: Final submission package (`Main_Manuscript.docx`, `Title_Page.docx`, `Cover_Letter.docx`, `Figures/Figure_1.png`–`Figure_4.png`, and `Submission_Checklist_and_Reviewers.md`).

---

## ⚡ Quick Reproduction

```bash
pip install numpy pandas scipy matplotlib openpyxl python-docx pillow
python scripts/analyze_uncertainty.py
python scripts/run_full_synthesis.py
python scripts/generate_fig4.py
python scripts/build_submission_docx.py
```

To also regenerate `results/piv_monte_carlo_summary.csv` from the raw FDA OSEL PIV grids:

```bash
git clone https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks.git data/fda_benchmarks
python scripts/piv_monte_carlo_uq.py
```

## 📄 License

Released under the [MIT License](LICENSE).
