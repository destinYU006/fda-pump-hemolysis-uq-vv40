# Uncertainty Decomposition of Hemolysis Predictions for the FDA Benchmark Blood Pump with Nozzle Experimental Comparators Under ASME V&V40

Open-source datasets, Python statistical/Monte Carlo pipelines, 300 DPI figures, and final manuscript files for:

> **Uncertainty Decomposition of Hemolysis Predictions for the FDA Benchmark Blood Pump and Nozzle Experimental Comparators Under ASME V&V40**

## Repository Contents

- **`data/`**: Digitized and extracted benchmark tables (`ponnaluri2023_fig11_digitized.csv`, `ponnaluri2023_table3_metadata.csv`, `yu2017_table3.csv`, `bioeng2023_sensitivity_extracted.csv`, `consolidated_evidence_matrix.csv`, `NIWpaper_references.ris`).
  - *Note on FDA raw PIV grids*: Clone the official FDA OSEL repository into `data/fda_benchmarks/` (`https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks`) to re-run `scripts/piv_monte_carlo_uq.py`.
- **`scripts/`**: Reproducible Python pipelines:
  - `analyze_uncertainty.py` — Variance decomposition and confounding audit of Ponnaluri et al. (2023)
  - `run_full_synthesis.py` — Orthogonal 3-way ANOVA (Yu et al., 2017) and two-tier GUM uncertainty hierarchy (Figures 1–3)
  - `piv_monte_carlo_uq.py` — 10,000-sample Monte Carlo sensitivity propagation on FDA Quadrant-1 PIV velocity fields
  - `generate_fig4.py` — Dual-benchmark nozzle vs. pump CV comparison and PIV propagation plot (Figure 4)
  - `make_300dpi_figs.py` — Exports 300 DPI submission figures
  - `build_submission_docx.py` — Generates formatted `Title_Page.docx`, `Main_Manuscript.docx`, and `Cover_Letter.docx` with automated citation-order and prose audits
- **`results/`**: Summary CSV tables (`fhb_interlab_dispersion_by_condition.csv`, `yu2017_orthogonal_anova.csv`, `cross_study_gum_hierarchy.csv`, `piv_monte_carlo_summary.csv`) and figures.
- **`submission_Artificial_Organs/`**: Final submission package (`Main_Manuscript.docx`, `Title_Page.docx`, `Cover_Letter.docx`, `Figures/Figure_1.png`–`Figure_4.png`, and `Submission_Checklist_and_Reviewers.md`).

## Quick Reproduction

```bash
pip install numpy pandas scipy matplotlib openpyxl python-docx pillow
python scripts/analyze_uncertainty.py
python scripts/run_full_synthesis.py
python scripts/generate_fig4.py
python scripts/build_submission_docx.py
```

To also regenerate `results/piv_monte_carlo_summary.csv` from scratch:

```bash
git clone https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks.git data/fda_benchmarks
python scripts/piv_monte_carlo_uq.py
```
