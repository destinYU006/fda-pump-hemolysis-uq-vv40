import json
import time
import urllib.request
import urllib.parse

QUERIES = [
    "FDA benchmark blood pump hemolysis CFD",
    "Interlaboratory Computational Fluid Dynamics Study FDA Benchmark Blood Pump Ponnaluri",
    "FDA benchmark centrifugal blood pump scalar shear stress power law",
    "FDA benchmark centrifugal blood pump large eddy simulation hemolysis",
    "FDA benchmark blood pump uncertainty quantification hemolysis",
    "Evaluation of Eulerian and Lagrangian models for hemolysis estimation Taskin",
    "FDA Benchmark Medical Device Flow Models for CFD Validation Malinauskas",
    "ASME V&V 40 credibility computational modeling medical devices",
]

seen_dois = set()
results = []

for q in QUERIES:
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "search": q,
        "per-page": 8,
        "select": "id,doi,title,publication_year,primary_location,authorships,open_access,cited_by_count"
    })
    req = urllib.request.Request(url, headers={"User-Agent": "NIWpaperResearch/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for w in data.get("results", []):
            doi = (w.get("doi") or "").replace("https://doi.org/", "").lower()
            title = w.get("title") or ""
            year = w.get("publication_year")
            loc = w.get("primary_location") or {}
            src = (loc.get("source") or {}).get("display_name") or ""
            oa_url = (w.get("open_access") or {}).get("oa_url") or ""
            authors = []
            for a in (w.get("authorships") or [])[:6]:
                name = (a.get("author") or {}).get("display_name") or ""
                if name:
                    authors.append(name)
            t_low = title.lower()
            if any(k in t_low for k in ["fda", "blood pump", "hemolysis", "v&v", "credibility", "benchmark"]):
                key = doi if doi else title.lower()
                if key not in seen_dois:
                    seen_dois.add(key)
                    results.append({
                        "doi": doi,
                        "year": year,
                        "title": title,
                        "journal": src,
                        "authors": "; ".join(authors),
                        "cited_by": w.get("cited_by_count", 0),
                        "oa_url": oa_url,
                    })
        time.sleep(0.2)
    except Exception as e:
        print("Error:", q, e)

results.sort(key=lambda x: (x["year"] or 0, x["cited_by"]), reverse=True)
print(f"Found {len(results)} unique verified papers from OpenAlex:")
for i, r in enumerate(results, 1):
    print(f"{i:2d}. [{r['year']}] (cited={r['cited_by']}) {r['title']} | {r['journal']} | DOI={r['doi']} | OA={'YES' if r['oa_url'] else 'no'}")

with open("data/openalex_candidates.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
