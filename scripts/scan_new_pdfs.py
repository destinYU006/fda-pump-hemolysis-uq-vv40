import os
import pymupdf

files = [
    "Good_2020_FDA_benchmark_centrifugal_blood_pump.pdf",
    "Quantifying_Experimental_2025.pdf",
    "aor.12871.pdf",
    "j.apm.2022.05.016.pdf",
    "mat.0000000000000996.pdf",
    "s10237-021-01482-0.pdf",
]

for fn in files:
    p = os.path.join("data/literature", fn)
    sz = os.path.getsize(p)
    if sz < 1000:
        print(f"=== {fn}: INVALID/EMPTY ({sz} bytes) ===")
        continue
    with open(p, "rb") as f:
        hdr = f.read(8)
    if not hdr.startswith(b"%PDF"):
        print(f"=== {fn}: NOT A PDF (starts with {hdr!r}, {sz} bytes) ===")
        continue
    doc = pymupdf.open(p)
    print(f"=== {fn}: VALID PDF ({len(doc)} pages, {sz//1024} KB) ===")
    for i, page in enumerate(doc):
        txt = page.get_text()
        hits = [
            l.strip() for l in txt.splitlines()
            if any(k in l.lower() for k in ["table ", "fig.", "figure ", "hemolysis", "mih", "nih", "fhb", "rih", "sobol", "variance", "uncertainty", "power-law", "power law"])
        ]
        if hits:
            print(f"  P.{i+1}:", " | ".join(hits[:4])[:180])
