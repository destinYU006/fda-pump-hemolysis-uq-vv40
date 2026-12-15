import os
import urllib.request

os.makedirs("data/literature", exist_ok=True)

TARGETS = [
    ("2026_arXiv_LES_FDAPump.pdf", "https://arxiv.org/pdf/2604.15869"),
    ("2025_Lommel_StressStrain_aor15002.pdf", "https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/aor.15002"),
    ("2025_OptimizedFDAPump_abme.pdf", "https://link.springer.com/content/pdf/10.1007/s10439-025-03834-8.pdf"),
    ("2023_Bioeng_InletBC_LES.pdf", "https://www.mdpi.com/2306-5354/10/2/274/pdf"),
    ("2021_JTM_LowFlow_Hemolysis.pdf", "https://translational-medicine.biomedcentral.com/track/pdf/10.1186/s12967-020-02599-z"),
    ("2019_Morrison_PMC6493688_Credibility.pdf", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6493688/pdf/mat-65-349.pdf"),
    ("2025_UncertaintyAware_cnm70040.pdf", "https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/cnm.70040"),
    ("2025_QuantifyingExpVar_abme.pdf", "https://link.springer.com/content/pdf/10.1007/s10439-025-03786-z.pdf"),
    ("2026_GoodinTaskin_VVUQ_BloodPump.pdf", "https://link.springer.com/content/pdf/10.1007/978-3-032-09180-2_18.pdf"),
    ("2020_GoodManning_FDAPump_aor13643.pdf", "https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/aor.13643"),
    ("2017_Yu_ReviewHemolysis_aor12871.pdf", "https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/aor.12871"),
]

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

for fname, url in TARGETS:
    out_path = os.path.join("data/literature", fname)
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read()
        if data[:4] == b"%PDF":
            with open(out_path, "wb") as f:
                f.write(data)
            print(f"[OK]   {fname} ({len(data)//1024} KB)")
        else:
            print(f"[HTML] {fname} (got non-PDF, {len(data)} bytes from {url})")
    except Exception as e:
        print(f"[FAIL] {fname}: {e}")
