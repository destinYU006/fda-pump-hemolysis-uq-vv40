import os
import re
import docx
from docx.shared import Pt, Inches
from docx.enum.table import WD_TABLE_ALIGNMENT
from pptx import Presentation
from pptx.util import Inches as PptInches, Pt as PptPt, Mm

os.makedirs("submission_Artificial_Organs", exist_ok=True)

FULL_TITLE = (
    "Uncertainty Decomposition of Hemolysis Predictions for Benchmark Centrifugal "
    "Blood Pump and Nozzle Experimental Comparators"
)
RUNNING_TITLE = "Blood Pump Hemolysis Uncertainty"  # 32 chars (< 40 char limit)
assert len(RUNNING_TITLE) < 40, f"Running title too long: {len(RUNNING_TITLE)}"


def init_doc():
    doc = docx.Document()
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)
    return doc


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(14 if level == 1 else 12)
    return p


def add_table(doc, headers, rows, caption=None, footnote=None):
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(8)
        pc.paragraph_format.space_after = Pt(3)
        rc = pc.add_run(caption)
        rc.bold = True
        rc.font.name = "Times New Roman"
        rc.font.size = Pt(10.5)
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    for j, h in enumerate(headers):
        hdr_cells[j].text = h
        for p in hdr_cells[j].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.name = "Times New Roman"
                r.font.size = Pt(9.5)
    for i, row in enumerate(rows):
        cells = table.rows[i + 1].cells
        for j, val in enumerate(row):
            cells[j].text = str(val)
            for p in cells[j].paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(9.5)
    if footnote:
        pf = doc.add_paragraph()
        pf.paragraph_format.space_before = Pt(3)
        pf.paragraph_format.space_after = Pt(6)
        rf = pf.add_run(footnote)
        rf.italic = True
        rf.font.name = "Times New Roman"
        rf.font.size = Pt(9.5)
    else:
        doc.add_paragraph()


# ==============================================================================
# 1. MAIN MANUSCRIPT (Main_Manuscript.docx) - Artificial Organs Main Text Order
#    Order: Abstract -> Keywords -> Main Body -> Acknowledgments ->
#           Author Contributions -> References -> Tables -> Figure Legends
# ==============================================================================
doc = init_doc()

p_mt = doc.add_paragraph()
r_mt = p_mt.add_run(FULL_TITLE)
r_mt.bold = True
r_mt.font.size = Pt(14)

add_heading(doc, "Abstract", level=1)
abs_parts = [
    (
        "Background: ",
        "Computational fluid dynamics (CFD) supports blood-device evaluation under ASME V&V 40-2018, ASME VVUQ 40.1-2026, and the 2023 FDA guidance, yet interlaboratory hemolysis predictions for the FDA benchmark centrifugal blood pump span orders of magnitude.",
    ),
    (
        "Methods: ",
        "We built a GUM-inspired logarithmic uncertainty budget (u_log10 in decades) across eight benchmarks covering the FDA pump, nozzle comparators, factorial rheometry, polynomial-chaos CFD, and mesh studies, and ran a 10,000-sample Monte Carlo sensitivity propagation on FDA PIV blade-passage velocity fields (6,297–6,441 nodes, C1–C6).",
    ),
    (
        "Results: ",
        "In the blinded pump dataset, between-laboratory differences explained 94.0% of log10(fHb) variance (SD = 1.333 decades; condition-level 95% factors 482×–1,146×), versus 2.0% from operating conditions. One-way turbulence-model regression (R² = 70.5%) was confounded: k-ω SST entries spanned 2.2 decades (0.87×–135.59× experimental mean). Three-way ANOVA on balanced factorial data (N = 81) attributed 54.0% of variance to formulation, 30.2% to constants, and 3.6% to scalar stress. Relative normalization (RIH1, RIH2) lowered mean CV from 210.2% to 63.3%–84.2% (log10 SD = 0.350 decades), matching absolute nozzle experimental scatter (54%–85% CV). In PIV propagation, locking porcine constants (0.137–0.153 decades) or normalizing to RIH (0.099–0.121 decades) cut u_log10 by 5–6× versus unconstrained constants (0.650–0.738 decades).",
    ),
    (
        "Conclusions: ",
        "Submissions should replace uncalibrated absolute fHb endpoints with relative ranking Contexts of Use (RIH), lock species-matched constants and viscous stress invariants, and separate calibration from off-design validation.",
    ),
]
for label, txt in abs_parts:
    p = doc.add_paragraph()
    r1 = p.add_run(label)
    r1.bold = True
    p.add_run(txt)

p_kw = doc.add_paragraph()
r_kw = p_kw.add_run("Keywords: ")
r_kw.bold = True
p_kw.add_run(
    "FDA benchmark blood pump; FDA nozzle; hemolysis; uncertainty decomposition; GUM; ASME V&V 40; ASME VVUQ 40.1; computational fluid dynamics"
)

# Section 1
add_heading(doc, "1. Introduction", level=1)
doc.add_paragraph(
    "Computational modeling and simulation (CM&S) supports the preclinical safety assessment of mechanical circulatory support devices, including ventricular assist devices (VADs) and extracorporeal centrifugal blood pumps [1,2]. Regulatory review relies on the 2023 U.S. Food and Drug Administration (FDA) CM&S credibility guidance, which sets out a nine-step workflow and eight categories of credibility evidence [3], alongside the FDA-recognized ASME V&V 40-2018 standard (maintained by the ASME VVUQ 40 committee) [4]. ASME V&V 40-2018 grades model evidence across 13 verification, validation, and applicability factors [4]. Its companion technical report, ASME VVUQ 40.1-2026, illustrates how credibility can be established when the Context of Use (COU) targets worst-case condition ranking on an orthopedic tibial tray instead of uncalibrated failure thresholds [5], a framing that is conceptually transferable to blood-pump VVUQ [6]."
)
doc.add_paragraph(
    "To supply open validation data, the FDA Office of Science and Engineering Laboratories (OSEL) released two benchmark geometries (a bidirectional nozzle and a centrifugal blood pump) with experimental pressure head, Particle Image Velocimetry (PIV) velocity fields, and in vitro porcine-blood hemolysis measurements [7–9]. In the blinded interlaboratory CFD study of the FDA blood pump (24 submissions from 23 groups), most participants predicted bulk pressure head within two experimental standard deviations [10]. Quantitative hemolysis predictions, submitted by 8 of the 24 entries, diverged by three to four orders of magnitude [10]. Because teams combined different solvers, turbulence closures, grids, time-stepping schemes, and unreported hemolysis constants, the organizers noted that they could not isolate the effect of individual modeling choices [10]."
)
doc.add_paragraph(
    "Without a common error scale, engineers and reviewers cannot weigh Discretization Error against Model Form, Model Inputs, or Output Comparison across the 13 ASME V&V 40 factors. Nor can they cleanly separate FDA Category 2 (Model Calibration Evidence) from Category 3 (Bench Test Validation Results) and Category 8 (COU Calculation Verification and Uncertainty Quantification) [3–5]. Here we apply a logarithmic uncertainty budget modeled on the Guide to the Expression of Uncertainty in Measurement (GUM) [11], combining variance decomposition across eight published pump and nozzle studies with a 10,000-sample Monte Carlo sensitivity propagation on FDA PIV velocity fields. We address three questions: (1) What share of interlaboratory blood-damage variance comes from between-lab differences versus pump operating conditions? (2) How much controlled dispersion stems from hemolysis formulation, empirical constants, and scalar stress definitions compared with mesh refinement and inlet boundary conditions? (3) How should COU scope and factor rigor be assigned under ASME V&V 40, ASME VVUQ 40.1-2026, and the eight FDA credibility categories?"
)

# Section 2
add_heading(doc, "2. Data Sources and Methods", level=1)
add_heading(doc, "2.1 Multi-Study Evidence Base", level=2)
doc.add_paragraph(
    "We compiled quantitative results from eight peer-reviewed studies covering the FDA centrifugal blood pump, FDA nozzle experimental comparators, and controlled shear-hemolysis benchmarks (Table 1):"
)
bullets = [
    "Ponnaluri et al. (2023) [10]: Blinded interlaboratory CFD study of the FDA blood pump (24 submissions; 8 reporting hemolysis across 6 operating conditions C1–C6: 2.5–7.0 L/min at 2500–3500 rpm). Solver metadata came from Table 3, and Figure 11 bar heights (fHb in mg/dL, RIH1 = fHb/fHb5, and RIH2 = MIH/MIH5) were digitized from the lossless raster image extracted from the embedded PDF figure (965 × 1590 px). Checking Condition 5 bars against the normalization identity (RIH = 1.000) kept digitization error under 1% (0.991–1.007), and cross-checking digitized fHb(Ci)/fHb(C5) against Figure 11b RIH1 bars confirmed internal consistency across N = 100 observations (35 valid CFD fHb points from 6 labs, 14 RIH1, 25 RIH2, and experimental means).",
    "Herbertson et al. (2015) [7]: Three-laboratory in vitro hemolysis study on the FDA nozzle (n = 26–36 repeats per condition). It reported same-day repeatability (18% CV), intralaboratory scatter (47%–94% CV), interlaboratory scatter (54%–85% CV), a paired condition ratio (4.24 ± 0.79; 18.6% CV), and porcine blood viscosity (4.06 ± 0.58 cP).",
    "Yu et al. (2017) [12]: Review and controlled comparison of hemolysis formulations (Models A, C, D, F, G), power-law constant sets from Heuser and Opitz (HO, porcine; C = 1.8 × 10⁻⁸, α = 1.991, β = 0.765 for fractional HI, τ in Pa, t in s) [13], Zhang et al. (ZT, ovine) [14], and Giersiepen et al. (GW, human) [15], and scalar stress invariants (σb, σp, σvm) at 250, 600, and 1000 s⁻¹. We extracted the balanced 3 × 3 × 3 factorial matrix of Models A, C, and D from Table 3 of that review (N = 81 predictions) [12].",
    "Karimi et al. (2021) [16] and Mohammadi et al. (2022) [17]: Non-intrusive polynomial chaos expansion (PCE) and Sobol' sensitivity analyses on the FDA blood pump. Karimi et al. varied five physical and operational inputs (viscosity, density, flow rate, rotor speed, turbulence intensity) at fixed constants, whereas Mohammadi et al. varied 12 inputs including (C, α, β).",
    "Good and Manning (2020) [18] and Xiang et al. (2023) [19]: Mesh and boundary-condition benchmarks on the FDA blood pump. Good and Manning reported the Roache Grid Convergence Index (GCI = 10.3% for global NIH across 1.9M–9.4M cells) and viscoelastic versus Newtonian rheology [18]; Xiang et al. tested Large-Eddy Simulation (LES) grid refinement (8.26M–30.90M cells) and inlet velocity profiles at Condition 5 [19].",
    "Morrison et al. (2019) [2]: FDA ASME V&V 40-2018 credibility case study on a centrifugal blood pump comparing velocity-field credibility (COU1) with absolute hemolysis credibility (COU2).",
]
for b in bullets:
    doc.add_paragraph(b, style="List Bullet")

add_heading(doc, "2.2 GUM-Inspired Logarithmic Uncertainty Budget and Variance Decomposition", level=2)
doc.add_paragraph(
    "Power-law blood-damage models (IH = C · τ^α · t^β) combine errors multiplicatively across orders of magnitude. We therefore analyzed absolute predictions in base-10 logarithmic units: Y_ij = log10(fHb_ij) and modeling bias ΔY_ij = log10(fHb_CFD,ij / fHb_Exp,j). Following GUM conventions for epistemic dispersion [11], standard uncertainty is u_log10 = s_ΔY (in decades), and the nominal expanded uncertainty factor at coverage k = 2 is U_95× = 10^(2·u_log10). Here U_95× serves as a uniform cross-study dispersion ratio, not a Gaussian confidence interval on small laboratory counts. Published coefficients of variation (CoV = σ/μ) and bounded percentage shifts (δ) were converted via u_log10 = log10(e) · sqrt(ln(1 + CoV²)) and |log10(1 + δ)|, dividing GCI bounds by 2 to match standard uncertainty. Sources were separated into Tier A (multi-factor combined spreads) and Tier B (single-factor sensitivities with all other settings fixed)."
)
doc.add_paragraph(
    "In Ponnaluri et al. [10], the unreplicated two-way table is slightly unbalanced (N = 35 across 6 labs and 6 conditions, with one missing entry at C1). Total sum of squares SS_total of Y_ij was partitioned into operating condition (C1–C6), interlaboratory participant effect, and the pooled condition × participant interaction/residual term. Because single-lab turbulence models (Realizable k-ε in P2, Spalart–Allmaras in P4, Unknown in P23) confound one-way R², we stratified within the three k-ω SST submissions (P1, P11, P3s) and compared absolute fHb against RIH1 and RIH2, where the pre-factor C cancels. Exact 3-way ANOVA and root-mean-square within-cell single-factor uncertainties were computed on the balanced N = 81 factorial dataset extracted from Yu et al. [12]."
)

add_heading(doc, "2.3 Illustrative PIV Monte Carlo Sensitivity and Propagation Analysis", level=2)
doc.add_paragraph(
    "To illustrate how parameter locking and normalization propagate on real pump velocity fields without running new 3D CFD, we loaded the official 2D PIV blade-passage (Quadrant 1) Mean and Stdev velocity-magnitude grids (Δx = Δy = 0.3 mm; 6,297–6,441 valid fluid nodes per condition across C1–C6) from the FDA OSEL repository [9]. Central differences gave local spatial velocity gradients |∇|U|| as a planar shear-rate proxy (mean 345.1–543.1 s⁻¹; 95th percentile 751.3–1,242.5 s⁻¹), summarized by 100 quantiles (0.5th to 99.5th percentiles) per condition. Mean transit time scaled inversely with flow rate Q_c as t_bar,c = t_bar,5 · [Q_5 / (Q_c · ξ_Q)], using a nominal assumed baseline transit time t_bar,5 = 0.20 s at Q_5 = 6.0 L/min and a nominal 4% CV flow jitter ξ_Q ~ N(1.0, 0.04²) truncated to [0.8, 1.2]."
)
doc.add_paragraph(
    "We propagated N_MC = 10,000 Monte Carlo draws (fixed random seed) through the quantile-averaged power-law source rate Φ_c = (1/100) Σ_q C · (μ · ξ_PIV,c · γ̇_c,q)^α · t_bar,c^β under three regimes. Regime A sampled HO [13], ZT [14], or GW [15] with equal discrete probability (1/3 each) plus within-set calibration jitter (lognormal σ_lnC = 0.20 on C; normal 3% CV on α and 5% CV on β) to represent heterogeneous species and constant choices. It also varied porcine blood viscosity μ ~ N(4.06, 0.58²) cP (truncated to [2.0, 7.0] cP) [7], flow jitter ξ_Q, and condition-specific PIV gradient noise ξ_PIV,c ~ N(1.0, σ_rel,c²) (median relative SD 5.4%–9.4%, truncated to [0.5, 1.8]). Regime B locked porcine HO constants (C = 1.8 × 10⁻⁸, α = 1.991, β = 0.765 [13]) with identical physical and PIV noise. Regime C computed RIH_MC = Φ(C_i)/Φ(C_5) across paired draws sharing μ, ξ_Q, and (C, α, β) between C_i and C_5, while drawing PIV noise ξ_PIV,c independently per condition."
)
doc.add_paragraph(
    "AI-Assisted Tool Disclosure: During manuscript preparation, the author used a large language model tool (Gemini, Google) to assist with Python script structuring and English language editing. The tool did not determine the study design, key arguments, or scientific conclusions. The author independently verified all digitized data, executed and audited all analysis scripts against the source publications and FDA datasets, checked every citation and calculation, and takes full responsibility for the content and integrity of the manuscript."
)

# Section 3
add_heading(doc, "3. Results", level=1)
add_heading(doc, "3.1 Interlaboratory Dispersion of Absolute Hemolysis", level=2)
doc.add_paragraph(
    "Of the 24 submissions in Ponnaluri et al. [10], 16 did not report hemolysis, and two (P5 and P14) were excluded from Fig. 11a by the organizers because of suspected fHb unit or reporting errors, although both remained in RIH2. Across the six valid fHb submissions (N = 35 observations), predictions within identical operating conditions span 3,699× to 10,054× (Table 2). The identical 3,698.9× ratio at C1 and C2 reflects identical 304-px log-axis bar spans between the lowest and highest submissions in the published figure. Upper-bound predictions of 3,214–5,371 mg/dL approach a substantial fraction of whole-blood hemoglobin, illustrating uncalibrated power-law extrapolation. Condition-level u_log10 values run from 1.341 to 1.530 decades (nominal 95% factors 481.6× to 1,146.3×). Across all 35 observations, overall SD is 1.333 decades for log10(fHb) (464× factor) and 1.332 decades for log10(CFD/Exp) (460.4× factor). Partitioning total log10(fHb) variance (SS_total = 60.387) attributes 94.0% to interlaboratory differences, 2.0% to operating condition (C1–C6), and 3.9% to the pooled condition × participant interaction/residual."
)

add_heading(doc, "3.2 Confounding Audit and Condition-by-Condition Trend Analysis", level=2)
doc.add_paragraph(
    "One-way regression on modeling bias ΔY_ij gives R² = 70.5% for turbulence_model, 20.0% for hemolysis_model, 10.0% for log10(cells), and 2.2% for time_integration. Stratification shows that these marginal R² values are confounded by small sample size (6 labs) and non-orthogonal design. Within the three submissions using k-ω SST (Figure 1a), mean bias still covers 2.2 decades (SD = 0.974 decades, 88.9× GUM factor): P1 (-0.063 dec, 0.87×), P11 (+1.013 dec, 10.31×), and P3s (+2.132 dec, 135.59×). Even P1 and P11, which share both k-ω SST and a Lagrangian power-law model, differ by 11.8×."
)
doc.add_paragraph(
    "Normalizing each submission to Condition 5 (RIH1 and RIH2) cancels the linear pre-factor C. Across C1–C4 and C6, mean interlaboratory CV drops from 210.2% (fHb, N = 29) to 63.3% (RIH1, N = 14) and 84.2% (RIH2, N = 25). On the log scale, median |log10(CFD/Exp)| falls by 5–7× from 1.127 decades (IQR = 2.242 dec) for fHb to 0.217 (IQR = 0.314 dec) for RIH1 and 0.163 decades (IQR = 0.318 dec) for RIH2, giving a pooled RIH standard uncertainty of u_log10 = 0.350 decades (N = 39; Figure 1b). Condition-level profiles (Figure 2) show two patterns that pooled metrics miss. In absolute fHb space (Figure 2a), curves such as P11, P1, and P23 run roughly parallel to the experimental profile, pointing to a multiplicative constant offset. After alignment at C5 (Figures 2b–c), off-design errors remain. Several models spike at low flow or low speed (P23 = 3.43 vs. Exp 0.68 at C2; P2 = 4.84 vs. Exp 1.63 at C2; P5 = 6.69 at C1 and 4.49 at C4). At the highest flow rate C6 (Exp RIH1 = 3.69, RIH2 = 3.09), five of eight submissions (P23 = 0.79, P2 = 0.78, P3s = 0.94, P4 = 0.68, P14 = 0.88) stay below 1.0."
)

add_heading(doc, "3.3 Orthogonal Factorial Decomposition and Two-Tier GUM Hierarchy", level=2)
doc.add_paragraph(
    "Three-way ANOVA on the balanced N = 81 factorial matrix extracted from Yu et al. [12] (total SD = 1.066 decades, 135.5× factor) assigns 54.0% of variance to hemolysis formulation (A vs. C vs. D), 30.2% to power-law constants (HO vs. ZT vs. GW), 3.6% to scalar stress definition (σb vs. σp vs. σvm), 9.2% to shear-rate regime, and 3.0% to interactions and residual (Figure 3a). Formulation, constants, and scalar stress together account for 87.8% of variance on an identical velocity field."
)
doc.add_paragraph(
    "Placing all eight studies on a common two-tier GUM scale (Figure 3b) shows a 35- to 250-fold gap in u_log10 between constitutive choices and the reported numerical discretization or boundary-condition sensitivities. In Tier A (multi-factor spreads), blind all-factor scatter (1.332 dec) and combined hemolysis-module scatter (1.066 dec) fall to 0.350 dec under RIH normalization. In Tier B (single-factor sensitivities), hemolysis formulation (0.976 dec) and cross-species constants (0.746 dec) outweigh scalar stress definition (0.249 dec), physical and operational inputs (0.169 dec in Karimi et al. [16]; 0.144 dec in our PIV Monte Carlo), RANS global NIH mesh GCI (0.021 dec [18]), LES mesh density (0.0083 dec [19]), and Condition 5 inlet boundary-condition upper bound (0.0039 dec [19]). Within a single porcine constant distribution, Mohammadi et al. [17] report MIH CoV of 43.4%–48.4% (0.193 dec), with RHI Sobol' indices led by α (0.49), C (0.45), and β (0.09) ahead of blood viscosity (0.018)."
)

add_heading(doc, "3.4 Dual-Benchmark Comparison and PIV Sensitivity Propagation", level=2)
doc.add_paragraph(
    "The FDA blood pump hemolysis experiments were run at a single laboratory [8], so we used the three-laboratory FDA nozzle study [7] as an experimental comparator for interlaboratory variability (Figure 4a). In physical nozzle loops, absolute interlaboratory MIH varies by 54%–85% CV (47%–94% intralaboratory CV), whereas normalizing 6 L/min by 5 L/min cuts experimental CV to 18.6% (4.24 ± 0.79), matching same-day repeatability (18.0% CV). Unconstrained absolute fHb CFD scatter (210.2% CV) is roughly triple the physical interlaboratory spread. RIH1 and RIH2 normalization (63.3%–84.2% CV) brings CFD dispersion down to the same order as absolute multi-lab experiments, though still 3.4–4.5× wider than paired experimental ratios (18.6%)."
)
doc.add_paragraph(
    "The illustrative 10,000-sample PIV Monte Carlo propagation demonstrates the same directional reduction directly on measured blade-passage velocity fields (Table 3, Figure 4b). Unconstrained constant sampling (Regime A) gives u_log10 = 0.650–0.738 decades (20.0×–30.0×), smaller than the 1.333-decade blind CFD spread because Regime A excludes formulation and turbulence-model differences. Locking porcine HO constants (Regime B) lowers u_log10 by ~5× to 0.137–0.153 decades (1.88×–2.03×), close to the 3D stochastic PCE value of Karimi et al. [16] (0.169 decades). Because log10(Φ) separates to first order into log10(C) + α·log10(μ) + β·log10(t_bar) + log10(<γ̇^α>), the logarithmic variance driven by constants and viscosity depends weakly on unresolved 3D peak magnitudes. Under paired RIH_MC normalization (Regime C), u_log10 drops to 0.099–0.121 decades across C1–C4 and C6."
)

# Section 4
add_heading(doc, "4. Discussion", level=1)
doc.add_paragraph(
    "This two-tier hierarchy helps explain why the FDA ASME V&V 40-2018 case study [2] met credibility goals for velocity fields (COU1) while failing credibility for absolute hemolysis across the pump envelope (COU2). Comparing uniform-shear rheometry [12] with 3D rotary pumps also clarifies why canceling C via RIH still leaves 0.350 decades of interlaboratory spread and off-design misses at C1, C2, C4, and C6 (Figure 2). Unlike steady Couette flow, centrifugal pumps subject red blood cells to millisecond tip-gap and volute-tongue stress pulses. Under transient pulses, Eulerian linearizations depart from Lagrangian pathline integration [20], stress- and strain-based models diverge [21], and Couette-fitted exponents (α, β) fail to transfer across geometries [22]. Viscous scalar-stress invariants (σb, σp, σvm) varied predictions by 0.249 decades in laminar shear [12], whereas adding modeled RANS Reynolds stresses to viscous stresses in turbulent pump zones can inflate effective scalar stress by one to two orders of magnitude [23,24]. Combined with steady frozen-rotor approximations and RANS separation errors at high flow (C6: 7.0 L/min), this turbulent-stress treatment may contribute to why five of eight submissions missed the C6 hemolysis rise even after RIH alignment, although confounded round-robin metadata prevent direct isolation. Measured donor-to-donor shear-hemolysis variability [25] also indicates that deterministic absolute predictions are poorly posed without uncertainty-aware calibration."
)
doc.add_paragraph(
    "Table 4 maps these uncertainty bounds onto the 13 credibility factors of ASME V&V 40-2018 [4], the worst-case ranking approach in ASME VVUQ 40.1-2026 [5,6], and the eight evidence categories of the 2023 FDA CM&S guidance [3]. Four recommendations follow for regulatory blood-damage submissions:"
)
recs = [
    "Scope the COU around relative or worst-case ranking instead of uncalibrated absolute fHb thresholds (Section 3.1), matching the worst-case configuration ranking framework in ASME VVUQ 40.1-2026 [5].",
    "Treat baseline normalization at Condition 5 (where RIH = 1.0 by definition) strictly as FDA Category 2 calibration [3], and require independent Category 3 bench validation and Category 6 emergent-behavior checks across low-flow recirculation (C1, C2) and high-flow surge (C6) conditions (Section 3.2), while propagating Condition 5 experimental uncertainty into all RIH ratios.",
    "Concentrate V&V 40 Model Form and Model Inputs effort [4,6] on locking species-matched (C, α, β), excluding unvalidated RANS Reynolds stresses from scalar shear stress [23,24], and propagating Category 8 blood-viscosity uncertainty (0.144–0.169 decades) [16] (Sections 3.3 and 3.4).",
    "Prevent V&V 40 Use Error through machine-readable parameter lockfiles and unit audits, addressing the unreported constants across all blinded entries and the unit or reporting discrepancies that forced exclusion of P5 and P14 from absolute fHb comparisons [10] (Section 3.1).",
]
for r in recs:
    doc.add_paragraph(r, style="List Number")

doc.add_paragraph(
    "Limitations: The 1.332–1.333 decade interlaboratory spread is an observational upper bound caused by unstandardized user choices (including cross-species constant mixing and reporting errors), not an intrinsic floor of a calibrated CFD workflow. The blinded pump dataset has only six valid fHb entries in a non-orthogonal table, and Tier B combines laminar rheometer data [12] with 3D pump sensitivities [16,18,19]. ANOVA variance shares (54.0% formulation, 30.2% constants) depend on the specific discrete factor levels selected in Yu et al. [12], and comparing discrete model-form swaps against small single-parameter perturbations is conditional on those published ranges. Similarly, the 10.3% RANS GCI (0.021 decades) [18] applies to global NIH and may underestimate discretization error for local fHb in high-shear tip-clearance and volute-tongue regions where stress enters to the power α ≈ 2. Finally, our 2D Quadrant-1 PIV Monte Carlo model computes planar time-averaged velocity gradients at 0.3 mm spacing, which smooths 3D boundary-layer and tip-gap shear peaks; we use it only as an illustrative propagation of relative logarithmic variance reduction, not to predict absolute 3D hemolysis. Future round-robin benchmarks under the ASME VVUQ 40 committee would benefit from factorial reporting of turbulence models, viscous versus Reynolds stress definitions, and locked power-law constants."
)

# Section 5
add_heading(doc, "5. Conclusions", level=1)
doc.add_paragraph(
    "Across the FDA benchmark blood pump and nozzle datasets, interlaboratory scatter in CFD hemolysis predictions (u_log10 = 1.332–1.333 decades; 94.0% between-laboratory variance) is driven by hemolysis formulation and empirical power-law constants (0.746–1.066 decades), exceeding reported global NIH mesh discretization (0.021 decades) and C5 inlet boundary-condition bounds (0.004 decades) by 35- to 250-fold. Within ASME V&V 40-2018, ASME VVUQ 40.1-2026, and the 2023 FDA eight-category credibility guidance, uncalibrated absolute fHb predictions are unsuitable as standalone safety endpoints. Locking species-matched constants and viscous stress invariants, separating baseline calibration (Category 2) from off-design bench validation (Categories 3 and 6), and pairing relative indices (RIH, 63.3%–84.2% CV) with COU blood-viscosity uncertainty propagation (Category 8) bring computational scatter into the same order as absolute multi-laboratory in vitro benchmarks (54%–85% CV), though remaining 3.4–4.5× wider than paired experimental ratios (18.6% CV)."
)

# Acknowledgments & Author Contributions (REQUIRED immediately before References)
add_heading(doc, "Acknowledgments and Funding", level=1)
doc.add_paragraph(
    "This research received no external funding from public, commercial, or not-for-profit sectors. The author thanks the U.S. FDA Office of Science and Engineering Laboratories (OSEL) for making the benchmark blood pump PIV and interlaboratory datasets publicly available."
)

add_heading(doc, "Author Contributions", level=1)
doc.add_paragraph(
    "[Your Initials]: Concept and design, data collection and extraction, statistics and Monte Carlo propagation, data analysis and interpretation, drafting article, critical revision of article, and approval of article."
)

# References (Vancouver sequential [1]..[25])
add_heading(doc, "References", level=1)
refs = [
    "1. Morrison TM, Pathmanathan P, Adwan M, Margerrison E. Advancing regulatory science with computational modeling for medical devices at the FDA's Office of Science and Engineering Laboratories. Front Med. 2018;5:241.",
    "2. Morrison TM, Hariharan P, Funkhouser CM, Afshari P, Goodin MS, Horner M. Assessing computational model credibility using a risk-based framework: application to hemolysis in centrifugal blood pumps. ASAIO J. 2019;65(4):349–60.",
    "3. U.S. Food and Drug Administration. Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions: Guidance for Industry and Food and Drug Administration Staff. Silver Spring, MD: FDA; 2023.",
    "4. American Society of Mechanical Engineers. Assessing Credibility of Computational Modeling through Verification and Validation: Application to Medical Devices (ASME V&V 40-2018). New York, NY: ASME; 2018.",
    "5. American Society of Mechanical Engineers. An Example of Assessing Computational Model Credibility Using the ASME V&V 40 Risk-Based Framework: Tibial Tray Component Worst-Case Size Identification for Fatigue Testing (ASME VVUQ 40.1-2026). New York, NY: ASME; 2026.",
    "6. Goodin MS, Taskin ME. Establishing the credibility of computational models of blood pumps through verification, validation, and uncertainty quantification. In: Horner M, Bischoff JE, Afshari P, editors. Computational Modeling and Simulation of Medical Devices: Verification, Validation, and Uncertainty Quantification. Cham: Springer; 2026. p. 473–98.",
    "7. Herbertson LH, Olia SE, Daly A, Noatch CP, Smith WA, Kameneva MV, et al. Multilaboratory study of flow-induced hemolysis using the FDA benchmark nozzle model. Artif Organs. 2015;39(3):237–48.",
    "8. Malinauskas RA, Hariharan P, Day SW, Herbertson LH, Buesen M, Steinseifer U, et al. FDA benchmark medical device flow models for CFD validation. ASAIO J. 2017;63(2):150–60.",
    "9. Hariharan P, Aycock KI, Buesen M, Day SW, Good BC, Herbertson LH, et al. Inter-laboratory characterization of the velocity field in the FDA blood pump model using particle image velocimetry (PIV). Cardiovasc Eng Technol. 2018;9(4):623–40.",
    "10. Ponnaluri SV, Hariharan P, Herbertson LH, Manning KB, Malinauskas RA, Craven BA. Results of the interlaboratory computational fluid dynamics study of the FDA benchmark blood pump. Ann Biomed Eng. 2023;51(1):253–69.",
    "11. Joint Committee for Guides in Metrology. Evaluation of Measurement Data: Guide to the Expression of Uncertainty in Measurement (JCGM 100:2008). Sèvres, France: BIPM; 2008.",
    "12. Yu H, Engel S, Janiga G, Thévenin D. A review of hemolysis prediction models for computational fluid dynamics. Artif Organs. 2017;41(7):603–21.",
    "13. Heuser G, Opitz R. A Couette viscometer for short time shearing of blood. Biorheology. 1980;17(1-2):17–24.",
    "14. Zhang T, Taskin ME, Fang HB, Pampori A, Jarvik R, Griffith BP, et al. Study of flow-induced hemolysis using novel Couette-type blood-shearing devices. Artif Organs. 2011;35(12):1180–6.",
    "15. Giersiepen M, Wurzinger LJ, Opitz R, Reul H. Estimation of shear stress-related blood damage in heart valve prostheses: in vitro comparison of 25 aortic valves. Int J Artif Organs. 1990;13(5):300–6.",
    "16. Karimi MS, Razzaghi P, Raisee M, Hendrick P, Nourbakhsh A. Stochastic simulation of the FDA centrifugal blood pump benchmark. Biomech Model Mechanobiol. 2021;20(5):1871–87.",
    "17. Mohammadi R, Karimi MS, Raisee M, Sharbatdar M. Probabilistic CFD analysis on the flow field and performance of the FDA centrifugal blood pump. Appl Math Model. 2022;109:555–77.",
    "18. Good BC, Manning KB. Computational modeling of the Food and Drug Administration's benchmark centrifugal blood pump. Artif Organs. 2020;44(7):E263–76.",
    "19. Xiang WJ, Huo JD, Wu WT, Wu P. Influence of inlet boundary conditions on the prediction of flow field and hemolysis in blood pumps using large-eddy simulation. Bioengineering. 2023;10(2):274.",
    "20. Taskin ME, Fraser KH, Zhang T, Wu C, Griffith BP, Wu ZJ. Evaluation of Eulerian and Lagrangian models for hemolysis estimation. ASAIO J. 2012;58(4):363–72.",
    "21. Lommel M, Froese V, Wolff H, Dirkes N, Vellguth K, Behr M, et al. Experimental investigation of the applicability of the stress-based and strain-based hemolysis models for short-term stress peaks typical for rotary blood pumps. Artif Organs. 2025;49(7):1108–18.",
    "22. Mantegazza A, Tobin NA, Manning KB, Craven BA. Examining the universality of the hemolysis power law model from simulations of the FDA nozzle using calibrated model coefficients. Biomech Model Mechanobiol. 2023;22(2):433–51.",
    "23. Hund SJ, Antaki JF, Massoudi M. On the representation of turbulent stresses for computing blood damage. Int J Eng Sci. 2010;48(11):1325–31.",
    "24. Faghih MM, Sharp MK. Modeling and prediction of flow-induced hemolysis: a review. Biomech Model Mechanobiol. 2019;18(4):845–81.",
    "25. Blum C, Mous M, Steinseifer U, Clauser JC, Neidlin M. Quantifying experimental variability in shear-induced hemolysis to support uncertainty-aware hemolysis models. Ann Biomed Eng. 2025;53(10):2551–61.",
]
for rf in refs:
    p = doc.add_paragraph(rf)
    p.paragraph_format.space_after = Pt(3)

# Tables (complete with title and footnotes, placed after References per Author Guidelines)
add_heading(doc, "Tables", level=1)
add_table(
    doc,
    ["Study", "Geometry", "Primary Uncertainty Dimension", "Key Quantitative Metric"],
    [
        ["Ponnaluri et al. (2023) [10]", "FDA Blood Pump", "Unconstrained inter-lab CFD spread", "fHb (mg/dL), RIH1, RIH2 (N=74 CFD)"],
        ["Herbertson et al. (2015) [7]", "FDA Nozzle", "In vitro inter-lab experimental scatter", "MIH CV 54%–85%; Rel. ratio 18.6% CV"],
        ["Yu et al. (2017) [12]", "Shear Rheometer", "Formulation × Constants × Scalar Stress", "Balanced 3×3×3 factorial (N=81)"],
        ["Karimi et al. (2021) [16]", "FDA Blood Pump", "5 physical/operational inputs (fixed C,α,β)", "RHI CoV ~40% (Sobol' PCE)"],
        ["Mohammadi et al. (2022) [17]", "FDA Blood Pump", "12 inputs incl. C, α, β (Sobol' PCE)", "MIH CoV 43.4%–48.4%; RHI Sobol'"],
        ["Good & Manning (2020) [18]", "FDA Blood Pump", "Mesh GCI (1.9M–9.4M) & rheology", "NIH GCI = 10.3%; WSS +16% at C1"],
        ["Xiang et al. (2023) [19]", "FDA Blood Pump", "LES mesh (8.26M–30.9M) & inlet BC", "HI_diff = -1.92% (mesh), <0.91% (BC)"],
        ["Morrison et al. (2019) [2]", "FDA Blood Pump", "ASME V&V 40 credibility factors", "RH exp. unc. ±0.4; ~40% err at C1"],
    ],
    caption="Table 1. Summary of the multi-study evidence base synthesized in this work.",
    footnote="Abbreviations: BC, boundary condition; CFD, computational fluid dynamics; CoV/CV, coefficient of variation; fHb, plasma-free hemoglobin; GCI, Grid Convergence Index; HI, hemolysis index; LES, Large-Eddy Simulation; MIH, modified index of hemolysis; NIH, normalized index of hemolysis; PCE, polynomial chaos expansion; RH/RHI, relative hemolysis index; RIH1 = fHb/fHb5; RIH2 = MIH/MIH5; WSS, wall shear stress.",
)

add_table(
    doc,
    ["Condition", "N_labs", "Exp fHb (mg/dL)", "CFD Geom. Mean", "CFD Range (mg/dL)", "Max/Min Ratio", "u_log10 (dec)", "GUM 95% Factor"],
    [
        ["C1 (2.5 L/min, 2500 rpm)", "5", "16.53", "13.83", "0.87–3213.97", "3,698.9×", "1.446", "779.4×"],
        ["C2 (2.5 L/min, 3500 rpm)", "6", "22.86", "39.08", "1.27–4692.04", "3,698.9×", "1.341", "481.6×"],
        ["C3 (4.5 L/min, 3500 rpm)", "6", "36.20", "50.06", "1.30–4952.63", "3,800.3×", "1.348", "496.4×"],
        ["C4 (6.0 L/min, 2500 rpm)", "6", "33.38", "27.88", "0.41–4098.98", "10,054.2×", "1.456", "815.4×"],
        ["C5 (6.0 L/min, 3500 rpm)", "6", "29.96", "41.44", "0.87–5227.69", "6,016.5×", "1.443", "770.3×"],
        ["C6 (7.0 L/min, 3500 rpm)", "6", "101.09", "51.67", "0.74–5370.90", "7,269.5×", "1.530", "1,146.3×"],
    ],
    caption="Table 2. Condition-by-condition GUM logarithmic uncertainty budget for absolute fHb predictions in Ponnaluri et al. [10].",
    footnote="Abbreviations: CFD, computational fluid dynamics; Exp, experimental mean; fHb, plasma-free hemoglobin; Geom. Mean, geometric mean; GUM, Guide to the Expression of Uncertainty in Measurement; N_labs, number of valid fHb-reporting submissions; u_log10, standard deviation of log10(CFD/Exp) in decades; GUM 95% Factor = 10^(2·u_log10).",
)

add_table(
    doc,
    ["Condition", "Valid PIV Nodes", "Mean |∇|U|| (s⁻¹)", "Regime A u_log10 (Unconstrained)", "Regime B u_log10 (Locked HO)", "Regime C u_log10 (RIH_MC)"],
    [
        ["C1", "6,437", "345.1", "0.650 (20.0×)", "0.141 (1.92×)", "0.106"],
        ["C2", "6,437", "448.8", "0.657 (20.6×)", "0.139 (1.89×)", "0.099"],
        ["C3", "6,438", "473.5", "0.664 (21.2×)", "0.142 (1.92×)", "0.102"],
        ["C4", "6,441", "366.0", "0.669 (21.8×)", "0.153 (2.03×)", "0.119"],
        ["C5", "6,441", "488.6", "0.679 (22.8×)", "0.149 (1.99×)", "0.000 (ref)"],
        ["C6", "6,297", "543.1", "0.738 (30.0×)", "0.137 (1.88×)", "0.121"],
    ],
    caption="Table 3. Illustrative 10,000-sample PIV Monte Carlo sensitivity propagation across FDA blood pump conditions C1–C6.",
    footnote="Abbreviations: HO, Heuser–Opitz porcine constants; PIV, Particle Image Velocimetry; ref, reference normalization condition; RIH_MC, Monte Carlo relative hemolysis index Φ(Ci)/Φ(C5). Values in parentheses denote nominal 95% expanded factors 10^(2·u_log10).",
)

add_table(
    doc,
    [
        "ASME V&V 40 Domain & Factor [4,5]",
        "FDA (2023) Evidence Category [3]",
        "Quantified u_log10 (decades)",
        "Recommended Rigor & Regulatory Action",
    ],
    [
        [
            "Applicability: Relevance of QoI & Validation Activities to COU",
            "COU Definition (VVUQ 40.1-2026 relative/worst-case framing)",
            "1.332 dec (absolute) vs. 0.350 dec (RIH)",
            "Scope COU to relative comparator ranking (RIH) or worst-case condition identification across C1–C6; reject uncalibrated absolute fHb.",
        ],
        [
            "Validation (Model): Model Form",
            "Cat. 6 (Emergent Behavior) & Cat. 7 (Plausibility)",
            "0.976 dec (formulation); 0.249 dec (viscous σ); Unquantified stress inflation if Reynolds σ added [23,24]",
            "Highest rigor: lock formulation, specify viscous stress invariant, exclude unvalidated RANS Reynolds stresses, and verify off-design C6 surge.",
        ],
        [
            "Validation (Model): Model Inputs",
            "Cat. 8 (COU UQ) vs. Boundary Sensitivity",
            "0.746 dec (constants); 0.144–0.169 dec (μ, Q); 0.0039 dec (C5 inlet BC)",
            "High rigor on locking species-matched (C, α, β) and propagating blood-viscosity UQ; document boundary sensitivity for the target COU.",
        ],
        [
            "Validation (Comparator): Test Samples & Test Conditions",
            "Cat. 3 (Bench Test Validation Results)",
            "54%–85% CV (abs. MIH) vs. 18.6% CV (paired ratio)",
            "Use paired same-donor, same-loop relative comparator ratios across multiple flow/speed points, accounting for baseline C5 experimental error.",
        ],
        [
            "Validation (Assessment): Equivalency of Inputs & Output Comparison",
            "Cat. 2 (Calibration) vs. Cat. 3 (Validation)",
            "0.000 dec at C5 (calibrated) vs. 0.350 dec SD (C1–C4, C6 RIH)",
            "Classify C5 normalization strictly as Cat. 2 Calibration Evidence; evaluate Output Comparison agreement on independent off-design points.",
        ],
        [
            "Verification: Discretization, Numerical Solver & Use Error",
            "Cat. 1 (Code) & Cat. 8 (COU Calculation Verification)",
            "0.021 dec (RANS NIH GCI); 0.0083 dec (LES mesh); unit/setup errors in P5, P14",
            "Verify grid convergence specifically for hemolysis in high-shear tip/volute regions; enforce strict Use Error checks on units and constants.",
        ],
    ],
    caption="Table 4. Risk-informed mapping of quantified blood-damage uncertainty sources onto ASME V&V 40-2018 credibility factors [4], ASME VVUQ 40.1-2026 [5], and FDA (2023) credibility evidence categories [3].",
    footnote="Abbreviations: Cat., FDA credibility evidence category; COU, Context of Use; QoI, Quantity of Interest; RANS, Reynolds-averaged Navier–Stokes; RIH, relative hemolysis index; UQ, uncertainty quantification.",
)

# Figure Legends
add_heading(doc, "Figure Legends", level=1)
legends = [
    "Figure 1. (a) Interlaboratory modeling bias log10(fHb_CFD / fHb_Exp) across the six valid fHb-reporting participants in Ponnaluri et al. [10], showing >2 decades spread among submissions sharing k-ω SST. (b) Mean interlaboratory coefficient of variation (CV) across C1–C4 and C6 for absolute fHb versus relative indices RIH1 and RIH2.",
    "Figure 2. Condition-by-condition profiles (C1–C6) comparing experimental measurements against CFD predictions in Ponnaluri et al. [10] for (a) absolute fHb (log scale), (b) RIH1 (fHb/fHb5), and (c) RIH2 (MIH/MIH5).",
    "Figure 3. (a) Exact 3-way ANOVA variance decomposition of the balanced N = 81 factorial dataset extracted from Yu et al. [12]. (b) Two-tier cross-study GUM standard uncertainty hierarchy (u_log10 in decades, with nominal 95% expanded factors 10^(2u)).",
    "Figure 4. (a) Dual-benchmark comparison of experimental interlaboratory CV in the FDA nozzle [7] versus interlaboratory CFD CV in the FDA blood pump [10]. (b) Illustrative 10,000-sample Monte Carlo sensitivity propagation on FDA PIV blade-passage velocity fields across C1–C6 under Regimes A, B, and C.",
]
for lg in legends:
    doc.add_paragraph(lg)

doc.save("submission_Artificial_Organs/Main_Manuscript.docx")

# Compute accurate word counts (main body vs. total document)
body_words = 0
in_body = False
for p in doc.paragraphs:
    if p.text.strip() == "1. Introduction":
        in_body = True
    elif p.text.strip() == "Acknowledgments and Funding":
        in_body = False
    if in_body:
        body_words += len(p.text.split())
p_words = sum(len(p.text.split()) for p in doc.paragraphs)
t_words = sum(len(c.text.split()) for t in doc.tables for r in t.rows for c in r.cells)
total_words = p_words + t_words

# ==============================================================================
# 2. TITLE PAGE (Title_Page.docx) - Includes Word Count & No Abbreviations in Title
# ==============================================================================
tp = init_doc()
p_type = tp.add_paragraph("Article Type: Main Text")
p_type.runs[0].italic = True

p_title = tp.add_paragraph()
r_t = p_title.add_run(FULL_TITLE)
r_t.bold = True
r_t.font.size = Pt(15)

tp.add_paragraph(f"Running Title: {RUNNING_TITLE}")
tp.add_paragraph(f"Word Count: {body_words} words (main text body; {total_words} words including abstract, references, tables, and legends)")
tp.add_paragraph()
tp.add_paragraph("Author: [Your Full Name], MS/PhD [Replace with your degree]")
tp.add_paragraph("Affiliation: Independent Researcher / [Optional: City, State, Country]")
tp.add_paragraph("Corresponding Author Email: [your.email@example.com]")
tp.add_paragraph("ORCID: [https://orcid.org/0000-0000-0000-0000]")
tp.add_paragraph()

add_heading(tp, "Declarations", level=2)
tp.add_paragraph(
    "Acknowledgments and Funding: This research received no external funding from public, commercial, or not-for-profit sectors. The author thanks the U.S. FDA Office of Science and Engineering Laboratories (OSEL) for making the benchmark blood pump datasets publicly available."
)
tp.add_paragraph(
    "Author Contributions: [Your Initials]: Concept and design, data collection and extraction, statistics and Monte Carlo propagation, data analysis and interpretation, drafting article, critical revision of article, and approval of article."
)
tp.add_paragraph("Conflict of Interest: The author declares no conflict of interest.")
tp.add_paragraph(
    "AI-Assisted Tool Disclosure: During manuscript preparation, the author used Gemini (Google) for Python script structuring and English language editing. The tool did not determine the key arguments or conclusions; the author independently verified all data, calculations, and citations against the primary sources and takes full responsibility for the work."
)
tp.add_paragraph(
    "Data Availability Statement: All benchmark experimental and interlaboratory datasets analyzed in this study are publicly available through the U.S. FDA Office of Science and Engineering Laboratories (OSEL) repository (https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks) and the open-source companion repository (https://github.com/destinYU006/fda-pump-hemolysis-uq-vv40)."
)
tp.save("submission_Artificial_Organs/Title_Page.docx")

# ==============================================================================
# 3. COVER LETTER (Cover_Letter.docx)
# ==============================================================================
cl = init_doc()
cl.add_paragraph("December 15, 2026")
cl.add_paragraph("To the Editor-in-Chief,\nArtificial Organs")
cl.add_paragraph(f'Subject: Submission of Main Text: "{FULL_TITLE}"')
cl.add_paragraph("Dear Editor-in-Chief,")
cl.add_paragraph(
    f'Please find enclosed our manuscript entitled "{FULL_TITLE}" for consideration as a Main Text article in Artificial Organs.'
)
cl.add_paragraph(
    "Artificial Organs has published many of the core blood-damage and FDA benchmark studies analyzed here, including Zhang et al. (2011), Herbertson et al. (2015), Yu et al. (2017), Good and Manning (2020), and Lommel et al. (2025). Following the 2023 FDA CM&S credibility guidance and ASME VVUQ 40.1-2026 alongside ASME V&V 40-2018, device sponsors and reviewers need quantitative bounds to assign rigor across the 13 V&V 40 credibility factors for rotary blood pumps. The FDA blinded blood pump study (Ponnaluri et al., 2023) reported three- to four-order-of-magnitude scatter in hemolysis predictions, yet no common error budget has compared hemolysis formulations, power-law constants, viscous versus turbulent scalar stress definitions, blood viscosity, mesh refinement, and inlet boundary conditions on a single logarithmic scale."
)
cl.add_paragraph(
    "To address that gap, we report (i) a pixel-calibrated digitization and confounding audit of the FDA blinded pump dataset, (ii) an orthogonal 3-way ANOVA variance decomposition, (iii) a two-tier GUM logarithmic uncertainty hierarchy across eight benchmarks incorporating FDA nozzle experimental comparators, (iv) an illustrative 10,000-sample Monte Carlo sensitivity propagation on the official FDA PIV blade-passage velocity fields, and (v) a direct mapping of those bounds onto ASME V&V 40-2018 credibility factors, ASME VVUQ 40.1-2026 worst-case/relative Contexts of Use, and the eight FDA credibility evidence categories (Table 4). Should the Editorial Board prefer a shorter format, we are happy for the paper to be considered under Thoughts and Progress."
)
cl.add_paragraph(
    "This manuscript is original, has not been published elsewhere, and is not under consideration at another journal. The author declares no conflict of interest and received no external funding."
)
cl.add_paragraph(
    "Thank you for your consideration.\n\nSincerely,\n[Your Full Name]\n[Your Email]\n[City, State, Country]"
)
cl.save("submission_Artificial_Organs/Cover_Letter.docx")

# ==============================================================================
# 4. GRAPHICAL ABSTRACT PPTX (Graphical_Abstract.pptx)
#    Required: separate PPTX, <= 80 words / <= 3 sentences, title, authors (*),
#    figure <= 50mm x 60mm (or legible TOC card)
# ==============================================================================
prs = Presentation()
prs.slide_width = PptInches(10)
prs.slide_height = PptInches(5.625)
slide = prs.slides.add_slide(prs.slide_layouts[6])

tb_title = slide.shapes.add_textbox(PptInches(0.4), PptInches(0.25), PptInches(9.2), PptInches(0.9))
tf = tb_title.text_frame
tf.word_wrap = True
p0 = tf.paragraphs[0]
r0 = p0.add_run()
r0.text = FULL_TITLE
r0.font.bold = True
r0.font.size = PptPt(16)
p1 = tf.add_paragraph()
r1 = p1.add_run()
r1.text = "[Your Full Name]*"
r1.font.size = PptPt(12)

ga_summary = (
    "Interlaboratory blood-pump hemolysis predictions span up to 10,054×, with 94.0% of variance between laboratories. "
    "Orthogonal ANOVA shows hemolysis formulation (54.0%) and power-law constants (30.2%) dominate numerical mesh or boundary sensitivities (35–250× gap). "
    "Relative normalization (RIH) and locked porcine constants cut logarithmic uncertainty by 5–6× under ASME V&V 40."
)
assert len(ga_summary.split()) <= 80, f"Graphical abstract summary > 80 words: {len(ga_summary.split())}"

tb_sum = slide.shapes.add_textbox(PptInches(0.4), PptInches(1.25), PptInches(4.3), PptInches(3.8))
tf_s = tb_sum.text_frame
tf_s.word_wrap = True
ps = tf_s.paragraphs[0]
rs = ps.add_run()
rs.text = ga_summary
rs.font.size = PptPt(13)

slide.shapes.add_picture(
    "submission_Artificial_Organs/Figures/Figure_3.png",
    PptInches(4.9),
    PptInches(1.25),
    width=PptInches(4.7),
)
prs.save("submission_Artificial_Organs/Graphical_Abstract.pptx")

# ==============================================================================
# 5. AUTOMATED QUALITY, AUTHOR-GUIDELINES & VANCOUVER CITATION AUDIT
# ==============================================================================
abs_word_count = sum(len((lbl + txt).split()) for lbl, txt in abs_parts)
print(f"Structured Abstract word count: {abs_word_count} words (Main Text limit <= 250)")
assert abs_word_count <= 250, f"Abstract too long: {abs_word_count}"
print(f"Main body word count: {body_words} words | Total document: {total_words} words (Main Text limit <= 4500)")
assert body_words <= 4500, f"Main body too long: {body_words}"
print(f"Running Title length: {len(RUNNING_TITLE)} chars (limit < 40)")
print(f"Graphical Abstract summary: {len(ga_summary.split())} words (limit <= 80)")

abs_full = " ".join(txt for _, txt in abs_parts)
assert not re.search(r"\[\d+", abs_full), "Found bracketed citation in Abstract!"

ordered_chunks = []
for block in doc.element.body:
    tag = block.tag.split("}")[-1]
    if tag == "p":
        t = "".join(block.itertext())
        if t.strip() == "References":
            break
        ordered_chunks.append(t)
    elif tag == "tbl":
        ordered_chunks.append(" ".join(block.itertext()))

full_pre_ref = "\n".join(ordered_chunks)
for doc_name, d_obj in [("Title_Page", tp), ("Main_Manuscript", doc), ("Cover_Letter", cl)]:
    all_txt = "\n".join("".join(b.itertext()) for b in d_obj.element.body)
    assert "\u2014" not in all_txt, f"Found em-dash in {doc_name}!"

BANNED_AI_WORDS = [
    "operationalize", "operationalizing", "ecosystem", "blueprint", "actionable",
    "pivotal", "crucial", "underscore", "underscoring", "delve", "showcase",
    "showcasing", "tapestry", "testament", "landscape", "furthermore", "moreover",
    "notably", "importantly", "groundbreaking", "paramount", "paves the way",
]
lower_body = full_pre_ref.lower()
for bw in BANNED_AI_WORDS:
    assert bw not in lower_body, f"Banned AI tell '{bw}' still present in manuscript body!"

assert lower_body.count("rather than") == 0, "Found 'rather than'!"

seen_order = []
for m in re.finditer(r"\[(\d+(?:[,\u2013\-]\s*\d+)*)\]", full_pre_ref):
    inner = m.group(1)
    for part in inner.split(","):
        part = part.strip()
        if "\u2013" in part or "-" in part:
            sep = "\u2013" if "\u2013" in part else "-"
            a, b = [int(x) for x in part.split(sep)]
            nums = list(range(a, b + 1))
        else:
            nums = [int(part)]
        for n in nums:
            if n not in seen_order:
                seen_order.append(n)

expected = list(range(1, len(refs) + 1))
print(f"First-appearance citation sequence ({len(seen_order)}/{len(refs)}): {seen_order}")
assert seen_order == expected, f"Vancouver citation order mismatch! Got {seen_order} vs {expected}"
print("Generated and verified Title_Page.docx, Main_Manuscript.docx, Cover_Letter.docx, and Graphical_Abstract.pptx successfully.")
