[![DOI](https://zenodo.org/badge/github/1497124660.svg)](https://doi.org/10.5281/zenodo.25588274)
<div align="center">

[![English](https://img.shields.io/badge/Language-English-0b192c?style=for-the-badge)](README.md)
[![简体中文](https://img.shields.io/badge/语言-简体中文-16a34a?style=for-the-badge)](README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![ASME V&V 40](https://img.shields.io/badge/ASME-V%26V%2040--2018-0d9488?style=flat-square)](#part-ii-quantitative--regulatory-overview)
[![ASME VVUQ 40.1](https://img.shields.io/badge/ASME-VVUQ%2040.1--2026-0d9488?style=flat-square)](#part-ii-quantitative--regulatory-overview)
[![FDA CM&S](https://img.shields.io/badge/FDA%202023-CM%26S%20Credibility-1e5a99?style=flat-square)](#part-ii-quantitative--regulatory-overview)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab?style=flat-square)](#reproducibility-and-repository-structure)

<br/>

<img src="assets/hero_banner.svg" alt="FDA Blood Pump Hemolysis Uncertainty Decomposition" width="100%"/>

</div>

# Uncertainty Decomposition of Hemolysis Predictions for Benchmark Centrifugal Blood Pump and Nozzle Experimental Comparators

> **Author:** Dengtao Yu | **Target Journal:** *Artificial Organs* | **Open-Source Repository:** `fda-pump-hemolysis-uq-vv40`  
> **Companion Manuscript, Raw Data, Calculation Scripts, and 300 DPI Figures**

---

## Table of Contents
- [Part I — Plain-Language Guide (Easy to Understand)](#-part-i--plain-language-guide)
- [Part II — Quantitative & Regulatory Overview (Exact Metrics & Formulas)](#-part-ii--quantitative--regulatory-overview)
- [Figures Gallery (300 DPI)](#-figures-gallery)
- [Reproducibility & Repository Structure](#-reproducibility--repository-structure)
- [Citation & References](#-citation--references)

---

## 💡 Part I — Plain-Language Guide

### 1. What problem does this paper solve?
Imagine six engineering teams simulating the **exact same FDA benchmark blood pump** under the **exact same operating conditions**. Their predicted velocity fields agree well with experiments, yet their predicted blood damage (plasma-free hemoglobin, $\mathrm{fHb}$) spans **four orders of magnitude**—from **$0.41\text{ mg/dL}$** to **$5,370.90\text{ mg/dL}$** (a **$10,054\times$** spread!). Because every team mixed different turbulence models, hemolysis equations, animal-blood constants, and meshes, nobody could tell **which modeling choice actually caused the spread**.

### 2. Our approach: Putting every error on one common "ruler"
Literature studies report uncertainty in incompatible units—some report coefficients of variation ($\mathrm{CV}$), some report percentage shifts ($\delta$), and others report Grid Convergence Index ($\mathrm{GCI}$). Just like converting USD, EUR, and JPY into one currency before comparing budgets, we convert every study onto a single **GUM base-10 logarithmic standard uncertainty** scale ($u_{\log_{10}}$, in **decades**), where $1\text{ decade} = 10\times$ and the nominal $95\%$ spread factor is $10^{2\,u_{\log_{10}}}$.

<div align="center">
  <img src="assets/uq_animation.svg" alt="Animated GUM Standard Uncertainty Hierarchy" width="96%"/>
</div>

### 3. Four plain-language takeaways
1. **The spread is almost entirely human modeling choice, not pump operating condition:** Across 35 blinded CFD predictions, **$94.0\%$** of total variance sits between laboratories and only **$2.0\%$** across operating conditions ($C_1\text{–}C_6$). Even teams sharing the same $k\text{-}\omega\text{ SST}$ turbulence model still differ by **$2.2\text{ decades}$** ($0.87\times\text{–}135.59\times$).
2. **Stop over-investing in ultra-fine meshes before locking the blood-damage model:** In a balanced $3\times 3\times 3\times 3 = 81$ rheometer factorial dataset, **hemolysis formulation ($54.0\%$)** and **empirical power-law constants ($30.2\%$)** drive **$84.2\%$** of controlled variance ($0.746\text{–}0.976\text{ dec}$)—**$35\times$ to $250\times$ larger** than global $\mathrm{NIH}$ mesh discretization ($0.021\text{ dec}$) and inlet boundary sensitivity ($0.0039\text{ dec}$).
3. **Relative normalization ($\mathrm{RIH}$) helps—but does not replace off-design testing:** Dividing each simulation by its own baseline condition ($C_5$) cancels the linear pre-factor $C$ and cuts inter-laboratory $\mathrm{CV}$ from **$210.2\%$** down to **$59.7\%\text{–}84.2\%$**, matching multi-lab physical nozzle scatter (**$54\%\text{–}85\%\text{ CV}$**). However, **5 of 8 submissions still missed the high-flow $C_6$ hemolysis rise** even after $\mathrm{RIH}$ alignment.
4. **Regulatory takeaway:** Reject uncalibrated absolute $\mathrm{fHb}$ endpoints in regulatory submissions. Scope the Context of Use ($\mathrm{COU}$) to **paired relative ranking ($\mathrm{RIH}$)** or worst-case identification, lock species-matched constants and viscous stress invariants, and strictly separate baseline calibration ($C_5$, FDA Category 2) from off-design bench validation ($C_1, C_2, C_6$, FDA Categories 3 & 6).

---

## 🔬 Part II — Quantitative & Regulatory Overview

### 1. Mathematical & Statistical Framework

#### 1.1 Logarithmic GUM Uncertainty & Variance Decomposition
For power-law blood-damage models ($\mathrm{HI} = C \cdot \tau^\alpha \cdot t^\beta$), errors combine multiplicatively. Defining $Y_{ij} = \log_{10}(\mathrm{fHb}_{ij})$ and modeling bias $\Delta Y_{ij} = \log_{10}(\mathrm{fHb}_{\mathrm{CFD},ij} / \mathrm{fHb}_{\mathrm{Exp},j})$, the GUM standard uncertainty and nominal $k=2$ expanded factor are:

$$u_{\log_{10}} = s_{\Delta Y} \quad [\text{decades}], \qquad U_{95\times} = 10^{2\,u_{\log_{10}}}$$

Cross-study heterogeneous metrics are converted onto the identical $u_{\log_{10}}$ scale via:

$$u_{\log_{10}}(\mathrm{CoV}) = \log_{10}(e)\sqrt{\ln(1 + \mathrm{CoV}^2)}, \qquad u_{\log_{10}}(\delta) = \left|\log_{10}(1 + \delta)\right|, \qquad u_{\log_{10}}(\mathrm{GCI}) = \frac{\log_{10}(1 + \mathrm{GCI})}{2}$$

*(Roache $\mathrm{GCI}$ includes a $1.25$ safety factor approximating a $95\%$ / $2\sigma$ interval and is therefore divided by $2$ to align with $1\sigma$ standard uncertainty.)*

#### 1.2 PIV Blade-Passage Monte Carlo Propagation ($N_{\mathrm{MC}} = 10{,}000$)
On the official FDA 2D PIV Quadrant-1 velocity fields ($\Delta x = \Delta y = 0.3\text{ mm}$; $6{,}297\text{–}6{,}441$ valid nodes across $C_1\text{–}C_6$), planar shear-rate quantiles $\dot{\gamma}_{c,q}$ ($100$ quantiles) and flow-scaled mean residence times $\bar{t}_c = \bar{t}_5 \cdot [Q_5 / (Q_c \cdot \xi_Q)]$ ($\bar{t}_5 = 0.20\text{ s}$) are propagated through:

$$\Phi_c = \frac{1}{100}\sum_{q=1}^{100} C \cdot \left(\mu \cdot \xi_{\mathrm{PIV},c} \cdot \dot{\gamma}_{c,q}\right)^\alpha \cdot \bar{t}_c^{\,\beta}$$

under **Regime A** (unconstrained sampling across porcine $\mathrm{HO}$, ovine $\mathrm{ZT}$, and human $\mathrm{GW}$ constants plus calibration jitter), **Regime B** (locked porcine $\mathrm{HO}$ constants: $C = 1.8\times 10^{-8}$, $\alpha = 1.991$, $\beta = 0.765$), and **Regime C** (paired $\mathrm{RIH}_{\mathrm{MC}} = \Phi(C_i)/\Phi(C_5)$ canceling $C$).

### 2. Key Quantitative Results

| Uncertainty Tier & Source | Benchmark / Scope | $u_{\log_{10}}$ (decades) | Nominal $95\%$ Factor ($10^{2u}$) | Key Finding |
| :--- | :--- | :---: | :---: | :--- |
| **Tier A:** Blind Inter-Lab Spread | Ponnaluri et al. (2023) $\mathrm{fHb}$ ($N=35$) | **1.332** | **460.4×** | $94.0\%$ inter-lab vs. $2.0\%$ condition variance |
| **Tier A:** Hemolysis Module Combined | Yu et al. (2017) 4-Way ANOVA ($N=81$) | **1.066** | **135.5×** | Formulation $54.0\%$, Constants $30.2\%$, Stress $3.6\%$ |
| **Tier A:** Inter-Lab Spread Using $\mathrm{RIH}$ | Ponnaluri et al. (2023) $\mathrm{RIH}_1$/$\mathrm{RIH}_2$ | **0.350** | **5.00×** | Mean $\mathrm{CV}$ drops $210.2\% \to 59.7\%\text{–}84.2\%$ |
| **Tier B:** Hemolysis Formulation Only | Yu et al. (2017) Models A/C/D (RMS) | **0.976** | **89.6×** | Dominant single modeling factor |
| **Tier B:** Power-Law Constants Only | Yu et al. (2017) $\mathrm{HO}$/$\mathrm{ZT}$/$\mathrm{GW}$ (RMS) | **0.746** | **31.0×** | Cross-species mixing drives $30.2\%$ variance |
| **Tier B:** Viscous Scalar Stress Only | Yu et al. (2017) $\sigma_b$/$\sigma_p$/$\sigma_{vm}$ (RMS) | **0.249** | **3.15×** | Laminar invariants; excludes RANS Reynolds $\sigma$ |
| **Tier B:** Porcine Constants + Flow | Mohammadi et al. (2022) PCE | **0.193** | **2.43×** | $\mathrm{CoV} = 43.4\%\text{–}48.4\%$ |
| **Tier B:** 5 Physical/Operational Inputs | Karimi et al. (2021) PCE | **0.169** | **2.18×** | Viscosity dominates when $(C,\alpha,\beta)$ fixed |
| **Tier B:** Viscosity, Flow & PIV Noise | This Study (Regime B, locked $\mathrm{HO}$) | **0.144** | **1.94×** | $0.137\text{–}0.153\text{ dec}$; $\mathrm{RIH}_{\mathrm{MC}}$: $0.099\text{–}0.121\text{ dec}$ |
| **Tier B:** RANS Global $\mathrm{NIH}$ Mesh $\mathrm{GCI}$ | Good & Manning (2020) ($1.9\text{M–}9.4\text{M}$) | **0.021** | **1.10×** | $\mathrm{GCI} = 10.3\%$ |
| **Tier B:** LES Mesh Resolution | Xiang et al. (2023) ($8.26\text{M–}30.9\text{M}$) | **0.0083** | **1.04×** | $\mathrm{HI}_{\text{diff}} = -1.92\%$ |
| **Tier B:** $C_5$ Inlet Boundary Condition | Xiang et al. (2023) | **0.0039** | **1.02×** | $\delta < 0.91\%$ |

### 3. Regulatory Mapping (ASME V&V 40 / VVUQ 40.1-2026 / FDA 2023)

| ASME V&V 40 Factor | FDA (2023) Evidence Category | Recommended Rigor & Regulatory Action |
| :--- | :--- | :--- |
| **Applicability:** Relevance to $\mathrm{COU}$ | Pre-evidence Framing: $\mathrm{COU}$ Definition | Scope $\mathrm{COU}$ to relative ranking ($\mathrm{RIH}$) or worst-case identification across $C_1\text{–}C_6$; reject uncalibrated absolute $\mathrm{fHb}$. |
| **Validation (Model):** Model Form | Cat. 6 (Emergent) & Cat. 7 (Plausibility) | Lock formulation, specify viscous stress invariant, exclude unvalidated RANS Reynolds stresses, and validate off-design high-flow hemolysis rise (e.g., $C_6$). |
| **Validation (Model):** Model Inputs | Cat. 8 ($\mathrm{COU}$ UQ & Input Sensitivity) | Lock species-matched $(C,\alpha,\beta)$ and propagate blood-viscosity UQ ($0.144\text{–}0.169\text{ dec}$). |
| **Validation (Comparator):** Samples & Conditions | Cat. 3 (Bench Test Validation) | Use paired same-donor, same-loop relative comparator ratios, accounting for reference-condition experimental error. |
| **Validation (Assessment):** Output Comparison | Cat. 2 (Calibration) vs. Cat. 3 (Validation) | Classify reference-condition normalization (e.g., $C_5$) strictly as Cat. 2 Calibration; evaluate agreement on independent off-design points. |
| **Verification:** Discretization & Use Error | Cat. 1 (Code) & Cat. 8 (Calc. Verification) | Verify grid convergence specifically in high-shear tip/volute regions; enforce lockfiles for units and constants. |

---

## 📊 Figures Gallery

| Figure 1 — Inter-Lab Bias & Dispersion Collapse | Figure 2 — Condition Profiles ($\mathrm{fHb}$ vs. $\mathrm{RIH}$) |
| :---: | :---: |
| <img src="results/fig1_interlab_dispersion_and_rih.png" alt="Figure 1" width="100%"/> | <img src="results/fig2_condition_profiles_fhb_vs_rih.png" alt="Figure 2" width="100%"/> |
| **Figure 3 — 4-Way ANOVA ($N=81$) & GUM Hierarchy** | **Figure 4 — Nozzle Benchmark & PIV Monte Carlo** |
| <img src="results/fig3_uq_hierarchy_and_anova.png" alt="Figure 3" width="100%"/> | <img src="results/fig4_dual_benchmark_and_piv_mc.png" alt="Figure 4" width="100%"/> |

---

## ⚙️ Reproducibility & Repository Structure

```text
.
├── README.md / README.zh-CN.md             # Bilingual documentation (EN / 中文)
├── assets/                                 # Animated SVGs & project icons
├── data/                                   # Digitized raw datasets & Bib/RIS references
│   ├── ponnaluri2023_fig11_digitized.csv   # 100 digitized FDA pump hemolysis entries
│   ├── ponnaluri2023_table3_metadata.csv   # 24 participant solver & mesh metadata
│   ├── yu2017_table3.csv                   # Balanced 3x3x3x3 (N=81) + F/G rheometry data
│   ├── bioeng2023_sensitivity_extracted.csv# Xiang et al. (2023) LES mesh & BC data
│   ├── consolidated_evidence_matrix.csv    # 8-study synthesis evidence matrix
│   └── NIWpaper_references.ris             # Complete 25-reference RIS bibliography
├── scripts/                                # Reproducible analysis, MC, & figure scripts
│   ├── analyze_uncertainty.py              # Two-way variance decomposition & confounding audit
│   ├── piv_monte_carlo_uq.py               # 10,000-sample PIV blade-passage Monte Carlo
│   ├── run_full_synthesis.py               # 4-way ANOVA, GUM hierarchy, & Figures 1–3
│   ├── generate_fig4.py                    # Dual-benchmark & PIV MC Figure 4
│   └── make_300dpi_figs.py                 # 300 DPI publication figure export
├── results/                                # Summary CSV tables & PNG figures
└── submission_Artificial_Organs/           # Final manuscript (DOCX/PDF), Title Page, Cover Letter, 300 DPI Figures
```

### Quick Reproduction

```bash
pip install numpy pandas scipy matplotlib openpyxl python-docx
python scripts/analyze_uncertainty.py
python scripts/piv_monte_carlo_uq.py
python scripts/make_300dpi_figs.py
```

*(Note: Running `piv_monte_carlo_uq.py` requires the official FDA OSEL 2D PIV Excel grids from [OSEL-DAM/CFD-and-Blood-Damage-Benchmarks](https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks) placed under `data/fda_benchmarks/`.)*

---

## 📚 Citation & References

All 25 primary literature references are archived in [`data/NIWpaper_references.ris`](data/NIWpaper_references.ris). If you use this dataset or uncertainty framework, please cite:

```bibtex
@article{Yu2026FDAPumpUQ,
  author  = {Yu, Dengtao},
  title   = {Uncertainty Decomposition of Hemolysis Predictions for Benchmark Centrifugal Blood Pump and Nozzle Experimental Comparators},
  journal = {Artificial Organs},
  year    = {2026},
  note    = {Submitted; open-source data and scripts at https://github.com/destinYU006/fda-pump-hemolysis-uq-vv40}
}
```
