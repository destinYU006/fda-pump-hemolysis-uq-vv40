# *Artificial Organs* (Wiley ScholarOne) 投稿检查清单与字段速查（已对齐最新 V&V 40 / VVUQ 40.1-2026 体系）

所有投稿文件已打包在 [submission_Artificial_Organs](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs) 文件夹中：

## 1. 待上传文件清单
1. **Title Page**：[Title_Page.docx](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs/Title_Page.docx) *(上传前请把 `[Your Full Name]`、`[your.email@example.com]`、`[ORCID]` 替换成你的真实信息)*
2. **Main Document（正文 + Table 1–Table 4 + Vancouver 顺序引用 `[1]`–`[25]` + 图注）**：[Main_Manuscript.docx](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs/Main_Manuscript.docx)
   - 已对齐现行标准体系：**ASME V&V 40-2018**（现隶属 **ASME VVUQ 40** 委员会）、2026 年最新配套技术报告 **ASME VVUQ 40.1-2026**（相对排序/最恶劣工况识别 COU 范式）、**FDA 最终版 CM&S 可信度指南（2023，9 步流程与 8 类可信度证据）**，以及 2026 年血泵 VVUQ 专章（Goodin & Taskin, 2026），并在正文中新增 **Table 4**（定量不确定度向 V&V 40 13 项可信度因子及 FDA 8 类证据的逐项映射表）。
3. **Cover Letter**：[Cover_Letter.docx](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs/Cover_Letter.docx) *(上传前请替换末尾署名与邮箱)*
4. **4 张 300 DPI 高清图**：
   - [Figure_1.png](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs/Figures/Figure_1.png)
   - [Figure_2.png](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs/Figures/Figure_2.png)
   - [Figure_3.png](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs/Figures/Figure_3.png)
   - [Figure_4.png](file:///C:/Users/destin-mini/.t3/projects/niw/submission_Artificial_Organs/Figures/Figure_4.png)

---

## 2. ScholarOne 系统字段直接复制

- **Article Type**: `Original Article`
- **Full Title**: `Uncertainty Decomposition of Hemolysis Predictions for the FDA Benchmark Blood Pump with Nozzle Experimental Comparators Under ASME V&V40`
- **Running Title**: `Uncertainty Decomposition of FDA Hemolysis Models`
- **Keywords**: `FDA benchmark blood pump; FDA nozzle; hemolysis; uncertainty decomposition; GUM; ASME V&V 40; ASME VVUQ 40.1; computational fluid dynamics`
- **Structured Abstract（无引用括号，≤ 300 词，已去 AI 痕迹，可直接粘贴至 ScholarOne 摘要框）**:
  - **Background:** Computational fluid dynamics (CFD) is used in preclinical evaluations of blood-contacting medical devices under ASME V&V 40-2018, ASME VVUQ 40.1-2026, and the 2023 FDA credibility guidance. Even so, interlaboratory hemolysis predictions for the FDA benchmark centrifugal blood pump differ by three to four orders of magnitude.
  - **Methods:** We built a logarithmic uncertainty budget (u_log10 in decades) modeled on the Guide to the Expression of Uncertainty in Measurement (GUM) across eight peer-reviewed studies covering the FDA blood pump, FDA nozzle experimental comparators, factorial rheometry, polynomial-chaos CFD, and mesh benchmarks. We also ran an illustrative 10,000-sample Monte Carlo sensitivity propagation on official FDA Particle Image Velocimetry (PIV) blade-passage velocity fields (6,297–6,441 nodes per condition C1–C6).
  - **Results:** In the blinded pump dataset, interlaboratory differences accounted for 94.0% of total log10(fHb) variance (overall SD = 1.333 decades; condition-level nominal 95% factors 482×–1,146×), compared with 2.0% from operating conditions. One-way regression on turbulence model (R² = 70.5%) was confounded: submissions sharing k-ω SST spanned 2.2 decades (0.87× to 135.59× experimental mean). Three-way ANOVA on balanced factorial data (N = 81) attributed 54.0% of variance to hemolysis formulation, 30.2% to power-law constants, and 3.6% to scalar stress definition. Relative indices (RIH1, RIH2) lowered mean interlaboratory CV from 210.2% to 63.3%–84.2% (pooled log10 SD = 0.350 decades), matching absolute in vitro nozzle interlaboratory scatter (54%–85% CV). In PIV Monte Carlo propagation, locking porcine constants (0.137–0.153 decades) or normalizing to RIH (0.099–0.121 decades) reduced u_log10 by 5–6× relative to unconstrained constants (0.650–0.738 decades).
  - **Conclusions:** Under ASME V&V 40, VVUQ 40.1-2026, and FDA credibility categories, submissions should replace uncalibrated absolute fHb endpoints with relative or worst-case ranking Contexts of Use (RIH), lock species-matched constants and viscous stress invariants, and separate baseline calibration from off-design validation.
- **Funding**: `None`
- **Conflict of Interest**: `The author declares no conflict of interest.`
- **Publication Option（录用后选择）**: 选择 **`Subscription`**（**$0 版面费**），切勿误选 Open Access。

---

## 3. 推荐审稿人（Suggested Reviewers，系统通常要求填 3–5 位）

*注：请在 ScholarOne 提交前，从对应论文 PDF 首页或机构官网核对并复制每位学者当前的官方邮箱：*

1. **Keefe B. Manning, PhD** — Pennsylvania State University（`Good & Manning 2020`、`Ponnaluri 2023`、`Mantegazza 2023` 资深作者，长期在 *Artificial Organs* 发表 FDA 血泵验证研究）
2. **Bryan C. Good, PhD** — University of Tennessee / Penn State（`Good & Manning 2020` 第一作者，熟悉 FDA 血泵网格收敛与溶血建模）
3. **Brent A. Craven, PhD** — U.S. FDA / OSEL（`Ponnaluri 2023` 通讯作者，FDA 血泵基准与 V&V 40 应用负责人）
4. **M. Ertan Taskin, PhD** 或 **Mark S. Goodin**（`Taskin 2012`、`Morrison 2019`、`Goodin & Taskin 2026` 作者，ASME VVUQ 40 血泵可信度评估一线专家）
5. **Gábor Janiga, Dr.-Ing.** 或 **Dominique Thévenin, Prof.** — Otto-von-Guericke-Universität Magdeburg（`Yu et al. 2017` 通讯作者，发过 *Artificial Organs* 溶血模型正交对比研究）
