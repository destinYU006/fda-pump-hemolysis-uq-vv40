"""Build complete Springer SNAPP submission package for Cardiovascular Engineering and Technology (CVET)."""

from pathlib import Path
import re
import shutil
import sys
from docx import Document
from docx.shared import Pt, Inches

ROOT = Path(r"C:\Users\destin-mini\.t3\projects\niw")
sys.path.insert(0, str(ROOT / "scripts"))
from build_aneurysm_docx import clean_for_word

RES_DIR = ROOT / "results" / "aneurysm_2015"
SUB_DIR = ROOT / "submission_CVET_Aneurysm"
FIG_DIR = SUB_DIR / "Figures"
SUB_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)

FULL_TITLE = (
    "Uncertainty Decomposition of Interlaboratory Intracranial Aneurysm Wall Shear Stress Predictions: "
    "A Two-Stage Mechanistic Mixed-Effects and REML-Shapley Re-analysis of the 2015 International CFD Challenge"
)
SHORT_TITLE = "Uncertainty Decomposition of Aneurysm CFD Predictions"
KEYWORDS = (
    "intracranial aneurysm; computational fluid dynamics; wall shear stress; "
    "uncertainty quantification; interlaboratory variability; linear mixed-effects model; "
    "Shapley decomposition; ASME V&V 40"
)


def init_doc() -> Document:
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11)
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
    return doc


def build_title_page() -> Path:
    doc = init_doc()
    doc.add_heading("Title Page", level=0)

    p = doc.add_paragraph()
    p.add_run("Article Type: ").bold = True
    p.add_run("Original Article")

    p = doc.add_paragraph()
    p.add_run("Full Title: ").bold = True
    p.add_run(FULL_TITLE)

    p = doc.add_paragraph()
    p.add_run("Running Title: ").bold = True
    p.add_run(SHORT_TITLE)

    doc.add_heading("Author Information", level=1)
    doc.add_paragraph("[Your Full Name], [Highest Degree, e.g., PhD or MS]")
    doc.add_paragraph("Affiliation: Independent Researcher, [City], [Country]")
    doc.add_paragraph("Corresponding Author Email: [your.personal.email@example.com]")
    doc.add_paragraph("ORCID: [https://orcid.org/0000-0000-0000-0000]")

    doc.add_heading("Statements and Declarations", level=1)
    decls = [
        ("Funding: ", "This research was conducted independently by the author in a personal capacity using publicly available benchmark data, with no external funding and no use of employer resources."),
        ("Competing Interests: ", "The author declares no competing financial or non-financial interests."),
        ("Ethics Approval and Consent to Participate: ", "Not applicable. This study is a secondary statistical re-analysis of a publicly available, anonymized computational benchmark dataset."),
        ("Data Availability: ", "The underlying benchmark dataset is publicly available via Figshare (DOI: 10.6084/m9.figshare.6383516). All processed tables and analysis scripts generated in this study are available from the corresponding author upon reasonable request."),
        ("Author Contributions: ", "[Your Initials]: Conceptualization, Methodology, Formal Analysis, Software, Visualization, Writing – Original Draft, Writing – Review & Editing."),
        ("Acknowledgments: ", "The author thanks the organizers and participating teams of the 2015 International Aneurysm CFD Challenge for making the benchmark dataset publicly available."),
    ]
    for k, v in decls:
        p = doc.add_paragraph()
        p.add_run(k).bold = True
        p.add_run(v)

    out = SUB_DIR / "Title_Page.docx"
    doc.save(out)
    return out


def build_cover_letter() -> Path:
    doc = init_doc()
    doc.add_paragraph("Date: [YYYY-MM-DD]")
    doc.add_paragraph("To: Editor-in-Chief\nCardiovascular Engineering and Technology\nSpringer / Biomedical Engineering Society")
    doc.add_paragraph("Subject: Manuscript Submission – Original Article")
    doc.add_paragraph("Dear Editor-in-Chief,")

    paras = [
        (
            f'Please find enclosed our manuscript entitled "{FULL_TITLE}" for consideration as an Original Article '
            "in Cardiovascular Engineering and Technology."
        ),
        (
            "In 2018, Cardiovascular Engineering and Technology published the landmark 2015 International Aneurysm CFD Challenge "
            "(Valen-Sendstad et al., 2018; 9(4):544–564), which documented wide inter-team scatter in predicted aneurysm wall shear "
            "stress (WSS) and showed that parent-artery normalization reduces semi-interquartile dispersion below +-30%. However, "
            "the quantitative partition between latent submission-level systematic bias and physical hemodynamic drivers, as well as "
            "the mechanical reason normalization fails to suppress all dispersion, remained unquantified."
        ),
        (
            "Using the public Challenge dataset (DOI: 10.6084/m9.figshare.6383516), we introduce a two-stage Restricted Maximum "
            "Likelihood (REML) mixed-effects and unified 100% REML-Shapley framework designed to avoid small-sample cluster-level "
            "overfitting across 26 quality-controlled submissions. After quantifying the parametric distortion caused by Submission 34 "
            "(previously noted by Valen-Sendstad et al.), our Stage 1 baseline shows that normalization increases recoverable anatomical "
            "signal fourfold (6.46% to 25.89% for Sac AWSS*) while reducing baseline submission ICC from 63.74% to 37.45%. Stage 2 "
            "reveals the underlying fluid mechanics: normalization cancels parent-vessel diameter scaling (p < 0.0001 to p = 0.9801), "
            "yet inflow rate Q (p <= 0.0003; 15.88% variance share in Sac AWSS*) and MCA outflow division (p <= 0.0002; 8.48%–13.70%) "
            "remain highly significant because sac shear scales super-linearly with flow rate while parent-artery Poiseuille WSS scales linearly."
        ),
        (
            "This study was conducted independently by the author in a personal capacity without institutional affiliation, external "
            "funding, or employer resources. We confirm that the manuscript is original, has not been published previously, and is not "
            "under consideration elsewhere. In accordance with Cardiovascular Engineering and Technology's double-blind peer-review "
            "policy, all identifying author details have been placed on a separate Title Page and removed from the blinded manuscript "
            "and file metadata. We wish to publish under the traditional subscription model."
        ),
        "Thank you for your time and consideration.",
    ]
    for text in paras:
        doc.add_paragraph(clean_for_word(text))

    doc.add_paragraph("Sincerely,\n[Your Full Name], [Degree]\nIndependent Researcher, [City], [Country]\n[your.personal.email@example.com]")
    out = SUB_DIR / "Cover_Letter.docx"
    doc.save(out)
    return out


def build_blinded_manuscript() -> Path:
    md_text = (RES_DIR / "Manuscript_Aneurysm_UQ.md").read_text(encoding="utf-8")

    doc = init_doc()
    # Clear identifying core properties for double-blind review
    doc.core_properties.author = ""
    doc.core_properties.last_modified_by = ""
    doc.core_properties.title = FULL_TITLE
    doc.core_properties.comments = ""

    lines = md_text.splitlines()
    i = 0
    in_refs = False
    while i < len(lines):
        line = lines[i].strip()
        if not line or line == "---":
            i += 1
            continue
        if line.startswith("# "):
            doc.add_heading(clean_for_word(line[2:]), level=0)
            p = doc.add_paragraph()
            p.add_run("Keywords: ").bold = True
            p.add_run(KEYWORDS)
        elif line.startswith("## "):
            heading = clean_for_word(line[3:])
            if heading == "References":
                doc.add_heading("Declarations", level=1)
                doc.add_paragraph("Funding: No funding was received for conducting this study.")
                doc.add_paragraph("Competing Interests: The author declares no competing financial or non-financial interests.")
                doc.add_paragraph("Ethics Approval: Not applicable (secondary analysis of public anonymized benchmark data).")
                doc.add_paragraph("Data Availability: Source data are publicly archived on Figshare (DOI: 10.6084/m9.figshare.6383516).")
                in_refs = True
            doc.add_heading(heading, level=1)
        elif line.startswith("### "):
            doc.add_heading(clean_for_word(line[4:]), level=2)
        elif line.startswith("|"):
            tbl_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            rows = []
            for tl in tbl_lines:
                cells = [clean_for_word(c.strip()) for c in tl.strip("|").split("|")]
                if all(re.fullmatch(r":?-+:?", c) for c in cells):
                    continue
                rows.append(cells)
            if rows:
                t = doc.add_table(rows=len(rows), cols=len(rows[0]))
                t.style = "Table Grid"
                for r_idx, r_vals in enumerate(rows):
                    for c_idx, val in enumerate(r_vals):
                        t.cell(r_idx, c_idx).text = val
            continue
        else:
            clean = clean_for_word(line)
            if in_refs:
                clean = re.sub(r"^(\d+)\.\s+", r"[\1] ", clean)
            doc.add_paragraph(clean)
        i += 1

    doc.add_heading("Figure Captions", level=1)
    captions = [
        "Figure 1. Case-by-case inter-submission dispersion across all five MCA aneurysm cases before and after parent-artery normalization for (A) sac-averaged WSS, (B) sac-maximum WSS, and (C) low shear area.",
        "Figure 2. (A) Leave-One-Team-Out (LOTO) sensitivity of Stage 1 Case-only REML total log-variance in log(Sac AWSS*). (B) Self-reported vs. organizer-integrated Sac AWSS, illustrating Submission 34's 2–3 order-of-magnitude post-processing discrepancy.",
        "Figure 3. (A) Stage 1 baseline REML variance components (zero submission-level df) comparing the full cohort (n = 130, 27 submissions) and QC-screened cohort excluding Submission 34 (n = 125, 26 submissions). (B) Stage 2 unified 100% REML Marginal-R² Shapley, latent submission ICC, and residual uncertainty budget (QC n = 125).",
        "Figure 4. (A) REML generalized least-squares scaling slopes (95% CI) for inflow rate log(Q), parent diameter log(D), and MCA outflow division across absolute and normalized WSS metrics. (B) Predictor significance (-log10 p from ML LRT; * denotes finite-sample Wald F p < 0.05) in the QC-screened cohort (n = 125, 26 submissions).",
    ]
    for cap in captions:
        doc.add_paragraph(cap)

    out = SUB_DIR / "Main_Manuscript_Blinded.docx"
    doc.save(out)
    return out


def main():
    for idx in range(1, 5):
        shutil.copy2(RES_DIR / f"Figure_{idx}.png", FIG_DIR / f"Figure_{idx}.png")
    tp = build_title_page()
    cl = build_cover_letter()
    mm = build_blinded_manuscript()
    print("Generated:", tp)
    print("Generated:", cl)
    print("Generated:", mm)


if __name__ == "__main__":
    main()
