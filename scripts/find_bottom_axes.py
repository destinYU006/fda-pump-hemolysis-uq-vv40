import numpy as np
from PIL import Image

img = np.array(Image.open("scratch_fig_179.png").convert("RGB"))

# Find bottom axis of each panel by looking at row darkness (gray or black) across x=120..950
non_white_row = ((img[:, 120:950, 0] < 180) & (img[:, 120:950, 1] < 180) & (img[:, 120:950, 2] < 180)).sum(axis=1)
for label, y0, y1 in [("a_bot", 480, 560), ("b_bot", 980, 1070), ("c_bot", 1490, 1580)]:
    rows = np.where(non_white_row[y0:y1] > 700)[0] + y0
    print(f"{label}: {rows}")

# Legend row 2 (y=28..50)
for y in range(28, 52):
    cols = []
    for x in [154, 319, 483, 648]:
        r, g, b = img[y, x]
        if not (r > 230 and g > 230 and b > 230):
            cols.append((x, (int(r), int(g), int(b))))
    if len(cols) == 4:
        print(f"y={y}: {cols}")
