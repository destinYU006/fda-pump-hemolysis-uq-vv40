import numpy as np
import pandas as pd
from PIL import Image

img = np.array(Image.open("scratch_fig_179.png").convert("RGB"), dtype=float)

LEGEND = {
    "Experiments": np.array([131, 131, 131]),
    "P1": np.array([0, 95, 255]),
    "P2": np.array([56, 180, 212]),
    "P3s": np.array([0, 183, 82]),
    "P4": np.array([243, 215, 29]),
    "P5": np.array([237, 125, 47]),
    "P11": np.array([232, 19, 34]),
    "P14": np.array([220, 87, 220]),
    "P23": np.array([177, 0, 106]),
}

PANELS = [
    {"name": "fHb", "y_top": 67, "y_bot": 493, "scale": "log", "ymin": 0.1, "ymax": 10000.0},
    {"name": "RIH1", "y_top": 582, "y_bot": 1005, "scale": "lin", "ymin": 0.0, "ymax": 7.0},
    {"name": "RIH2", "y_top": 1093, "y_bot": 1517, "scale": "lin", "ymin": 0.0, "ymax": 7.0},
]

# X-boundaries of the 6 test conditions (evenly spaced between x_left=109 and x_right=959)
x_left, x_right = 109, 959
cond_width = (x_right - x_left) / 6.0

def y_to_val(y, panel):
    frac = (panel["y_bot"] - y) / (panel["y_bot"] - panel["y_top"])
    if panel["scale"] == "log":
        log_min = np.log10(panel["ymin"])
        log_max = np.log10(panel["ymax"])
        return 10.0 ** (log_min + frac * (log_max - log_min))
    else:
        return panel["ymin"] + frac * (panel["ymax"] - panel["ymin"])

rows = []
for p in PANELS:
    y0, y1 = p["y_top"] + 2, p["y_bot"] - 2
    sub = img[y0:y1, :, :]  # shape (h, W, 3)

    for cond in range(1, 7):
        cx0 = int(round(x_left + (cond - 1) * cond_width)) + 2
        cx1 = int(round(x_left + cond * cond_width)) - 2

        # For each column x in [cx0, cx1], find which legend color dominates near the bottom (just above y_bot)
        # Wait: some bars in log plot might be < 0.1? No, all visible bars are > 0.1.
        # Scan each x column for pixels matching any legend color
        col_matches = {}
        for x in range(cx0, cx1):
            col = sub[:, x, :]  # (h, 3)
            # Exclude near-white and near-black
            is_bg_or_line = ((col[:, 0] > 230) & (col[:, 1] > 230) & (col[:, 2] > 230)) | (
                (col[:, 0] < 70) & (col[:, 1] < 70) & (col[:, 2] < 70)
            )
            valid_idx = np.where(~is_bg_or_line)[0]
            if len(valid_idx) < 3:
                continue
            valid_px = col[valid_idx]
            # Find closest legend color to median valid pixel
            med_px = np.median(valid_px, axis=0)
            best_name = None
            best_dist = 999.0
            for lname, lrgb in LEGEND.items():
                d = np.linalg.norm(med_px - lrgb)
                if d < best_dist:
                    best_dist = d
                    best_name = lname
            if best_dist < 45.0:
                # Find all rows in this column that match best_name within dist 50
                dists = np.linalg.norm(col - LEGEND[best_name], axis=1)
                bar_rows = np.where(dists < 50.0)[0]
                if len(bar_rows) >= 2:
                    top_y = y0 + int(bar_rows.min()) - 2.0  # align to outer top edge of bar border
                    col_matches.setdefault(best_name, []).append((x, top_y))

        for lname, pts in col_matches.items():
            # Group contiguous x segments (avoid error bar / stray pixel noise)
            if len(pts) < 4:
                continue
            # Use median of top_y across the bar's interior columns (excluding outer 1px edges)
            xs = [pt[0] for pt in pts]
            ys = [pt[1] for pt in pts]
            # For Experiments, error bar goes through the middle of the bar, so take the minimum y (highest bar top) among non-error-bar columns!
            # Actually, the bar top is flat across the bar width, except where an error bar stem cuts through it.
            # So median of ys (or mode of ys) gives the exact bar top!
            bar_top_y = float(np.median(ys))
            val = y_to_val(bar_top_y, p)
            rows.append({
                "metric": p["name"],
                "condition": cond,
                "source": lname,
                "bar_top_px": round(bar_top_y, 2),
                "n_cols": len(pts),
                "value": val,
            })

df = pd.DataFrame(rows)
df.to_csv("data/ponnaluri2023_fig11_digitized.csv", index=False)
print("Saved data/ponnaluri2023_fig11_digitized.csv, rows:", len(df))

# Print Condition 5 calibration check for RIH1 and RIH2 (should be ~1.00)
print("\n=== Calibration Check: Condition 5 RIH1 & RIH2 (expected = 1.00) ===")
c5 = df[(df["condition"] == 5) & (df["metric"].isin(["RIH1", "RIH2"]))]
print(c5.pivot(index="source", columns="metric", values="value").round(3))

print("\n=== fHb (mg/dL) Pivot ===")
fhb = df[df["metric"] == "fHb"].pivot(index="condition", columns="source", values="value")
print(fhb.round(2))
