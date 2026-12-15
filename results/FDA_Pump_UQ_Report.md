# FDA 基准离心血泵多实验室溶血预测不确定度分解报告

> **数据来源**：FDA OSEL 官方仓库（`OSEL-DAM/CFD-and-Blood-Damage-Benchmarks`）及核心盲测研究 **Ponnaluri et al. (2023)**（*Annals of Biomedical Engineering*, 51:253–269, DOI: `10.1007/s10439-022-03105-w`）。
> **定位**：方法学桥接研究（燃机多源不确定度预算 / GUM-inspired UQ → 心血管器械 CM&S 与 ASME V&V40）。

---

## 1. 整理好的数据资产（均已落盘）

1. **原始官方仓库**：[data/fda_benchmarks](file:///C:/Users/destin-mini/.t3/projects/niw/data/fda_benchmarks)（含 Ponnaluri et al. 2022/2023、Malinauskas et al. 2017、Hariharan et al. 2018 论文原文及 PIV/溶血实验说明文档）。
2. **24 份盲测提交元数据表**：[ponnaluri2023_table3_metadata.csv](file:///C:/Users/destin-mini/.t3/projects/niw/data/ponnaluri2023_table3_metadata.csv)（提取自 Table 3，涵盖求解器时间积分格式、湍流模型、溶血模型类别、网格拓扑、单元数/节点数、叶片 $y^+$）。
3. **Figure 11 像素级数字化数据集（100 条记录，校准误差 < 1%）**：[ponnaluri2023_fig11_digitized.csv](file:///C:/Users/destin-mini/.t3/projects/niw/data/ponnaluri2023_fig11_digitized.csv)
   - 包含 `fHb (mg/dL)`、`RIH1 = fHb / fHb5`、`RIH2 = MIH / MIH5` 在 6 个标准工况（C1–C6）下的实验均值与各实验室 CFD 预测值。
   - 内部校准检验：以 Condition 5（6.0 L/min, 3500 rpm）为归一化基准，数字化提取的所有 `RIH1` 和 `RIH2` 在 C5 均落于 `0.991–1.007`（理论值 `1.000`）。
4. **分工况离散度汇总表**：[fhb_interlab_dispersion_by_condition.csv](file:///C:/Users/destin-mini/.t3/projects/niw/results/fhb_interlab_dispersion_by_condition.csv)
5. **分析脚本与可视化**：[analyze_uncertainty.py](file:///C:/Users/destin-mini/.t3/projects/niw/scripts/analyze_uncertainty.py) 与 [fda_pump_uncertainty_decomposition.png](file:///C:/Users/destin-mini/.t3/projects/niw/results/fda_pump_uncertainty_decomposition.png)。

---

## 2. 核心量化分析结果

### 2.1 绝对溶血（$\log_{10}\text{fHb}$）的跨实验室总离散度
在报告绝对 `fHb` 的 6 组有效盲测提交（`P1, P2, P3s, P4, P11, P23`，共 35 个有效工况点）中：
- **跨实验室极差跨度**：同一工况下最高与最低预测值之比达 **3,699×（C1/C2）至 10,054×（C4）**。
- **GUM 风格对数标准不确定度与 95% 扩展因子（$k=2$）**：
  - 各工况对数标准差 $s_{\log_{10}\text{fHb}} \approx 1.34\text{–}1.53\text{ decades}$；
  - 95% 扩展不确定度对应 **482× 至 1,146×** 的乘性离散区间。
- **总方差分解（$\text{SS}_{\text{total}} = 60.387$，总 $\text{SD} = 1.333\text{ decades}$）**：
  - **工况变化（C1–C6）**：仅占 **2.0%**；
  - **实验室间建模差异（Participant-to-Participant）**：占 **94.0%**；
  - **工况 × 实验室交互与残差**：占 **3.9%**。

### 2.2 为什么不能直接套用“4 因素正交方差分解”（关键方法学发现）
- **因子混杂（Confounding）**：虽然单因素边际回归显示 `turbulence_model` 解释了 `70.5%` 的偏差方差（`hemolysis_model` `20.0%`、`log10_cells` `10.0%`、`time_integration` `2.2%`），但这主要是因为 `Realizable k-ε`（P2）、`Spalart-Allmaras`（P4）和 `Unknown`（P23）各仅有 1 组实验室，分类变量直接吸收了实验室个体偏差。
- **同湍流模型内部分歧验证**：在**同样使用 `k-ω SST`** 的 3 组提交（`P1, P11, P3s`）内部，预测偏差 $\log_{10}(\text{CFD/Exp})$ 仍横跨 **2.2 个数量级**（内部 $\text{SD} = 0.974\text{ decades}$）：
  - `P1`（`k-ω SST` + `Lagrangian PL` + Steady + 2.2M）：均值 `-0.063 decades`（**0.87×**）
  - `P11`（`k-ω SST` + `Lagrangian PL` + Transient + 19.1M）：均值 `+1.013 decades`（**10.31×**）
  - `P3s`（`k-ω SST` + `Eulerian PL` + Steady + 18.5M）：均值 `+2.132 decades`（**135.59×**）
- 即使 `P1` 与 `P11` 同时使用 `k-ω SST` 和 `Lagrangian power-law`，两者仍相差 **11.8×**——直接说明**未在盲测表中强制报告的幂律经验常数集 $(C, \alpha, \beta)$ 与标量应力定义（粘性应力 vs. 总应力/雷诺应力 vs. 能量耗散应力）**才是决定绝对溶血量级的隐藏主导项。

### 2.3 绝对 `fHb` vs. 相对 `RIH` 的对比（数学分离实证）
通过将结果归一化为相对溶血指数（$\text{RIH}_1 = \text{fHb}/\text{fHb}_5$ 与 $\text{RIH}_2 = \text{MIH}/\text{MIH}_5$，消除幂律线性前因子 $C$ 的影响）：
- **绝对 `fHb`**：跨实验室平均变异系数 **CV = 210.2%**，中位绝对对数误差 **1.127 decades（~13.4×）**；
- **相对 `RIH1`**：跨实验室平均 **CV = 63.3%**，中位绝对对数误差 **0.217 decades（~1.65×）**；
- **相对 `RIH2`**：跨实验室平均 **CV = 84.2%**，中位绝对对数误差 **0.163 decades（~1.46×）**。

**结论**：消去经验前因子 $C$ 后，跨实验室中位对数误差下降 **5–7 倍**（CV 下降约 **3 倍**）。这为不确定度分解提供了清晰的物理与监管边界：
1. **绝对溶血量级的主导不确定性（~90%+ 量级离散）**：来自**溶血本构经验常数 $(C, \alpha, \beta)$ 与标量剪切应力映射方式**（V&V40 语境下的 *Model Form & Model Input* 认知不确定度）；
2. **相对趋势的主导不确定性（剩余 63%–84% CV）**：来自**湍流模型对高剪切区/扩散段流动的预测差异、定常（MRF）vs. 非定常（Sliding Mesh）及暴露时间积分方法**。

---

## 3. 对监管采信（FDA CM&S / ASME V&V40）的直接启示

1. **监管不应把“绝对溶血 CFD 预测”单独作为安全放行判据**：在不统一幂律常数标定与标量应力定义的前提下，跨实验室 95% 预测区间横跨 3 个数量级，即便使用同一湍流模型（`k-ω SST`）和网格收敛标准也无法消除。
2. **相对比较（Relative / Comparator-based Validation）应作为一类可采信路径**：当新器械与已获批对照器械（Predicate Device）在**完全一致的溶血常数与标量应力定义**下做相对比值（类似 `RIH`）评估时，预测离散度可收敛至 ~1.5× 量级内，此时验证重点应转向**湍流模型与瞬态滑移网格对局部剪切/滞留时间的敏感性（ASME V&V40 Credibility Factors）**。

---

## 4. 下一步扩充建议（若要投稿 *ABME* / *ASAIO* / *J. Biomech. Eng.*）

当前脚本已验证 Ponnaluri et al. (2023) 的 8 组盲测溶血数据全部分析链路。若要发表完整期刊论文，建议再做两步扩充（同样只需 Python + 公开文献）：
1. **文献扩充（Meta-analysis）**：补充 2018–2025 年针对 FDA 基准泵发表的受控敏感性论文（通常每篇会固定流场对比 3–4 套幂律常数，或固定溶血模型对比 3–4 种湍流模型/网格），将样本量从 `N=35` 扩至 `N=100+`，从而用 **线性混合效应模型（Mixed-Effects ANOVA）** 正式拆分出 `Turbulence`、`Hemolysis Constants`、`Scalar Stress`、`Mesh/Transient` 各自的无混杂方差贡献占比。
2. **加入 FDA Nozzle 基准交叉验证**：同仓库 `data/fda_benchmarks/Nozzle/` 中已有现成的多实验室与参数研究文献，可作为“纯剪切/突扩管流 vs. 旋转叶轮泵流”的对照验证。
