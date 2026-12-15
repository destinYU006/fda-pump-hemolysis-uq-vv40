import re
import pymupdf
import pandas as pd

doc = pymupdf.open("data/literature/aor.12871.pdf")
txt = doc[10].get_text()  # Page 11

# Parse Table 3 lines after "TABLE 3."
lines = [l.strip() for l in txt.splitlines() if l.strip()]
start_idx = next(i for i, l in enumerate(lines) if l.startswith("Exp"))

# In Table 3, each entry is: Model (A, C, D, F, G), Params (HO, ZT, GW, —), Stress (sb, sp, svm, —), and 3 numbers (250, 600, 1000 s^-1)
# Let's parse cleanly using regex / token stream
tokens = lines[start_idx:]
# Stop at "A REVIEW OF HEMOLYSIS"
end_idx = next((i for i, l in enumerate(tokens) if "A REVIEW OF HEMOLYSIS" in l), len(tokens))
tokens = tokens[:end_idx]

rows = []
i = 0
while i < len(tokens):
    tok = tokens[i]
    if tok == "Exp":
        rows.append({"model": "Exp", "params": "Exp", "stress": "Exp", "sr_250": float(tokens[i+1]), "sr_600": float(tokens[i+2]), "sr_1000": float(tokens[i+3])})
        i += 4
    elif tok in {"A", "C", "D", "F", "G"}:
        model = tok
        # next is params or "—"
        p = tokens[i+1].replace("—", "None")
        s = tokens[i+2].replace("1 ", "").replace("—", "None").strip()
        # normalize stress names
        if "sb" in s: s = "sb"
        elif "sp" in s: s = "sp"
        elif "svm" in s: s = "svm"
        v1, v2, v3 = float(tokens[i+3]), float(tokens[i+4]), float(tokens[i+5])
        rows.append({"model": model, "params": p, "stress": s, "sr_250": v1, "sr_600": v2, "sr_1000": v3})
        i += 6
    else:
        i += 1

df = pd.DataFrame(rows)
df.to_csv("data/yu2017_table3.csv", index=False)
print(f"Extracted {len(df)} rows from Yu 2017 Table 3:")
print(df.head(10).to_string(index=False))
