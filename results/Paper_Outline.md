# Paper Outline (Draft Framework)

**Proposed Title:**  
*Uncertainty Decomposition of Interlaboratory Blood-Damage Predictions for the FDA Benchmark Centrifugal Blood Pump: Implications for ASME V&V40 and Regulatory Credibility*

**Target Venues (Ranked):**  
1. *Annals of Biomedical Engineering* (ABME — same venue as Ponnaluri et al., 2023; direct dialogue with the benchmark authors)  
2. *Journal of Biomechanical Engineering* (ASME — natural home for ASME V&V40 & UQ methodology)  
3. *ASAIO Journal* (clinical/regulatory circulatory support community)

**Article Type:** Original Research / Quantitative Meta-Analysis & Uncertainty Quantification Study (no new CFD runs required; 100% reproducible Python pipeline on public FDA OSEL benchmark data).

---

## Abstract (~250 words)
- **Background:** Regulatory acceptance of computational fluid dynamics (CFD) for blood-contacting devices (FDA CM&S guidance, ASME V&V40) requires quantifying predictive uncertainty, yet interlaboratory hemolysis predictions span orders of magnitude.
- **Methods:** Digitized and structured the FDA OSEL benchmark blood pump interlaboratory dataset (Ponnaluri et al., 2023; 24 submissions, 8 reporting hemolysis across 6 operating conditions, supplemented by controlled sensitivity literature). Applied a GUM-inspired uncertainty budget and variance-component decomposition on $\log_{10}(\text{fHb})$ and normalized relative indices ($\text{RIH}_1 = \text{fHb}/\text{fHb}_5$, $\text{RIH}_2 = \text{MIH}/\text{MIH}_5$) to separate empirical-constant scaling from flow-field/numerical modeling uncertainty.
- **Key Quantitative Results:** Interlaboratory modeling differences account for **94.0%** of total $\log_{10}(\text{fHb})$ variance (total $\text{SD} = 1.333\text{ decades}$; 95% GUM expanded factor **482×–1,146×**). Even within identical `k-ω SST` turbulence models, predictions span **2.2 decades** (`0.87×` to `135.59×` experimental mean). Normalization to $\text{RIH}_1$/$\text{RIH}_2$ collapses mean interlaboratory CV from **210.2%** to **63.3%–84.2%** and median absolute log-error from **1.127** to **0.163–0.217 decades**.
- **Conclusions:** Empirical power-law calibration and scalar-stress definitions dominate absolute hemolysis uncertainty; regulatory submissions should anchor credibility on comparator-based relative validation (`RIH`) paired with targeted turbulence/transient V&V40 checks.

---

## 1. Introduction
- **1.1 Regulatory Context:** Rise of Computational Modeling and Simulation (CM&S) in cardiovascular device premarket submissions; FDA 2023 CM&S Credibility Guidance and ASME V&V40-2018 risk-informed framework.
- **1.2 The Hemolysis Credibility Gap:** While bulk hydraulics (pressure head) and planar velocity fields (PIV) are increasingly well-predicted, interlaboratory blood-damage (hemolysis) predictions exhibit multi-order-of-magnitude scatter (Malinauskas et al., 2017; Ponnaluri et al., 2023).
- **1.3 Methodological Bridge (Aerospace/Turbomachinery UQ → Biomedical CM&S):** In high-speed rotating machinery (e.g., gas turbines), GUM-inspired uncertainty budgets and variance-based decomposition are standard for separating epistemic model-form uncertainty from numerical and input uncertainties. Applying this formal UQ lens to the FDA benchmark blood pump resolves *which* modeling choices actually drive dispersion.
- **1.4 Research Objectives:**  
  1. Construct a structured, reproducible uncertainty budget for the FDA benchmark blood pump hemolysis predictions.  
  2. Quantify the confounding limitations of open round-robin data and separate empirical-constant scaling ($C, \alpha, \beta$ + scalar stress) from flow-field/numerical uncertainty via the $\text{fHb}$ vs. $\text{RIH}$ contrast.  
  3. Translate the variance-component hierarchy into actionable V&V40 credibility requirements for FDA regulatory submissions.

---

## 2. Data Sources and Methods
- **2.1 Benchmark Dataset & Provenance:**
  - FDA OSEL `CFD-and-Blood-Damage-Benchmarks` repository (`RST26CV02.01`) and Ponnaluri et al. (2023) Table 3 (24 submissions) + Figure 11 (8 hemolysis submissions across 6 operating conditions C1–C6: 2.5–7.0 L/min, 2500–3500 rpm).
  - Calibration-verified pixel digitization (`< 1%` error checked against Condition 5 normalization $\text{RIH} \equiv 1.000$).
  - *(Optional Phase 2 Expansion)* Controlled sensitivity studies (2018–2025) on the FDA blood pump (and FDA nozzle as a shear-only comparator) to break round-robin confounding.
- **2.2 GUM-Inspired Uncertainty Budget Formulation:**
  - Log-scale transformation $Y = \log_{10}(\text{fHb})$ and modeling bias $\Delta Y = \log_{10}(\text{fHb}_{\text{CFD}} / \text{fHb}_{\text{Exp}})$ to handle multiplicative power-law error propagation.
  - Standard interlaboratory uncertainty $u_{\text{interlab}} = s_{\log_{10}}$ and 95% expanded uncertainty factor $U_{95} = 10^{k \cdot u}$ ($k = 2$).
- **2.3 Variance-Component Decomposition & Confounding Audit:**
  - Total Sum of Squares decomposition: Operating Condition ($\text{C1–C6}$) vs. Inter-Laboratory Modeling Choice vs. Condition × Lab Interaction.
  - One-way marginal $R^2$ across `turbulence_model`, `hemolysis_model`, `time_integration`, and `log10(mesh_cells)`—explicitly auditing non-orthogonal confounding (single-lab model levels) via within-class stratification (`k-ω SST` subgroup: `P1`, `P11`, `P3s`).
- **2.4 Natural Filter: Absolute ($\text{fHb}$) vs. Relative ($\text{RIH}_1, \text{RIH}_2$) Contrast:**
  - Mathematical proof/rationale showing how normalizing to Condition 5 cancels the linear pre-factor $C$ and proportional scalar-stress scaling, isolating flow-field, exponent $(\alpha, \beta)$, transient, and exposure-time uncertainties.

---

## 3. Results
- **3.1 Interlaboratory Dispersion of Absolute Hemolysis ($\text{fHb}$)**
  - Summary table by operating condition C1–C6 (`fhb_interlab_dispersion_by_condition.csv`): geometric mean, min–max ratio (`3,699×–10,054×`), $s_{\log_{10}}$ (`1.34–1.53 decades`), and 95% GUM factor (`482×–1,146×`).
  - Variance partition: **94.0%** inter-lab vs. **2.0%** operating condition vs. **3.9%** interaction.
- **3.2 Confounding Audit & Within-Turbulence-Model Spread**
  - Naive marginal $R^2$ (`70.5%` turbulence, `20.0%` hemolysis class, `10.0%` mesh, `2.2%` steady/transient) vs. reality inside `k-ω SST`: `P1` (`0.87×`), `P11` (`10.31×`), `P3s` (`135.59×`) ($\text{SD} = 0.974\text{ decades}$).
  - Demonstration that turbulence model selection alone cannot explain the >2-decade spread; unreported empirical power-law constants and scalar-stress definitions dominate.
- **3.3 Dispersion Collapse via Relative Normalization ($\text{RIH}_1$ & $\text{RIH}_2$)**
  - Mean inter-lab CV drops from **210.2%** (`fHb`) to **63.3%** (`RIH1`) and **84.2%** (`RIH2`); median $|\log_{10}(\text{CFD/Exp})|$ drops from **1.127** to **0.217** and **0.163 decades**.
  - Figure: Two-panel decomposition chart (`fda_pump_uncertainty_decomposition.png`) + condition-by-condition parity/boxplots.

---

## 4. Discussion
- **4.1 Mapping to ASME V&V40 Credibility Factors:**
  - Translating the decomposed components into V&V40 categories: *Model Form* (power-law vs. strain-based; scalar stress tensor invariant), *Model Inputs* (empirical constants $C, \alpha, \beta$ calibrated to animal vs. human blood), and *Numerical/Discretization* (RANS vs. scale-resolving, MRF vs. sliding mesh, near-wall $y^+$).
- **4.2 Regulatory Recommendations for FDA CM&S Submissions:**
  1. **Do not rely on uncalibrated absolute $\text{fHb}$ as a standalone pass/fail safety endpoint.**
  2. **Require locked, transparent reporting of $(C, \alpha, \beta)$ and scalar-stress tensor definitions** (an omission in the original round-robin metadata that masked the dominant variance source).
  3. **Adopt comparator-based relative validation ($\text{RIH}$ / $\Delta\text{MIH}$ against a predicate device)** where pre-factor $C$ cancels, focusing V&V40 rigor on turbulence and transient exposure-time sensitivity across off-design operating points (e.g., Condition 4).
- **4.3 Limitations & Future Work:**
  - Sample size ($N=35$ absolute observations across 6 labs) and non-orthogonal design of the blind study; need for controlled multi-factorial CFD benchmarks (or meta-analytic pooling of 2018–2025 sensitivity studies).

---

## 5. Conclusions
- Concise 1-paragraph synthesis of the quantitative hierarchy and regulatory takeaway.

---

## Planned Figures & Tables
- **Table 1:** Metadata of the 8 hemolysis-reporting FDA blood pump submissions (extracted from Ponnaluri et al., 2023 Table 3).
- **Table 2:** Condition-by-condition GUM uncertainty budget for $\log_{10}(\text{fHb})$ (`C1–C6`).
- **Table 3:** Variance decomposition & $\text{fHb}$ vs. $\text{RIH}_1$/$\text{RIH}_2$ dispersion comparison.
- **Figure 1:** Interlaboratory bias across modeling choices (highlighting `k-ω SST` >2-decade internal spread) + CV collapse from `fHb` to `RIH1`/`RIH2` (already generated).
- **Figure 2:** Operating-condition profiles (C1–C6) comparing absolute $\text{fHb}$ vs. $\text{RIH}_1/\text{RIH}_2$ against experimental $\pm 1\text{ SD}$ bands.
- **Figure 3:** ASME V&V40 Regulatory Decision Flowchart / Credibility Mapping Diagram.
