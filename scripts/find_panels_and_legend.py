import numpy as np
from PIL import Image

img = np.array(Image.open("scratch_fig_179.png").convert("RGB"))
H, W, _ = img.shape

# Check rows near 60-1580 for horizontal box lines (spanning x=100..900)
dark = (img[:, :, 0] < 80) & (img[:, :, 1] < 80) & (img[:, :, 2] < 80)
box_rows = np.where(dark[:, 130:940].sum(axis=1) > 700)[0]
print("Box horizontal lines (y):", box_rows)

# Check columns for vertical box lines in each panel
for name, (y0, y1) in [("a", (70, 500)), ("b", (585, 1015)), ("c", (1096, 1525))]:
    vcols = np.where(dark[y0:y1, :].sum(axis=0) > (y1 - y0) * 0.8)[0]
    print(f"Panel {name} vertical box lines (x):", vcols)

# Find legend swatches (y < 65)
# Look for contiguous colored blocks in legend rows
non_white = ~((img[:65, :, 0] > 235) & (img[:65, :, 1] > 235) & (img[:65, :, 2] > 235))
for y in [16, 40]:
    print(f"Row {y} colored segments:")
    in_seg = False
    start = 0
    for x in range(100, 900):
        # check if pixel is non-white and non-black
        r, g, b = img[y, x]
        is_col = (not (r > 230 and g > 230 and b > 230)) and (not (r < 70 and g < 70 and b < 70))
        if is_col and not in_seg:
            in_seg = True
            start = x
        elif not is_col and in_seg:
            in_seg = False
            if x - start >= 6:
                mid = (start + x) // 2
                print(f"  x=[{start},{x}] RGB={tuple(int(v) for v in img[y, mid])}")
