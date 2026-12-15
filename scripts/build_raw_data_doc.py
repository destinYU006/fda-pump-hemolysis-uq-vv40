import pandas as pd

pon_meta = pd.read_csv("data/ponnaluri2023_table3_metadata.csv")
pon_f11 = pd.read_csv("data/ponnaluri2023_fig11_digitized.csv")
yu = pd.read_csv("data/yu2017_table3.csv")
wu = pd.read_csv("data/bioeng2023_sensitivity_extracted.csv")

def df_to_md(df):
    cols = list(df.columns)
    lines = ["| " + " | ".join(str(c) for c in cols) + " |"]
    lines.append("| " + " | ".join("---" for _ in cols) + " |")
    for _, r in df.iterrows():
        vals = [("" if pd.isna(r[c]) else str(r[c])) for c in cols]
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)

fhb_piv = pon_f11[pon_f11["metric"] == "fHb"].pivot(index="condition", columns="source", values="value").round(2).reset_index()
rih1_piv = pon_f11[pon_f11["metric"] == "RIH1"].pivot(index="condition", columns="source", values="value").round(3).reset_index()
rih2_piv = pon_f11[pon_f11["metric"] == "RIH2"].pivot(index="condition", columns="source", values="value").round(3).reset_index()

md = f"""# FDA 基准血泵多源不确定度分析——原始数据汇编文档

本文档汇集了本次研究使用的全部原始定量数据及精确出处（页码/表号/图号），确保每一步统计建模与图表生成均可独立复现与核验。

---

## 1. FDA 基准离心血泵标准工况参数（C1–C6）

**出处**：`Herbertson_NozzlePump_Hemolysis.docx` (Table 2) & `Ponnaluri_et_al_2022.pdf` (Table 1)  
**流体物性（PIV 基准）**：$\\rho = 1035\\text{{ kg/m}}^3$, $\\mu = 3.5\\text{{ cP}}$

| Condition | Flow Rate (L/min) | Pump Speed (rpm) | Reynolds Number (Re) | Flow Coefficient ($\\Phi$) |
| :--- | :---: | :---: | :---: | :---: |
| C1 | 2.5 | 2500 | 209,338 | 0.00113 |
| C2 | 2.5 | 3500 | 293,073 | 0.00081 |
| C3 | 4.5 | 3500 | 293,073 | 0.00146 |
| C4 | 6.0 | 2500 | 209,338 | 0.00272 |
| C5 (Reference) | 6.0 | 3500 | 293,073 | 0.00194 |
| C6 | 7.0 | 3500 | 293,073 | 0.00226 |

---

## 2. Ponnaluri et al. (2023) 24 份盲测提交元数据

**出处**：`Ponnaluri_et_al_2022.pdf` (Page 7, Table 3; *ABME* 51:253–269, DOI: `10.1007/s10439-022-03105-w`)  
**对应文件**：`data/ponnaluri2023_table3_metadata.csv`

{df_to_md(pon_meta)}

---

## 3. Ponnaluri et al. (2023) Figure 11 像素级数字化溶血预测数据

**出处**：`Ponnaluri_et_al_2022.pdf` (Page 14, Figure 11a/b/c，原始 `965×1590` 无损 PNG 提取)  
**校准检验**：以 C5 归一化定义 $\\mathrm{{RIH}}_1 \\equiv 1.000, \\mathrm{{RIH}}_2 \\equiv 1.000$ 核验，所有 C5 数字化值均落于 `0.991–1.007`（误差 `< 1%`）。  
**对应文件**：`data/ponnaluri2023_fig11_digitized.csv`

### 3.1 绝对血浆游离血红蛋白 $\\mathrm{{fHb}}$ (mg/dL) — Fig. 11a
*(注：P5 与 P11 在原文 Fig. 11a 说明中因疑似单位/数量级报错被原图省略或仅保留部分；P1, P2, P3s, P4, P11, P23 共 6 组有效预测，P23 在 C1 缺失。)*

{df_to_md(fhb_piv)}

### 3.2 相对溶血指数 $\\mathrm{{RIH}}_1 = \\mathrm{{fHb}} / \\mathrm{{fHb}}_5$ — Fig. 11b

{df_to_md(rih1_piv)}

### 3.3 相对溶血指数 $\\mathrm{{RIH}}_2 = \\mathrm{{MIH}} / \\mathrm{{MIH}}_5$ — Fig. 11c

{df_to_md(rih2_piv)}

---

## 4. Yu et al. (2017) 受控多因素溶血矩阵（$\\Delta\\mathrm{{Hb}}/\\mathrm{{Hb}}$）

**出处**：`aor.12871.pdf` (Page 11, Table 3; *Artificial Organs* 41(7):603–621, DOI: `10.1111/aor.12871`)  
**说明**：在完全一致的流场（正弦振荡剪切流变仪，0.5 Hz，总暴露时间 7200 s，峰值剪切率 250 / 600 / 1000 $\\text{{s}}^{{-1}}$）下，交叉测试公式形式（`A, C, D, F, G`） × 幂律常数集（`HO`: Heuser-Opitz, `ZT`: Zhang et al., `GW`: Giersiepen et al.） × 标量应力定义（$\\sigma_b, \\sigma_p, \\sigma_{{vm}}$）。其中 `A, C, D` 构成完全正交的 $3\\times 3\\times 3$ 析因矩阵（$N = 81$）。  
**对应文件**：`data/yu2017_table3.csv`

{df_to_md(yu)}

---

## 5. Wu et al. (2023) LES 网格与进口边界条件敏感性数据（FDA 血泵 C5）

**出处**：`2023_Bioeng_InletBC_LES.pdf` (Page 7 Table 3 & Page 9 Table 4; *Bioengineering* 10(2):274, DOI: `10.3390/bioengineering10020274`)  
**工况**：C5 (`6.0 L/min, 3500 rpm`)，LES + 3 套幂律常数均值（GW, HO, TZ）+ 能量耗散应力（EDS）。  
**对应文件**：`data/bioeng2023_sensitivity_extracted.csv`

{df_to_md(wu)}

---

## 6. Mohammadi et al. (2022) 随机 PCE 与 Sobol' 全局敏感性数据（FDA 血泵）

**出处**：`j.apm.2022.05.016.pdf` (Pages 18–21; *Applied Mathematical Modelling* 109:555–577, DOI: `10.1016/j.apm.2022.05.016`)  
**计算设置**：MRF + SST $k\text{{-}}\omega$，12 个随机输入变量（几何公差、工况、血液物性、幂律常数 $C, \alpha, \beta$），2 阶非侵入式多项式混沌展开（PCE）。

| 指标 / 变量 | 工况或对象 | 数值结果 | 出处页码 |
| :--- | :--- | :--- | :--- |
| 绝对 `MIH` 变异系数 (CoV) | C1 / C2 / C3 | `48.4%` / `48.3%` / `43.4%` | P.18 |
| 确定性猪血 `MIH` 偏差 | C1–C3 | 比实验高 `2–4×`；比随机均值低 `~1 个数量级` | P.18 |
| `RHI` 预测 vs. 实验 ($\\mu \\pm \\sigma$) | C1 (6 L/min, 3500 rpm) | CFD `0.99 ± 0.48` vs. Exp `1.00 ± 0.23` | P.18 |
| `RHI` 预测 vs. 实验 ($\\mu \\pm \\sigma$) | C2 | CFD `1.68 ± 0.81` vs. Exp `1.06 ± 0.43` | P.18 |
| `RHI` 预测 vs. 实验 ($\\mu \\pm \\sigma$) | C3 | CFD `0.70 ± 0.30` vs. Exp `0.81 ± 0.33` | P.18 |
| `RHI` 总 Sobol' 敏感性指数 | $\\alpha$ / $C$ / $\\beta$ | `0.49` / `0.45` / `0.09` | P.19 |
| `MIH` 总 Sobol' 敏感性指数 | 血液粘度 $\\eta$（第 4 大因素） | `0.018` | P.21 |

---

## 7. Karimi et al. (2021) 物理与工况不确定度随机模拟数据（FDA 血泵）

**出处**：`s10237-021-01482-0.pdf` (Pages 13–15; *Biomechanics and Modeling in Mechanobiology* 20:1871–1887, DOI: `10.1007/s10237-021-01482-0`)  
**计算设置**：固定幂律常数，对 5 个物理/工况随机变量（粘度 $\\eta$、密度 $\\rho$、流量 $\\dot{{m}}$、转速 $\\Omega$、湍流强度 $\\mathrm{{TI}}$）做 PCE + Sobol' 分析。

| 指标 / 变量 | 工况或对象 | 数值结果 | 出处页码 |
| :--- | :--- | :--- | :--- |
| `RHI` 预测 vs. 实验 ($\\mu \\pm \\sigma$) | Condition 1 | CFD `0.92 ± 0.39` vs. Exp `1.49 ± 0.60` | P.13–14 |
| `RHI` 预测 vs. 实验 ($\\mu \\pm \\sigma$) | Condition 2 | CFD `1.21 ± 0.49` vs. Exp `2.08 ± 0.80` | P.13–14 |
| `RHI` 预测 vs. 实验 ($\\mu \\pm \\sigma$) | Condition 3 | CFD `1.04 ± 0.40` vs. Exp `1.00 ± 0.23` | P.13–14 |
| `RHI` 总波动幅度 | C1–C3 | 约占均值的 `~70%` | P.14 |
| 主导与次要因素（Sobol'） | $\\eta$ vs. $\\rho, \\mathrm{{TI}}$ | 血液粘度 $\\eta$ 主导；$\\rho$ 与 $\\mathrm{{TI}}$ 几乎无影响 | P.14–15 |

---

## 8. Good & Manning (2020) 网格 GCI 与血液流变敏感性数据（FDA 血泵）

**出处**：`good2020.pdf` (Pages 4, 6–7, 11–12; *Artificial Organs* 44(7):E263–E276, DOI: `10.1111/aor.13643`)  
**计算设置**：OpenFOAM 滑移网格（AMI）+ $k\text{{-}}\omega$ SST + Eulerian 幂律（Heuser-Opitz 猪血常数：$C=1.8\times 10^{{-8}}, \alpha=1.991, \beta=0.765$）+ von Mises 标量应力。

| 项目 | 数值结果 | 出处页码 |
| :--- | :--- | :--- |
| 网格量级（Coarse / Medium / Fine） | `1.9M` / `4.7M` / `9.4M` cells | P.4 |
| `NIH` 网格敏感性 | Coarse→Medium `+9.6%`；Medium→Fine `+6.4%` | P.6 |
| Roache 网格收敛指数（GCI） | `NIH` GCI = `10.3%`；压头 GCI = `2.1%` | P.7 |
| FDA 工况 `NIH` 预测值（g/100 L） | C1 = `0.00436`（`HI=0.042%`）；C4 = `0.00309`；C5 = `0.00592`（`HI=0.00059%`） | P.11–12 |
| 流变模型（粘弹性 vs. 牛顿） | 隔舌峰值 WSS 在 C1 增加 `+16%`（`621 vs 527 Pa`）；C4/C5 分别仅 `+2%` / `+9%`，溶血几乎一致 | P.12 |

---

## 9. Morrison et al. (2019) ASME V&V40 可信度评估基准数据（FDA 血泵）

**出处**：`mat.0000000000000996.pdf` (Pages 6, 9; *ASAIO Journal* 65(4):349–360, DOI: `10.1097/MAT.0000000000000996`)  
**计算设置**：$k\text{{-}}\omega$ + Eulerian 幂律，以对照器械安全阈值为基准计算相对溶血 `RH`（阈值 `RH = 1.0`）。

| 项目 | 数值结果 | 出处页码 |
| :--- | :--- | :--- |
| Condition 1 对比误差 | CFD 与实验均值差异约 `40%`（实验不确定度 `± 0.4`） | P.6, P.9 |
| Condition 4 预测 `RH` | `0.4 ± 0.1`（计入误差后仍 `< 1.0`，COU2 下可信） | P.9 |
| Condition 5 预测 `RH` | `0.55 ± 0.25`（计入误差与实验不确定度后可能 `> 1.0`，COU2 不可信） | P.9 |
"""

with open("results/Raw_Data_Compendium.md", "w", encoding="utf-8") as f:
    f.write(md)

print("Saved results/Raw_Data_Compendium.md, length:", len(md))
