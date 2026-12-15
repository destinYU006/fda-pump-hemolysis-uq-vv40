# Uncertainty Decomposition of Hemolysis Predictions for the FDA Benchmark Blood Pump and Nozzle Models Under ASME V&V40

**Target Venues:** *Annals of Biomedical Engineering* / *Journal of Biomechanical Engineering* / *ASAIO Journal*  
**Study Type:** Full-Length Research Article (Dual-Benchmark UQ Synthesis and Independent PIV Monte Carlo Validation)  

---

## Abstract

Computational fluid dynamics (CFD) is used to evaluate blood-contacting medical devices under the U.S. Food and Drug Administration (FDA) Computational Modeling and Simulation (CM&S) guidance and the ASME V&V40-2018 risk-informed credibility framework. However, interlaboratory hemolysis predictions for the standardized FDA benchmark centrifugal blood pump span multiple orders of magnitude, which limits regulatory acceptance. Applying a Guide to the Expression of Uncertainty in Measurement (GUM)-inspired logarithmic uncertainty budget and variance-component decomposition, we combine two lines of evidence. First, we synthesize eight peer-reviewed benchmarks: the FDA blinded blood pump round-robin (Ponnaluri et al., 2023), the FDA benchmark nozzle interlaboratory study (Herbertson et al., 2015), controlled factorial hemolysis modeling (Yu et al., 2017; $N = 81$), polynomial-chaos stochastic CFD studies (Karimi et al., 2021; Mohammadi et al., 2022), and mesh, boundary-condition, and V&V40 benchmarks (Good & Manning, 2020; Wu et al., 2023; Morrison et al., 2019). Second, we run an independent 10,000-sample Monte Carlo uncertainty propagation directly on the official FDA experimental Particle Image Velocimetry (PIV) blade-passage velocity fields ($6,297\text{–}6,441$ nodes per operating condition C1–C6).

On the logarithmic scale ($Y = \log_{10}\mathrm{fHb}$), unconstrained interlaboratory modeling differences account for 94.0% of total variance in the FDA blinded pump study (status-quo observational upper bound $\text{SD} = 1.333\text{ decades}$; condition-level 95% GUM expanded factor $482\times\text{–}1,146\times$), whereas operating condition accounts for 2.0%. Naive single-factor regression ($R^2 = 70.5\%$ for turbulence model) suffers from non-orthogonal confounding: even among participants using the identical $k\text{-}\omega$ SST turbulence model (`P1`, `P11`, `P3s`), absolute predictions span 2.2 decades ($0.87\times$ to $135.59\times$ experimental mean; within-class $\text{SD} = 0.974\text{ decades}$). Normalizing predictions to relative hemolysis indices ($\mathrm{RIH}_1 = \mathrm{fHb}/\mathrm{fHb}_5$, $\mathrm{RIH}_2 = \mathrm{MIH}/\mathrm{MIH}_5$) cancels the empirical pre-factor $C$. This normalization lowers mean interlaboratory CV from 210.2% to 63.3%–84.2%, bringing CFD scatter into the same order as *in vitro* experimental interlaboratory variability observed in the FDA nozzle (54%–85% CV, which drops to 18.6% CV under relative ratio). Our 10,000-sample PIV Monte Carlo simulation shows that unconstrained constant selection yields $u_{\log_{10}} = 0.650\text{–}0.738\text{ decades}$ ($20\times\text{–}30\times$), whereas locking porcine constants ($0.137\text{–}0.153\text{ decades}$) or normalizing to $\mathrm{RIH}$ ($0.099\text{–}0.121\text{ decades}$) reduces uncertainty by 5–6×. These findings suggest that regulatory submissions under ASME V&V40 should avoid uncalibrated absolute $\mathrm{fHb}$ endpoints and rely on locked-parameter, comparator-based relative validation ($\mathrm{RIH}$) paired with targeted turbulence and transient exposure-time verification.

**Keywords:** FDA benchmark blood pump, hemolysis, uncertainty quantification, GUM, variance decomposition, ASME V&V40, computational fluid dynamics

---

## 1. Introduction

Computational modeling and simulation (CM&S) is increasingly used in the preclinical safety evaluation of mechanical circulatory support devices, including ventricular assist devices (VADs) and extracorporeal centrifugal blood pumps (Morrison et al., 2018; 2019). Under the U.S. Food and Drug Administration (FDA) Center for Devices and Radiological Health (CDRH) CM&S guidance and the ASME V&V40-2018 standard, modelers must quantify predictive uncertainty commensurate with the clinical risk of the Context of Use (COU) (Morrison et al., 2019).

To provide an open validation reference, the FDA Office of Science and Engineering Laboratories (OSEL) established a standardized benchmark centrifugal blood pump with experimental pressure head, particle image velocimetry (PIV) velocity fields, and *in vitro* porcine-blood hemolysis measurements across six operating conditions (Malinauskas et al., 2017; Hariharan et al., 2018; Ponnaluri et al., 2023). In the blinded interlaboratory CFD study (24 submissions from 23 groups), most participants predicted bulk hydraulic pressure head within two experimental standard deviations. In contrast, quantitative hemolysis predictions, reported by 8 of 24 submissions, diverged by three to four orders of magnitude (Ponnaluri et al., 2023). Because participants freely combined solvers, turbulence models, meshes, time-integration schemes, and unreported hemolysis constants, the round-robin study itself noted that it was *"unable to rigorously quantify the influence of different modeling approaches and options"* (Ponnaluri et al., 2023, p. 267).

In rotating machinery and aerospace CFD, multi-source uncertainty budgets and variance-based decomposition are well established for separating model-form uncertainty from numerical discretization and boundary-condition errors. Adapting this paradigm through a Guide to the Expression of Uncertainty in Measurement (GUM)-inspired logarithmic framework to cardiovascular CM&S (specifically to the FDA benchmark blood pump and nozzle) allows us to address three open questions:
1. What fraction of total interlaboratory blood-damage dispersion arises from modeling choices versus pump operating conditions?
2. To what extent does non-orthogonal confounding in observational round-robin data obscure the attribution of variance to turbulence models versus hemolysis formulations, empirical power-law constants, and scalar stress definitions?
3. What is the resulting quantitative hierarchy across all modeling, physical, and numerical uncertainty sources, how effectively do constant-locking and relative normalization ($\mathrm{RIH}$) collapse this spread when benchmarked against multi-laboratory experimental variability and PIV-based Monte Carlo propagation, and what concrete credibility rules does this imply for ASME V&V40 submissions?

---

## 2. Data Sources and Methods

### 2.1 Multi-Study Evidence Base

We synthesized quantitative data from eight peer-reviewed studies spanning the FDA benchmark centrifugal blood pump, the FDA benchmark nozzle, and controlled hemolysis model evaluations (Table 1):

1. **Ponnaluri et al. (2023)** (*Annals of Biomedical Engineering*, DOI: `10.1007/s10439-022-03105-w`): Blinded interlaboratory CFD study (24 submissions; 8 reporting hemolysis across 6 operating conditions C1–C6: 2.5–7.0 L/min at 2500–3500 rpm). Submission metadata were extracted verbatim from Table 3, and Figure 11 bar heights (`fHb` in mg/dL, $\mathrm{RIH}_1 = \mathrm{fHb}/\mathrm{fHb}_5$, and $\mathrm{RIH}_2 = \mathrm{MIH}/\mathrm{MIH}_5$) were digitized from the lossless embedded figure (`965 × 1590 px`). Internal calibration against the Condition 5 normalization identity ($\mathrm{RIH}_1 \equiv 1.000$, $\mathrm{RIH}_2 \equiv 1.000$) kept digitization error within `< 1%` (`0.991–1.007` across all bars), yielding $N = 100$ digitized observations ($35$ valid CFD `fHb` points across 6 labs, $14$ `RIH1`, $25$ `RIH2`, plus experimental means).
2. **Yu et al. (2017)** (*Artificial Organs*, DOI: `10.1111/aor.12871`): Controlled evaluation of hemolysis model formulations (`A`, `C`, `D`, `F`, `G`), empirical power-law parameter sets (`HO`: Heuser–Opitz; `ZT`: Zhang et al.; `GW`: Giersiepen et al.), and scalar shear stress definitions ($\sigma_b$, $\sigma_p$, $\sigma_{vm}$) across three shear rates ($250, 600, 1000\text{ s}^{-1}$). Models `A`, `C`, and `D` form a balanced, orthogonal $3 \times 3 \times 3$ factorial matrix ($N = 81$ predictions, Table 3).
3. **Mohammadi et al. (2022)** (*Applied Mathematical Modelling*, DOI: `10.1016/j.apm.2022.05.016`): Non-intrusive polynomial chaos expansion (PCE) and Sobol' global sensitivity analysis on the FDA blood pump with 12 random inputs (geometry, operating conditions, blood properties, and power-law parameters $C, \alpha, \beta$).
4. **Karimi et al. (2021)** (*Biomechanics and Modeling in Mechanobiology*, DOI: `10.1007/s10237-021-01482-0`): Stochastic PCE simulation of the FDA blood pump fixing power-law constants while varying five physical and operational inputs (viscosity $\eta$, density $\rho$, mass flow $\dot{m}$, speed $\Omega$, turbulence intensity $\mathrm{TI}$).
5. **Good & Manning (2020)** (*Artificial Organs*, DOI: `10.1111/aor.13643`): Transient sliding-mesh OpenFOAM ($k\text{-}\omega$ SST) validation on the FDA blood pump across Conditions 1, 4, and 5, reporting Roache Grid Convergence Index (GCI) for `NIH` ($1.9\text{M}$–$9.4\text{M}$ cells) and Newtonian vs. viscoelastic rheology.
6. **Wu et al. (2023)** (*Bioengineering*, DOI: `10.3390/bioengineering10020274`): Large-eddy simulation (LES) sensitivity study on the FDA blood pump (Condition 5: 6 L/min, 3500 rpm), isolating mesh resolution ($8.26\text{M}$–$30.90\text{M}$ cells) and inlet boundary conditions (28D vs. 3D inlet length; experimental velocity profile vs. uniform mass flow).
7. **Morrison et al. (2019)** (*ASAIO Journal*, DOI: `10.1097/mat.0000000000000996`): Official FDA ASME V&V40-2018 risk-informed credibility case study on the centrifugal blood pump.
8. **Herbertson et al. (2015)** (*Artificial Organs*, DOI: `10.1111/aor.12368`): Three-laboratory *in vitro* hemolysis benchmark on the FDA nozzle ($n = 26\text{–}36$ repeats per condition), quantifying experimental repeatability (`18% CV`), intralaboratory variability (`47%–94% CV`), interlaboratory variability (`54%–85% CV`), relative condition ratio (`4.24 ± 0.79`, `18.6% CV`), and porcine blood viscosity SD (`4.06 ± 0.58 cP`).

**Table 1.** Summary of the multi-study evidence base synthesized in this work.

| Study | Geometry / Benchmark | Design & Scope | Primary Uncertainty Factor(s) | Key Metrics Extracted |
| :--- | :--- | :--- | :--- | :--- |
| Ponnaluri et al. (2023) | FDA Blood Pump | Blinded round-robin (24 labs; 8 hemolysis, C1–C6) | All-factor inter-lab spread; `RIH` normalization | `fHb`, `RIH1`, `RIH2` ($N=100$ digitized) |
| Herbertson et al. (2015) | FDA Nozzle | 3-lab *in vitro* loops ($n=26\text{–}36$ repeats) | Experimental inter-lab, repeat, and relative ratio | `MIH` CV (`54–85%`), ratio (`18.6%`), repeat (`18%`) |
| Yu et al. (2017) | Rheometer / Cannula | Balanced $3\times 3\times 3$ factorial ($N=81$) | Formulation (`A/C/D`), constants (`HO/ZT/GW`), stress | $\Delta\mathrm{Hb}/\mathrm{Hb}$ across 250–1000 $\text{s}^{-1}$ |
| Mohammadi et al. (2022) | FDA Blood Pump | Stochastic PCE + Sobol' (12 inputs, C1–C3) | Single-species constants + physical/geometric inputs | `MIH` CoV (`43.4–48.4%`), Sobol' ($\alpha, C, \beta, \eta$) |
| Karimi et al. (2021) | FDA Blood Pump | Stochastic PCE + Sobol' (5 inputs, C1–C3) | Viscosity $\eta$, $\rho$, $\dot{m}$, $\Omega$, $\mathrm{TI}$ (fixed constants) | `RHI` CoV (`~40%`), viscosity dominance |
| Good & Manning (2020) | FDA Blood Pump | OpenFOAM sliding mesh ($1.9\text{M}$–$9.4\text{M}$, C1/C4/C5) | Mesh discretization GCI & blood rheology | `NIH` GCI (`10.3%`), viscoelastic WSS (`+16%` C1) |
| Wu et al. (2023) | FDA Blood Pump | LES ($8.26\text{M}$–$30.9\text{M}$, C5) | Mesh resolution & inlet boundary conditions | `HI_diff` (`-1.92%` mesh; `-0.19` to `-0.91%` BC) |
| Morrison et al. (2019) | FDA Blood Pump | Official FDA ASME V&V40 case study | Credibility factors (`COU1` vs. `COU2`) | Relative hemolysis `RH` & exp. unc. (`±0.4`) |

### 2.2 GUM-Inspired Logarithmic Uncertainty Budget

Because power-law hemolysis models ($\mathrm{IH} = C\tau^\alpha t^\beta$) propagate errors multiplicatively and span several orders of magnitude, all absolute predictions were transformed to base-10 logarithmic space:
$$Y_{ij} = \log_{10}(\mathrm{fHb}_{ij}), \qquad \Delta Y_{ij} = \log_{10}\!\left(\frac{\mathrm{fHb}_{\mathrm{CFD},ij}}{\mathrm{fHb}_{\mathrm{Exp},j}}\right)$$
Following a GUM-inspired budget formulation for epistemic interlaboratory dispersion, the standard uncertainty at each condition is $u_{\log_{10}} = s_{\Delta Y}$, and the 95% expanded uncertainty ($k = 2$) corresponds to a multiplicative factor $U_{95,\times} = 10^{2\,u_{\log_{10}}}$. For literature studies reporting relative coefficients of variation ($\mathrm{CoV} = \sigma/\mu$) or percentage shifts ($\delta$), equivalent logarithmic standard uncertainties were mapped via the exact log-normal relation $u_{\log_{10}} = \log_{10}(e)\sqrt{\ln(1 + \mathrm{CoV}^2)}$ (or $|\log_{10}(1 + \delta)|$ for bounded deterministic shifts).

### 2.3 Variance-Component Decomposition and Confounding Audit

For the Ponnaluri et al. (2023) dataset, total sum of squares $\mathrm{SS}_{\mathrm{total}}$ of $Y_{ij}$ was partitioned into operating condition ($\mathrm{C1\text{–}C6}$), interlaboratory participant effect, and condition $\times$ participant interaction. One-way marginal $R^2$ values were computed on $\Delta Y_{ij}$ for `turbulence_model`, `hemolysis_model`, `time_integration`, and $\log_{10}(\mathrm{cells})$. Because single-participant model levels (`Realizable k-ε` in `P2`, `Spalart-Allmaras` in `P4`, `Unknown` in `P23`) confound one-way $R^2$, we stratified within the three participants sharing $k\text{-}\omega$ SST (`P1`, `P11`, `P3s`). We also contrasted absolute `fHb` against normalized $\mathrm{RIH}_1$ and $\mathrm{RIH}_2$, where the linear pre-factor $C$ cancels identically. Finally, an unconfounded 3-way ANOVA was executed on the balanced $3\times 3\times 3$ factorial subset ($N=81$) of Yu et al. (2017), computing pure *ceteris paribus* single-factor standard uncertainties as the root-mean-square within-cell SD across fixed combinations of the remaining factors.

### 2.4 Independent 10,000-Sample PIV Monte Carlo Uncertainty Propagation

To test the uncertainty hierarchy on experimental flow fields without relying solely on published summary statistics, we extracted the official 2D PIV blade-passage (Quadrant 1) `Mean` and `Stdev` velocity magnitude grids ($\Delta x = \Delta y = 0.3\text{ mm}$, $6,297\text{–}6,441$ valid fluid nodes per condition across $\mathrm{C1\text{–}C6}$) from the FDA OSEL repository. Local spatial velocity gradient magnitudes $|\nabla |U||$ were computed via central differences to represent blade-passage shear rates (mean $345.1\text{–}543.1\text{ s}^{-1}$; 95th percentile $751.3\text{–}1,242.5\text{ s}^{-1}$). We propagated $N_{\mathrm{MC}} = 10,000$ Monte Carlo samples through the spatially integrated power-law source rate $\Phi = \frac{1}{N}\sum C(\mu\dot{\gamma}_k)^\alpha \bar{t}^\beta$ under three regimes: (A) unconstrained literature constants (`HO`, `ZT`, `GW`) plus porcine viscosity $\mu \sim \mathcal{N}(4.06, 0.58^2)\text{ cP}$, flow jitter (`4% CV`), and PIV velocity noise (`5.4%–9.4%` median relative SD); (B) locked porcine constants (`HO`) with identical physical and PIV noise; and (C) relative normalization $\mathrm{RIH}_{\mathrm{MC}} = \Phi(C_i)/\Phi(C_5)$ under Regime A.

---

## 3. Results

### 3.1 Interlaboratory Dispersion of Absolute Hemolysis

Six valid `fHb`-reporting submissions in Ponnaluri et al. (2023) ($N = 35$ observations) yield predictions spanning 3,699× to 10,054× within identical operating conditions (Table 2). Of the 24 total submissions, 16 did not report hemolysis, and two (`P5` and `P14`) were omitted from Fig. 11a by Ponnaluri et al. due to suspected `fHb` reporting errors, though retained in `RIH2`. Condition-level logarithmic standard deviations range from $1.341$ to $1.530\text{ decades}$, giving 95% GUM expanded uncertainty factors of 481.6× to 1,146.3×. Total variance partitioning of $\log_{10}(\mathrm{fHb})$ ($\mathrm{SS}_{\mathrm{total}} = 60.387$, total $\text{SD} = 1.333\text{ decades}$) attributes 94.0% of total variance to interlaboratory modeling differences, 2.0% to operating condition ($\mathrm{C1\text{–}C6}$), and 3.9% to condition $\times$ lab interaction.

**Table 2.** Condition-by-condition GUM logarithmic uncertainty budget for absolute `fHb` predictions in Ponnaluri et al. (2023).

| Condition | $N_{\text{labs}}$ | Exp $\mathrm{fHb}$ (mg/dL) | CFD Geom. Mean (mg/dL) | CFD Range (mg/dL) | Max/Min Ratio | $u_{\log_{10}}$ (decades) | GUM 95% Factor ($10^{2u}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| C1 (2.5 L/min, 2500 rpm) | 5 | 16.53 | 13.83 | 0.87–3213.97 | 3,698.9× | 1.446 | 779.4× |
| C2 (2.5 L/min, 3500 rpm) | 6 | 22.86 | 39.08 | 1.27–4692.04 | 3,698.9× | 1.341 | 481.6× |
| C3 (4.5 L/min, 3500 rpm) | 6 | 36.20 | 50.06 | 1.30–4952.63 | 3,800.3× | 1.348 | 496.4× |
| C4 (6.0 L/min, 2500 rpm) | 6 | 33.38 | 27.88 | 0.41–4098.98 | 10,054.2× | 1.456 | 815.4× |
| C5 (6.0 L/min, 3500 rpm) | 6 | 29.96 | 41.44 | 0.87–5227.69 | 6,016.5× | 1.443 | 770.3× |
| C6 (7.0 L/min, 3500 rpm) | 6 | 101.09 | 51.67 | 0.74–5370.90 | 7,269.5× | 1.530 | 1,146.3× |

### 3.2 Confounding Audit and Dispersion Collapse via Relative Normalization

One-way marginal regression on modeling bias $\Delta Y_{ij}$ yields $R^2 = 70.5\%$ for `turbulence_model`, $20.0\%$ for `hemolysis_model`, $10.0\%$ for $\log_{10}(\mathrm{cells})$, and $2.2\%$ for `time_integration`. Stratification indicates that the high $R^2$ for turbulence model reflects single-lab confounding. Within the three participants that all used $k\text{-}\omega$ SST, mean bias still spans 2.2 decades ($\text{SD} = 0.974\text{ decades}$, $88.9\times$ GUM 95% factor; Figure 1a):
- `P1` ($k\text{-}\omega$ SST, Lagrangian PL, Steady, 2.2M): $-0.063\text{ decades}$ ($0.87\times$)
- `P11` ($k\text{-}\omega$ SST, Lagrangian PL, Transient, 19.1M): $+1.013\text{ decades}$ ($10.31\times$)
- `P3s` ($k\text{-}\omega$ SST, Eulerian PL, Steady, 18.5M): $+2.132\text{ decades}$ ($135.59\times$)

Even `P1` and `P11`, which share both $k\text{-}\omega$ SST and Lagrangian power-law formulation, differ by 11.8×, pointing to unreported empirical constants $(C, \alpha, \beta)$ and scalar-stress definitions.

Normalizing predictions to Condition 5 ($\mathrm{RIH}_1$ and $\mathrm{RIH}_2$) eliminates the pre-factor $C$ and proportional scalar-stress scaling. Mean interlaboratory CV across C1–C4 and C6 drops from 210.2% (`fHb`, $N=29$) to 63.3% (`RIH1`, $N=14$) and 84.2% (`RIH2`, $N=25$). Median $|\log_{10}(\mathrm{CFD/Exp})|$ drops by 5–7× from 1.127 decades (`fHb`) to 0.217 (`RIH1`) and 0.163 decades (`RIH2`) (Figures 1b and 2).

Disaggregating these results by operating condition (Figure 2) highlights two behaviors that summary CVs obscure. First, in absolute `fHb` space (Figure 2a), several participant curves (`P11`, `P1`, `P23`) track roughly parallel to the experimental profile across C1–C6, which is consistent with a vertical multiplicative offset from empirical constant selection rather than a failure to capture qualitative operating trends. Second, even after aligning all predictions at C5 (`RIH = 1.0`, Figures 2b–c), divergence persists at off-design operating points: (i) individual models show sharp localized spikes at low-flow or low-speed conditions (`P23 = 3.43` vs. Exp `0.68` at C2; `P2 = 4.84` vs. Exp `1.63` at C2; `P5 = 6.69` at C1 and `4.49` at C4), and (ii) at the highest-flow condition C6 (7.0 L/min, 3500 rpm), where experimental hemolysis rises to `3.69` (`RIH1`) and `3.09` (`RIH2`), five of eight submissions (`P23 = 0.79`, `P2 = 0.78`, `P3s = 0.94`, `P4 = 0.68`, `P14 = 0.88`) remain below `1.0`. While `RIH` normalization resolves the multi-order-of-magnitude scaling error, it does not guarantee trend fidelity across off-design flow regimes where turbulence, separation, and residence-time exponents ($\alpha, \beta$) interact.

![Figure 1](C:/Users/destin-mini/.t3/projects/niw/results/fig1_interlab_dispersion_and_rih.png)
*Figure 1. (a) Mean ± SD logarithmic bias across the six valid `fHb`-reporting submissions, showing a 2.2-decade spread even within the identical $k\text{-}\omega$ SST turbulence model (`P1`, `P11`, `P3s`). (b) Mean interlaboratory CV collapse from absolute `fHb` (`210.2%`) to `RIH1` (`63.3%`) and `RIH2` (`84.2%`) across C1–C4 and C6.*

![Figure 2](C:/Users/destin-mini/.t3/projects/niw/results/fig2_condition_profiles_fhb_vs_rih.png)
*Figure 2. Condition-by-condition profiles (C1–C6) comparing experimental measurements against all eight hemolysis-reporting CFD submissions for (a) absolute `fHb`, (b) `RIH1`, and (c) `RIH2`.*

### 3.3 Orthogonal Factorial Decomposition and Cross-Study GUM Hierarchy

To break round-robin confounding, 3-way ANOVA on the balanced $3\times 3\times 3$ factorial matrix from Yu et al. (2017) ($N = 81$, total $\text{SD} = 1.066\text{ decades}$, $135.5\times$ 95% factor) attributes 54.0% of variance to hemolysis formulation (`A` vs. `C` vs. `D`), 30.2% to empirical power-law constants (`HO` vs. `ZT` vs. `GW`), 3.6% to scalar stress definition ($\sigma_b$ vs. $\sigma_p$ vs. $\sigma_{vm}$), 9.2% to shear-rate regime, and 3.0% to interactions and residual (Figure 3a). Formulation and empirical constants together explain 84.2% of controlled variance on an identical flow field.

Synthesizing all studies into a Two-Tier GUM standard uncertainty hierarchy (Figure 3b) separates composite multi-factor benchmarks (Tier A) from pure *ceteris paribus* single-factor sensitivities where all other variables are held constant (Tier B):

- **Tier A (Multi-Factor Observational Benchmarks):** Unconstrained all-factor blind spread reaches $u_{\log_{10}} = 1.332\text{ dec}$ ($460.4\times$, `Ponnaluri 2023 fHb`), the combined hemolysis module (`Yu 2017`) spans $1.066\text{ dec}$ ($135.5\times$), and canceling only the linear pre-factor $C$ via `RIH` lowers the multi-factor residual to $0.350\text{ dec}$ ($5.00\times$).
- **Tier B (Single-Factor Controlled Sensitivities, All Else Fixed):** Isolating individual factors yields a monotonic hierarchy: (1) hemolysis formulation alone (`A/C/D`, `Yu 2017`): $0.976\text{ dec}$ ($89.6\times$); (2) cross-species power-law constants alone (`HO/ZT/GW`, `Yu 2017`): $0.746\text{ dec}$ ($31.0\times$); (3) scalar stress definition alone ($\sigma_b/\sigma_p/\sigma_{vm}$, `Yu 2017`): $0.249\text{ dec}$ ($3.15\times$); (4) physical and operational inputs (`Karimi 2021` PCE: $0.169\text{ dec}$, $2.18\times$; our PIV Monte Carlo Regime B: $0.144\text{ dec}$, $1.94\times$); and (5) numerical discretization and boundary conditions: RANS mesh `GCI = 10.3%` (`Good & Manning 2020`: $0.021\text{ dec}$, $1.10\times$), LES mesh refinement (`Wu 2023`: $0.0083\text{ dec}$, $1.04\times$), and inlet boundary conditions (`Wu 2023`: $0.0039\text{ dec}$, $1.02\times$). Within a single porcine-blood calibration distribution, `Mohammadi et al. (2022)` report $\mathrm{MIH}$ CoV of $43.4\%\text{–}48.4\%$ ($0.193\text{ dec}$, $2.43\times$), with Sobol' indices on `RHI` dominated by $\alpha = 0.49$, $C = 0.45$, and $\beta = 0.09$ versus blood viscosity $\eta = 0.018$.

![Figure 3](C:/Users/destin-mini/.t3/projects/niw/results/fig3_uq_hierarchy_and_anova.png)
*Figure 3. (a) Exact 3-way ANOVA variance decomposition on the balanced $3\times 3\times 3$ factorial matrix from Yu et al. (2017) ($N=81$). (b) Two-tier cross-study GUM standard uncertainty hierarchy separating multi-factor benchmarks (Tier A) from pure single-factor sensitivities where all else is held constant (Tier B).*

### 3.4 Dual-Benchmark Comparison and Independent PIV Monte Carlo Validation

Because the FDA blood pump *in vitro* hemolysis tests were conducted at a single laboratory (Malinauskas et al., 2017), the three-laboratory FDA nozzle *in vitro* benchmark (Herbertson et al., 2015) provides the reference scale for interlaboratory experimental variability (Figure 4a). In physical nozzle loops, absolute interlaboratory `MIH` varies by 54%–85% CV (midpoint `69.5%`), whereas normalizing `6 L/min` against `5 L/min` (`4.24 ± 0.79`) lowers experimental CV to 18.6%, matching same-day experimental repeatability (18.0% CV, $n=14$). Relative normalization removes inter-donor blood-fragility and loop baseline biases in physical testing as well. In blood pump CFD, unconstrained absolute `fHb` scatter (210.2% CV, range `178%–221%`) exceeds physical interlaboratory scatter by ~3× and cannot be meaningfully validated. Normalizing to `RIH1`/`RIH2` (63.3% CV [`25%–108%`] and 84.2% CV [`17%–128%`]) brings CFD dispersion into the same order as absolute experimental scatter (`54%–85%`), yet remains 3–4× larger than relative experimental scatter (18.6%). Canceling $C$ alone is therefore insufficient; residual exponent ($\alpha, \beta$), turbulence, and exposure-time uncertainties still require control under V&V40.

Our 10,000-sample Monte Carlo simulation on the FDA PIV blade-passage fields supports this mechanism from first principles (Table 3, Figure 4b). Under unconstrained constant selection (Regime A), standard uncertainty reaches $u_{\log_{10}} = 0.650\text{–}0.738\text{ decades}$ (95% GUM factor $20.0\times\text{–}30.0\times$). Locking porcine constants (Regime B) reduces $u_{\log_{10}}$ by ~5× to $0.137\text{–}0.153\text{ decades}$ ($1.88\times\text{–}2.03\times$), closely matching the PCE stochastic bound of Karimi et al. (2021) ($0.169\text{ decades}$). Even when constants remain unconstrained, normalizing to $\mathrm{RIH}_{\mathrm{MC}}$ (Regime C) reduces $u_{\log_{10}}$ to $0.099\text{–}0.121\text{ decades}$ across $\mathrm{C1\text{–}C4}$ and $\mathrm{C6}$.

**Table 3.** Independent 10,000-sample PIV Monte Carlo uncertainty propagation across FDA blood pump conditions C1–C6.

| Condition | Valid PIV Nodes | Mean $\|\nabla\|U\|\|$ ($\text{s}^{-1}$) | Regime A $u_{\log_{10}}$ (Unconstrained) | Regime B $u_{\log_{10}}$ (Locked HO) | Regime C $u_{\log_{10}}$ ($\mathrm{RIH}_{\mathrm{MC}}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| C1 | 6,437 | 345.1 | 0.650 (20.0×) | 0.141 (1.92×) | 0.106 |
| C2 | 6,437 | 448.8 | 0.657 (20.6×) | 0.139 (1.89×) | 0.099 |
| C3 | 6,438 | 473.5 | 0.664 (21.2×) | 0.142 (1.92×) | 0.102 |
| C4 | 6,441 | 366.0 | 0.669 (21.8×) | 0.153 (2.03×) | 0.119 |
| C5 | 6,441 | 488.6 | 0.679 (22.8×) | 0.149 (1.99×) | 0.000 (ref) |
| C6 | 6,297 | 543.1 | 0.738 (30.0×) | 0.137 (1.88×) | 0.121 |

![Figure 4](C:/Users/destin-mini/.t3/projects/niw/results/fig4_dual_benchmark_and_piv_mc.png)
*Figure 4. (a) Dual-benchmark comparison of experimental CV in the FDA nozzle (Herbertson et al., 2015; Bars 1–3, where Bars 2–3 are single pooled CVs) versus interlaboratory CFD CV in the FDA blood pump (Ponnaluri et al., 2023; Bars 4–6, showing mean and min–max range across C1–C4, C6). (b) Independent 10,000-sample Monte Carlo propagation on FDA PIV blade-passage velocity fields across C1–C6.*

---

## 4. Discussion: Mapping to ASME V&V40 and Regulatory Credibility

Our quantitative hierarchy helps explain the outcome of the FDA's ASME V&V40 case study (Morrison et al., 2019), in which a centrifugal blood pump CFD model achieved credibility for velocity-field prediction (`COU1`) yet failed credibility for absolute hemolysis across the full operating envelope (`COU2`). Mapped onto ASME V&V40 credibility factors, our decomposition supports three regulatory recommendations:

1. **Avoid uncalibrated absolute $\mathrm{fHb}$ as a standalone safety endpoint.** With a 95% interlaboratory expanded uncertainty factor of $482\times\text{–}1,146\times$, absolute power-law predictions reflect empirical constant choice rather than device hemocompatibility.
2. **Require locked reporting of $(C, \alpha, \beta)$ and scalar stress invariants.** Omitting these parameters in the round-robin metadata masked the largest source of variance (accounting for $>80\%$ of controlled dispersion). Under V&V40 *Model Form* and *Model Inputs*, sponsors should lock and justify species-matched constants and stress tensor definitions.
3. **Use comparator-based relative validation ($\mathrm{RIH}$ / $\Delta\mathrm{MIH}$) across full off-design envelopes.** Normalizing against a validated predicate or baseline condition cancels $C$ and reduces median log-error by 5–7× (to $0.16\text{–}0.22\text{ decades}$). However, given the condition-by-condition divergence in Figure 2 (off-design spikes at C1, C2, and C4, and underprediction of the C6 high-flow surge), single-point validation at a nominal design condition (C5) is insufficient. Within a relative validation framework, V&V40 effort should shift away from low-leverage inlet boundary-condition sensitivity (`< 1%`) toward turbulence modeling, transient sliding-mesh exposure-time integration, and off-design operating points across the pump envelope.

**Limitations:** The unconstrained interlaboratory spread ($1.332\text{ decades}$) should be interpreted strictly as a *status-quo observational upper bound* reflecting heterogeneous user choices (including mismatched blood-species constants across submissions), rather than an irreducible physical uncertainty of a calibrated CFD model. The blinded round-robin dataset contains only six valid `fHb` submissions with non-orthogonal settings, and cross-study comparisons combine centrifugal pump, nozzle, and rheometer benchmarks. Future multi-institutional benchmarks would benefit from full factorial reporting of turbulence models, scalar stress invariants, and power-law constants.

---

## 5. Conclusions

Applying a GUM-inspired logarithmic uncertainty budget and multi-study variance decomposition to the FDA benchmark blood pump and nozzle models shows that interlaboratory blood-damage dispersion ($u_{\log_{10}} = 1.332\text{ decades}$, $94.0\%$ inter-lab variance) is governed primarily by hemolysis model formulation and empirical power-law constants rather than mesh resolution (`< 2%–10.3% GCI`) or inlet boundary conditions (`< 1%`). Relative normalization ($\mathrm{RIH}$) removes the dominant pre-factor uncertainty and offers a practical path to risk-informed credibility under ASME V&V40.

---

## References

1. Good BC, Manning KB (2020). Computational modeling of the Food and Drug Administration's benchmark centrifugal blood pump. *Artificial Organs*, 44(7):E263–E276. DOI: `10.1111/aor.13643`.
2. Hariharan P, Aycock KI, Buesen M, et al. (2018). Inter-laboratory characterization of the velocity field in the FDA blood pump model using particle image velocimetry (PIV). *Cardiovascular Engineering and Technology*, 9(4):623–640. DOI: `10.1007/s13239-018-00378-y`.
3. Herbertson LH, Olia SE, Daly A, et al. (2015). Multilaboratory study of flow-induced hemolysis using the FDA benchmark nozzle model. *Artificial Organs*, 39(3):237–248. DOI: `10.1111/aor.12368`.
4. Karimi MS, Raisee M, Salehi S, et al. (2021). Stochastic simulation of the FDA centrifugal blood pump benchmark. *Biomechanics and Modeling in Mechanobiology*, 20:1871–1887. DOI: `10.1007/s10237-021-01482-0`.
5. Malinauskas RA, Hariharan P, Day SW, et al. (2017). FDA benchmark medical device flow models for CFD validation. *ASAIO Journal*, 63(2):150–160. DOI: `10.1097/MAT.0000000000000499`.
6. Mohammadi R, Karimi MS, Raisee M, et al. (2022). Probabilistic CFD analysis on the flow field and performance of the FDA centrifugal blood pump. *Applied Mathematical Modelling*, 109:555–577. DOI: `10.1016/j.apm.2022.05.016`.
7. Morrison TM, Pathmanathan P, Adwan M, Margerrison E (2018). Advancing regulatory science with computational modeling for medical devices at the FDA's Office of Science and Engineering Laboratories. *Frontiers in Medicine*, 5:241. DOI: `10.3389/fmed.2018.00241`.
8. Morrison TM, Hariharan P, Funkhouser CM, Afshari P, Goodin M, Horner M (2019). Assessing computational model credibility using a risk-based framework: application to hemolysis in centrifugal blood pumps. *ASAIO Journal*, 65(4):349–360. DOI: `10.1097/MAT.0000000000000996`.
9. Ponnaluri SV, Hariharan P, Herbertson LH, Manning KB, Malinauskas RA, Craven BA (2023). Results of the interlaboratory computational fluid dynamics study of the FDA benchmark blood pump. *Annals of Biomedical Engineering*, 51(1):253–269. DOI: `10.1007/s10439-022-03105-w`.
10. Wu P, et al. (2023). Influence of inlet boundary conditions on the prediction of flow field and hemolysis in blood pumps using large-eddy simulation. *Bioengineering*, 10(2):274. DOI: `10.3390/bioengineering10020274`.
11. Yu H, Janiga G, Thévenin D (2017). A review of hemolysis prediction models for computational fluid dynamics. *Artificial Organs*, 41(7):603–621. DOI: `10.1111/aor.12871`.
