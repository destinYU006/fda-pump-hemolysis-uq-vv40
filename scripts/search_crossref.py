import json
import urllib.request
import urllib.parse

QUERIES = [
    "Results of the Interlaboratory Computational Fluid Dynamics Study of the FDA Benchmark Blood Pump Ponnaluri",
    "FDA Benchmark Medical Device Flow Models for CFD Validation Malinauskas",
    "Inter-Laboratory Characterization of the Velocity Field in the FDA Blood Pump Model Hariharan",
    "Computational fluid dynamics simulating of the FDA benchmark blood pump with different coefficient sets Onder",
    "Computational modeling of the Food and Drug Administration's benchmark centrifugal blood pump Good Manning",
    "Evaluation of Eulerian and Lagrangian models for hemolysis estimation Taskin",
    "Towards Robust Hemolysis Modeling with Uncertainty Quantification FDA blood pump",
    "Assessing Credibility of Computational Modeling through Verification and Validation FDA guidance",
    "ASME V&V 40 Assessing Credibility of Computational Modeling Medical Devices",
    "Large eddy simulation FDA benchmark centrifugal blood pump hemolysis",
    "scalar shear stress power law hemolysis FDA benchmark blood pump",
    "Normalized index of hemolysis FDA centrifugal blood pump CFD",
]

seen_dois = set()
results = []

for q in QUERIES:
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query": q, "rows": 3})
    req = urllib.request.Request(url, headers={"User-Agent": "NIWpaperResearch/1.0 (mailto:research@example.com)"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for item in data["message"]["items"]:
            doi = item.get("DOI", "").lower()
            title = (item.get("title") or [""])[0]
            year = None
            for k in ["published-print", "published-online", "issued"]:
                if k in item and "date-parts" in item[k]:
                    year = item[k]["date-parts"][0][0]
                    break
            journal = (item.get("container-title") or [""])[0]
            authors = []
            for a in item.get("author", [])[:5]:
                authors.append(f"{a.get('family', '')}, {a.get('given', '')}".strip(", "))
            # Filter to relevant papers
            text_blob = (title + " " + journal).lower()
            if any(kw in text_blob for kw in ["fda", "blood pump", "hemolysis", "v&v", "credibility", "computational modeling"]):
                if doi and doi not in seen_dois:
                    seen_dois.add(doi)
                    results.append({
                        "doi": doi,
                        "year": year,
                        "title": title,
                        "journal": journal,
                        "authors": "; ".join(authors),
                        "volume": item.get("volume", ""),
                        "issue": item.get("issue", ""),
                        "page": item.get("page", ""),
                    })
    except Exception as e:
        print("Error for query:", q, e)

print(f"Found {len(results)} relevant verified DOIs:")
for i, r in enumerate(results, 1):
    print(f"{i:2d}. [{r['year']}] {r['title']} | {r['journal']} | DOI: {r['doi']}")

with open("data/crossref_candidates.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
