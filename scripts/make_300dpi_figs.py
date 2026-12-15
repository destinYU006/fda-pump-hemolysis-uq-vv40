import os
import shutil

os.makedirs("submission_Artificial_Organs/Figures", exist_ok=True)

# Re-run synthesis scripts with dpi=300 by reading and executing with 300 dpi replacement
for script in ["scripts/run_full_synthesis.py", "scripts/generate_fig4.py"]:
    with open(script, "r", encoding="utf-8") as f:
        code = f.read()
    code_300 = code.replace("dpi=220", "dpi=300")
    exec(compile(code_300, script, "exec"), {"__name__": "__main__"})

mapping = [
    ("results/fig1_interlab_dispersion_and_rih.png", "submission_Artificial_Organs/Figures/Figure_1.png"),
    ("results/fig2_condition_profiles_fhb_vs_rih.png", "submission_Artificial_Organs/Figures/Figure_2.png"),
    ("results/fig3_uq_hierarchy_and_anova.png", "submission_Artificial_Organs/Figures/Figure_3.png"),
    ("results/fig4_dual_benchmark_and_piv_mc.png", "submission_Artificial_Organs/Figures/Figure_4.png"),
]
for src, dst in mapping:
    shutil.copy2(src, dst)
    print(f"Copied 300 DPI: {dst} ({os.path.getsize(dst)//1024} KB)")
