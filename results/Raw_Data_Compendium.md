# FDA 基准血泵多源不确定度分析——原始数据汇编文档

本文档汇集了本次研究使用的全部原始定量数据及精确出处（页码/表号/图号），确保每一步统计建模与图表生成均可独立复现与核验。

---

## 1. FDA 基准离心血泵标准工况参数（C1–C6）

**出处**：`Herbertson_NozzlePump_Hemolysis.docx` (Table 2) & `Ponnaluri_et_al_2022.pdf` (Table 1)  
**流体物性（PIV 基准）**：$\rho = 1035\text{ kg/m}^3$, $\mu = 3.5\text{ cP}$

| Condition | Flow Rate (L/min) | Pump Speed (rpm) | Reynolds Number (Re) | Flow Coefficient ($\Phi$) |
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

| participant_id | time_integration | turbulence_model | hemolysis_model | mesh_topology | num_cells_M | num_nodes_M | y_plus_str | reported_fHb | reported_RIH1 | reported_RIH2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | Steady | k-omega SST | L power law | tet | 2.2 | 0.42 |  | True | True | False |
| P2 | Transient | Realizable k-e | E power law | poly | 11.1 |  | 0.5-1.4 | True | False | True |
| P3s | Steady | k-omega SST | E power law | tet | 18.5 | 7.0 | 1.3-2.0 | True | False | True |
| P3t | Transient | k-omega SST |  | tet | 18.5 | 7.0 | 1.3-2.0 | False | False | False |
| P4 | Steady | Spalart-Allmaras | Strain-based | tet | 10.9 | 1.9 | 2.0 | True | False | True |
| P5 | Steady | k-omega SST | Unspecified power law | tet | 8.0 | 2.9 | 0.5-0.6 | False | False | True |
| P6 | Steady | k-omega SST |  | tet | 8.7 | 2.5 | 1.5-2.2 | False | False | False |
| P7 | Transient | RNG k-e |  | hex | 10.1 | 10.5 |  | False | False | False |
| P8 | Steady | Realizable k-e |  | tet | 10.7 | 3.7 | 0.9-1.4 | False | False | False |
| P9 | Transient | Standard k-e |  | hex | 1.6 | 1.5 | 1.3-1.9 | False | False | False |
| P10 | Transient | Rij-e SSG |  | tet | 76.5 | 12.1 |  | False | False | False |
| P11 | Transient | k-omega SST | L power law | hex | 19.1 | 18.9 | 1.9-2.6 | True | True | False |
| P12 | Transient | Standard k-e |  | hex | 0.53 |  | 9.9-13.6 | False | False | False |
| P13 | Steady | k-omega SST |  | poly | 3.4 | 11.8 | 1.5 | False | False | False |
| P14 | Steady | k-omega SST | E power law | tet | 11.6 | 3.1 | 0.9-1.3 | False | False | True |
| P15 | Steady | k-omega SST |  | tet | 8.2 | 2.4 | 1.5-2.1 | False | False | False |
| P16 | Steady | Standard k-e |  | tet | 4.1 | 1.0 | 4.5-6.0 | False | False | False |
| P17 | Steady | k-omega SST |  | tet | 5.7 | 2.0 | 0.05-3.1 | False | False | False |
| P18 | Steady | Realizable k-e |  | poly | 2.7 |  | 1.0-1.8 | False | False | False |
| P19 | Transient | Spalart-Allmaras |  | tet | 15.7 | 2.8 | 0.6-0.8 | False | False | False |
| P20 | Transient | k-omega SST |  | tet | 2.2 | 0.68 | 2.3-3.1 | False | False | False |
| P21 | Steady | k-omega SST |  | tet | 10.8 | 2.6 | 0.8-1.6 | False | False | False |
| P22 | Transient | k-omega SST |  | tet | 5.7 | 2.0 | 0.05-3.1 | False | False | False |
| P23 | Steady | Unknown | E power law | poly | 11.1 |  | 0.4-0.6 | True | True | False |

---

## 3. Ponnaluri et al. (2023) Figure 11 像素级数字化溶血预测数据

**出处**：`Ponnaluri_et_al_2022.pdf` (Page 14, Figure 11a/b/c，原始 `965×1590` 无损 PNG 提取)  
**校准与自洽性核验**：
- **C5 归一化校准**：以 C5 定义 $\mathrm{RIH}_1 \equiv 1.000, \mathrm{RIH}_2 \equiv 1.000$ 核验，所有 C5 数字化值均落于 `0.991–1.007`（误差 `< 1%`）。
- **跨图自洽性核验**：`P1` 与 `P11` 的 `fHb(Ci)/fHb(C5)` 与 Fig. 11b 中 `RIH1` 高度一致（绝对差 `0.007–0.054` 及 `0.007–0.134`）；`Experiments` 因原文为 16 次重复实验各自归一化后再求均值，存在正常的微小差异（C1–C5 差 `0.000–0.105`，C6 差 `0.316`）。`P23` 在原文 Fig. 11b C2 为 `3.426` 而 Fig. 11a C2/C5 比值为 `1.145`（忠实还原原文绘图值，C1 Fig. 11a 未绘出）。  
**对应文件**：`data/ponnaluri2023_fig11_digitized.csv`

### 3.1 绝对血浆游离血红蛋白 $\mathrm{fHb}$ (mg/dL) — Fig. 11a
*(注：P5 与 P11 在原文 Fig. 11a 说明中因疑似单位/数量级报错被原图省略或仅保留部分；P1, P2, P3s, P4, P11, P23 共 6 组有效预测，P23 在 C1 缺失。)*

| condition | Experiments | P1 | P11 | P2 | P23 | P3s | P4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.0 | 16.53 | 11.32 | 16.09 | 0.99 |  | 3213.97 | 0.87 |
| 2.0 | 22.86 | 20.52 | 412.12 | 2.85 | 24.8 | 4692.04 | 1.27 |
| 3.0 | 36.2 | 57.31 | 484.67 | 1.3 | 31.62 | 4952.63 | 2.78 |
| 4.0 | 33.38 | 24.13 | 412.12 | 0.41 | 9.37 | 4098.98 | 3.01 |
| 5.0 | 29.96 | 33.38 | 688.7 | 0.87 | 21.66 | 5227.69 | 2.24 |
| 6.0 | 101.09 | 54.29 | 1822.06 | 0.74 | 17.45 | 5370.9 | 2.78 |

### 3.2 相对溶血指数 $\mathrm{RIH}_1 = \mathrm{fHb} / \mathrm{fHb}_5$ — Fig. 11b

| condition | Experiments | P1 | P11 | P23 |
| --- | --- | --- | --- | --- |
| 1.0 | 0.463 | 0.298 |  | 1.142 |
| 2.0 | 0.678 | 0.579 | 0.579 | 3.426 |
| 3.0 | 1.208 | 1.771 | 0.662 | 1.522 |
| 4.0 | 1.009 | 0.695 | 0.579 | 0.414 |
| 5.0 | 0.993 | 0.993 | 0.993 | 0.993 |
| 6.0 | 3.69 | 1.671 | 2.78 | 0.794 |

### 3.3 相对溶血指数 $\mathrm{RIH}_2 = \mathrm{MIH} / \mathrm{MIH}_5$ — Fig. 11c

| condition | Experiments | P14 | P2 | P3s | P4 | P5 |
| --- | --- | --- | --- | --- | --- | --- |
| 1.0 | 1.139 | 0.726 | 1.189 | 0.875 | 1.469 | 6.686 |
| 2.0 | 1.634 | 1.634 | 4.837 | 1.849 | 1.601 | 0.462 |
| 3.0 | 1.634 | 1.123 | 1.7 | 1.189 | 1.304 | 1.255 |
| 4.0 | 1.024 | 0.512 | 0.347 | 0.545 | 0.958 | 4.491 |
| 5.0 | 1.007 | 0.991 | 0.991 | 1.007 | 0.991 | 0.991 |
| 6.0 | 3.087 | 0.875 | 0.776 | 0.941 | 0.677 | 3.12 |

---

## 4. Yu et al. (2017) 受控多因素溶血矩阵（$\Delta\mathrm{Hb}/\mathrm{Hb}$）

**出处**：`aor.12871.pdf` (Page 11, Table 3; *Artificial Organs* 41(7):603–621, DOI: `10.1111/aor.12871`)  
**说明**：在完全一致的流场（正弦振荡剪切流变仪，0.5 Hz，总暴露时间 7200 s，峰值剪切率 250 / 600 / 1000 $\text{s}^{-1}$）下，交叉测试公式形式（`A, C, D, F, G`） × 幂律常数集（`HO`: Heuser-Opitz, `ZT`: Zhang et al., `GW`: Giersiepen et al.） × 标量应力定义（$\sigma_b, \sigma_p, \sigma_{vm}$）。其中 `A, C, D` 构成完全正交的 $3\times 3\times 3$ 析因矩阵（$N = 81$）。  
**对应文件**：`data/yu2017_table3.csv`

| model | params | stress | sr_250 | sr_600 | sr_1000 |
| --- | --- | --- | --- | --- | --- |
| Exp | Exp | Exp | 0.001 | 0.02 | 0.1 |
| A | HO | sb | 0.00154 | 0.0056 | 0.01396 |
| A | ZT | sb | 0.00331 | 0.01361 | 0.03669 |
| A | GW | sb | 0.02047 | 0.16888 | 0.5418 |
| A | HO | sp | 0.00114 | 0.00334 | 0.00736 |
| A | ZT | sp | 0.00224 | 0.00724 | 0.01965 |
| A | GW | sp | 0.00946 | 0.07567 | 0.2462 |
| A | HO | svm | 0.0023 | 0.00795 | 0.02063 |
| A | ZT | svm | 0.00408 | 0.02109 | 0.05381 |
| A | GW | svm | 0.03251 | 0.2697 | 1.00793 |
| C | HO | sb | 0.00106 | 0.00605 | 0.01673 |
| C | ZT | sb | 0.00307 | 0.01756 | 0.04858 |
| C | GW | sb | 0.02562 | 0.21237 | 0.72959 |
| C | HO | sp | 0.00053 | 0.00304 | 0.00839 |
| C | ZT | sp | 0.00154 | 0.00881 | 0.02436 |
| C | GW | sp | 0.01109 | 0.09193 | 0.31582 |
| C | HO | svm | 0.00159 | 0.00906 | 0.02505 |
| C | ZT | svm | 0.0046 | 0.0263 | 0.07275 |
| C | GW | svm | 0.0418 | 0.34658 | 1.19068 |
| D | HO | sb | 0.03072 | 0.17538 | 0.48469 |
| D | ZT | sb | 0.39336 | 2.24954 | 6.22261 |
| D | GW | sb | 0.54852 | 4.54758 | 15.62309 |
| D | HO | sp | 0.01541 | 0.088 | 0.24319 |
| D | ZT | sp | 0.19724 | 1.12797 | 3.12016 |
| D | GW | sp | 0.23744 | 1.9685 | 6.76274 |
| D | HO | svm | 0.04598 | 0.26254 | 0.72556 |
| D | ZT | svm | 0.58906 | 3.36871 | 9.31841 |
| D | GW | svm | 0.89518 | 7.42162 | 25.49677 |
| F | HO |  | 1e-05 | 3e-05 | 8e-05 |
| F | ZT |  | 1e-05 | 8e-05 | 0.00021 |
| F | GW |  | 0.0001 | 0.0008 | 0.00273 |
| G |  | sb | 0.00072 | 0.00173 | 0.00289 |
| G |  | sp | 0.00051 | 0.00123 | 0.00204 |
| G |  | svm | 0.00088 | 0.00212 | 0.00354 |

---

## 5. Wu et al. (2023) LES 网格与进口边界条件敏感性数据（FDA 血泵 C5）

**出处**：`2023_Bioeng_InletBC_LES.pdf` (Page 7 Table 3 & Page 9 Table 4; *Bioengineering* 10(2):274, DOI: `10.3390/bioengineering10020274`)  
**工况**：C5 (`6.0 L/min, 3500 rpm`)，LES + 3 套幂律常数均值（GW, HO, TZ）+ 能量耗散应力（EDS）。  
**对应文件**：`data/bioeng2023_sensitivity_extracted.csv`

| study_id | condition | turbulence_model | time_integration | hemolysis_model | powerlaw_constants | scalar_stress_def | mesh_cells_M | inlet_bc | pressure_head_mmHg | HI_diff_pct | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bioeng2023_Grid_Coarse | C5 (6 L/min 3500 rpm) | LES | Transient | E power law | GW+HO+TZ avg | EDS | 8.26 | 28D Exp profile | 274.63 | -1.92 | vs Fine 30.9M |
| Bioeng2023_Grid_Middle | C5 (6 L/min 3500 rpm) | LES | Transient | E power law | GW+HO+TZ avg | EDS | 19.5 | 28D Exp profile | 277.67 | -0.54 | vs Fine 30.9M |
| Bioeng2023_Grid_Fine | C5 (6 L/min 3500 rpm) | LES | Transient | E power law | GW+HO+TZ avg | EDS | 30.9 | 28D Exp profile | 278.69 | 0.0 | Baseline |
| Bioeng2023_BC_Case1 | C5 (6 L/min 3500 rpm) | LES | Transient | E power law | GW+HO+TZ avg | EDS | 19.5 | 28D Exp profile | 280.34 | 0.0 | Baseline BC |
| Bioeng2023_BC_Case2 | C5 (6 L/min 3500 rpm) | LES | Transient | E power law | GW+HO+TZ avg | EDS | 19.5 | 28D Mass flow | 277.67 | -0.19 | vs Case 1 |
| Bioeng2023_BC_Case3 | C5 (6 L/min 3500 rpm) | LES | Transient | E power law | GW+HO+TZ avg | EDS | 19.5 | 3D Mass flow | 276.75 | -0.32 | vs Case 1 |
| Bioeng2023_BC_Case4 | C5 (6 L/min 3500 rpm) | LES | Transient | E power law | GW+HO+TZ avg | EDS | 19.5 | 3D Exp profile | 280.01 | -0.91 | vs Case 1 |

---

## 6. Mohammadi et al. (2022) 随机 PCE 与 Sobol' 全局敏感性数据（FDA 血泵）

**出处**：`j.apm.2022.05.016.pdf` (Pages 18–21; *Applied Mathematical Modelling* 109:555–577, DOI: `10.1016/j.apm.2022.05.016`)  
**计算设置**：MRF + SST $k	ext{-}\omega$，12 个随机输入变量（几何公差、工况、血液物性、幂律常数 $C, lpha, eta$），2 阶非侵入式多项式混沌展开（PCE）。

| 指标 / 变量 | 工况或对象 | 数值结果 | 出处页码 |
| :--- | :--- | :--- | :--- |
| 绝对 `MIH` 变异系数 (CoV) | C1 / C2 / C3 | `48.4%` / `48.3%` / `43.4%` | P.18 |
| 确定性猪血 `MIH` 偏差 | C1–C3 | 比实验高 `2–4×`；比随机均值低 `~1 个数量级` | P.18 |
| `RHI` 预测 vs. 实验 ($\mu \pm \sigma$) | C1 (6 L/min, 3500 rpm) | CFD `0.99 ± 0.48` vs. Exp `1.00 ± 0.23` | P.18 |
| `RHI` 预测 vs. 实验 ($\mu \pm \sigma$) | C2 | CFD `1.68 ± 0.81` vs. Exp `1.06 ± 0.43` | P.18 |
| `RHI` 预测 vs. 实验 ($\mu \pm \sigma$) | C3 | CFD `0.70 ± 0.30` vs. Exp `0.81 ± 0.33` | P.18 |
| `RHI` 总 Sobol' 敏感性指数 | $\alpha$ / $C$ / $\beta$ | `0.49` / `0.45` / `0.09` | P.19 |
| `MIH` 总 Sobol' 敏感性指数 | 血液粘度 $\eta$（第 4 大因素） | `0.018` | P.21 |

---

## 7. Karimi et al. (2021) 物理与工况不确定度随机模拟数据（FDA 血泵）

**出处**：`s10237-021-01482-0.pdf` (Pages 13–15; *Biomechanics and Modeling in Mechanobiology* 20:1871–1887, DOI: `10.1007/s10237-021-01482-0`)  
**计算设置**：固定幂律常数，对 5 个物理/工况随机变量（粘度 $\eta$、密度 $\rho$、流量 $\dot{m}$、转速 $\Omega$、湍流强度 $\mathrm{TI}$）做 PCE + Sobol' 分析。

| 指标 / 变量 | 工况或对象 | 数值结果 | 出处页码 |
| :--- | :--- | :--- | :--- |
| `RHI` 预测 vs. 实验 ($\mu \pm \sigma$) | Condition 1 | CFD `0.92 ± 0.39` vs. Exp `1.49 ± 0.60` | P.13–14 |
| `RHI` 预测 vs. 实验 ($\mu \pm \sigma$) | Condition 2 | CFD `1.21 ± 0.49` vs. Exp `2.08 ± 0.80` | P.13–14 |
| `RHI` 预测 vs. 实验 ($\mu \pm \sigma$) | Condition 3 | CFD `1.04 ± 0.40` vs. Exp `1.00 ± 0.23` | P.13–14 |
| `RHI` 总波动幅度 | C1–C3 | 约占均值的 `~70%` | P.14 |
| 主导与次要因素（Sobol'） | $\eta$ vs. $\rho, \mathrm{TI}$ | 血液粘度 $\eta$ 主导；$\rho$ 与 $\mathrm{TI}$ 几乎无影响 | P.14–15 |

---

## 8. Good & Manning (2020) 网格 GCI 与血液流变敏感性数据（FDA 血泵）

**出处**：`good2020.pdf` (Pages 4, 6–7, 11–12; *Artificial Organs* 44(7):E263–E276, DOI: `10.1111/aor.13643`)  
**计算设置**：OpenFOAM 滑移网格（AMI）+ $k	ext{-}\omega$ SST + Eulerian 幂律（Heuser-Opitz 猪血常数：$C=1.8	imes 10^{-8}, lpha=1.991, eta=0.765$）+ von Mises 标量应力。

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
**计算设置**：$k	ext{-}\omega$ + Eulerian 幂律，以对照器械安全阈值为基准计算相对溶血 `RH`（阈值 `RH = 1.0`）。

| 项目 | 数值结果 | 出处页码 |
| :--- | :--- | :--- |
| Condition 1 对比误差 | CFD 与实验均值差异约 `40%`（实验不确定度 `± 0.4`） | P.6, P.9 |
| Condition 4 预测 `RH` | `0.4 ± 0.1`（计入误差后仍 `< 1.0`，COU2 下可信） | P.9 |
| Condition 5 预测 `RH` | `0.55 ± 0.25`（计入误差与实验不确定度后可能 `> 1.0`，COU2 不可信） | P.9 |
