import numpy as np
from PIL import Image

img = np.array(Image.open("scratch_fig_179.png").convert("RGB"))
H, W, _ = img.shape
print(f"Image size: W={W}, H={H}")

# Find horizontal black lines (axis borders) across the plot area
# A horizontal axis line spans at least 500 pixels of dark gray/black (R,G,B < 80)
dark = (img[:, :, 0] < 80) & (img[:, :, 1] < 80) & (img[:, :, 2] < 80)
row_counts = dark.sum(axis=1)
h_lines = np.where(row_counts > 500)[0]
print("Horizontal axis candidate rows:", h_lines)

# Find vertical black lines (left/right y-axes)
col_counts = dark.sum(axis=0)
v_lines = np.where(col_counts > 250)[0]
print("Vertical axis candidate cols:", v_lines)
