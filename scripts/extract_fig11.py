import pymupdf

doc = pymupdf.open("data/fda_benchmarks/Blood Pump/Publications/Ponnaluri_et_al_2022.pdf")
page = doc[13]
for im in page.get_images(full=True):
    xref = im[0]
    info = doc.extract_image(xref)
    w, h, ext = info["width"], info["height"], info["ext"]
    print(f"xref={xref}, {w}x{h}, ext={ext}")
    with open(f"scratch_fig_{xref}.{ext}", "wb") as f:
        f.write(info["image"])
