import json
import time
import urllib.request

with open("data/openalex_candidates.json", "r", encoding="utf-8") as f:
    candidates = json.load(f)

# Keep papers directly relevant to:
# 1. FDA benchmark blood pump / centrifugal blood pump hemolysis & CFD
# 2. Hemolysis modeling & UQ (power-law, scalar stress, stochastic/MCMC, Eulerian/Lagrangian)
# 3. ASME V&V 40 / FDA CM&S credibility in blood-contacting / cardiovascular devices
EXCLUDE_KEYWORDS = [
    "pedicle screw", "biopharmaceutical", "bologna biomechanical",
    "trauma devices", "korean society", "bioactive materials"
]

selected = []
for c in candidates:
    t = c["title"].lower()
    j = (c["journal"] or "").lower()
    if any(ek in t or ek in j for ek in EXCLUDE_KEYWORDS):
        continue
    selected.append(c)

print(f"Selected {len(selected)} core papers for NIWpaper. Fetching full metadata...")

ris_entries = []
for i, c in enumerate(selected, 1):
    doi = c["doi"]
    if not doi:
        continue
    # Fetch full OpenAlex work by DOI for biblio (volume, issue, pages) and all authors
    url = f"https://api.openalex.org/works/https://doi.org/{doi}"
    req = urllib.request.Request(url, headers={"User-Agent": "NIWpaperResearch/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            w = json.loads(resp.read().decode("utf-8"))
        lines = ["TY  - JOUR"]
        lines.append(f"TI  - {w.get('title', c['title'])}")
        for a in w.get("authorships", []):
            name = (a.get("author") or {}).get("display_name")
            if name:
                # Format as Last, First if possible
                parts = name.strip().split()
                if len(parts) >= 2:
                    lines.append(f"AU  - {parts[-1]}, {' '.join(parts[:-1])}")
                else:
                    lines.append(f"AU  - {name}")
        if w.get("publication_year"):
            lines.append(f"PY  - {w['publication_year']}")
        loc = w.get("primary_location") or {}
        src = (loc.get("source") or {}).get("display_name") or c["journal"]
        if src:
            lines.append(f"JO  - {src}")
        bib = w.get("biblio") or {}
        if bib.get("volume"):
            lines.append(f"VL  - {bib['volume']}")
        if bib.get("issue"):
            lines.append(f"IS  - {bib['issue']}")
        if bib.get("first_page"):
            lines.append(f"SP  - {bib['first_page']}")
        if bib.get("last_page"):
            lines.append(f"EP  - {bib['last_page']}")
        lines.append(f"DO  - {doi}")
        oa_url = (w.get("open_access") or {}).get("oa_url")
        if oa_url:
            lines.append(f"UR  - {oa_url}")
        else:
            lines.append(f"UR  - https://doi.org/{doi}")
        lines.append("KW  - NIWpaper")
        lines.append("ER  - ")
        ris_entries.append("\n".join(lines))
        time.sleep(0.1)
    except Exception as e:
        print(f"  Skipped {doi}: {e}")

with open("data/NIWpaper_references.ris", "w", encoding="utf-8") as f:
    f.write("\n\n".join(ris_entries) + "\n")

print(f"Wrote {len(ris_entries)} full RIS records to data/NIWpaper_references.ris")
