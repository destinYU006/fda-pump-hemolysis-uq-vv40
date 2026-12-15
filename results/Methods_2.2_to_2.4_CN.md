# 第 2.2–2.4 节中文翻译（方法部分）

## 2.2 基于 GUM 思路的对数不确定度预算（GUM-Inspired Logarithmic Uncertainty Budget）

由于幂律溶血模型（$\mathrm{IH} = C\tau^\alpha t^\beta$）以乘性方式传播误差，且不同团队的预测结果跨越多个数量级，本研究将所有绝对溶血预测值转换到以 10 为底的对数空间中进行分析：

$$Y_{ij} = \log_{10}(\mathrm{fHb}_{ij}), \qquad \Delta Y_{ij} = \log_{10}\left(\frac{\mathrm{fHb}_{\mathrm{CFD},ij}}{\mathrm{fHb}_{\mathrm{Exp},j}}\right)$$

借鉴《测量不确定度表示指南》（GUM）针对跨实验室认知离散度的预算编制思路，各工况下的标准不确定度定义为 $u_{\log_{10}} = s_{\Delta Y}$，对应 95% 置信水平（覆盖因子 $k = 2$）的扩展不确定度表现为乘性因子 $U_{95,\times} = 10^{2\,u_{\log_{10}}}$。对于文献中仅汇报相对变异系数（$\mathrm{CoV} = \sigma/\mu$）或相对百分比变化（$\delta$）的研究，采用精确的对数正态矩关系将其映射为等效对数标准不确定度：

$$u_{\log_{10}} = \log_{10}(e)\sqrt{\ln(1 + \mathrm{CoV}^2)}$$

对于有界确定性变化（如网格或边界条件敏感性百分比 $\delta$），则通过 $|\log_{10}(1 + \delta)|$ 进行等效换算（对于自带安全系数的 95% 上界指标如 GCI，再除以 2 折算为标准不确定度）。

---

## 2.3 方差分量分解与混杂审计（Variance-Component Decomposition and Confounding Audit）

针对 Ponnaluri 等（2023）的数据集，我们将对数预测值 $Y_{ij}$ 的总平方和 $\mathrm{SS}_{\mathrm{total}}$ 分解为运行工况效应（$\mathrm{C1\text{–}C6}$）、实验室间效应（即各参与团队的建模差异）以及工况 × 实验室交互/残差三部分。随后，以对数偏差 $\Delta Y_{ij}$ 为因变量，分别计算 `turbulence_model`（湍流模型）、`hemolysis_model`（溶血模型类别）、`time_integration`（定常/瞬态积分格式）以及 $\log_{10}(\mathrm{cells})$（网格单元数对数值）的单因素边际 $R^2$。

由于单实验室独有的湍流模型类别（例如 `P2` 单独使用 `Realizable k-ε`、`P4` 单独使用 `Spalart-Allmaras`、`P23` 为 `Unknown`）会对单因素 $R^2$ 造成非正交混杂，我们进一步在共同使用 $k\text{-}\omega$ SST 湍流模型的 3 组提交（`P1`、`P11`、`P3s`）内部进行分层检验，并将绝对指标 `fHb` 与归一化相对指标 $\mathrm{RIH}_1$、$\mathrm{RIH}_2$ 进行对比（在相对比值中，线性经验前因子 $C$ 会在分子分母中恒等消去）。最后，基于 Yu 等（2017）平衡正交的 $3\times 3\times 3$ 析因矩阵（$N = 81$），执行无混杂的三因素方差分析（3-way ANOVA），并通过在固定其余所有因素组合的条件下求各组内样本方差均值的平方根（RMS），精确计算出各个因素的纯单因素（*ceteris paribus*）标准不确定度。

---

## 2.4 基于实测 PIV 流场的 10,000 次独立蒙特卡洛不确定度传播（Independent 10,000-Sample PIV Monte Carlo Uncertainty Propagation）

为了在不完全依赖已发表汇总统计量的前提下，直接在真实的 FDA 实验流场数据上独立验证上述不确定度层级，我们从 FDA OSEL 官方仓库提取了叶片通道第一象限（Quadrant 1）的二维 PIV 实测速度场均值（`Mean`）与标准差（`Stdev`）网格数据（网格间距 $\Delta x = \Delta y = 0.3\text{ mm}$，在 $\mathrm{C1\text{–}C6}$ 六个工况下每工况包含 $6,297\text{–}6,441$ 个有效流体测点）。

通过中心差分计算各测点的局部空间速度梯度模长 $|\nabla |U||$，用以表征叶片通道内的局部剪切率 $\dot{\gamma}_k$（各工况实测平均剪切率为 $345.1\text{–}543.1\text{ s}^{-1}$，第 95 百分位数为 $751.3\text{–}1,242.5\text{ s}^{-1}$）。随后，我们在空间积分的幂律溶血源项上执行 $N_{\mathrm{MC}} = 10,000$ 次蒙特卡洛抽样传播：

$$\Phi = \frac{1}{N}\sum_{k=1}^{N} C\left(\mu\,\dot{\gamma}_k\right)^\alpha \bar{t}^\beta$$

并设置以下三种控制场景进行对比：
- **场景 A（未约束常数）**：从文献三套经验常数（`HO`、`ZT`、`GW`）中随机抽样，并叠加猪血动力粘度波动 $\mu \sim \mathcal{N}(4.06, 0.58^2)\text{ cP}$、流量测量波动（`4% CV`）以及 PIV 测速噪声（中位相对标准差 `5.4%–9.4%`）；
- **场景 B（锁定猪血常数）**：固定选用与 FDA 实验匹配的猪血常数（`HO`），仅保留完全相同的物理物性与 PIV 测速随机噪声；
- **场景 C（相对归一化）**：在场景 A（未锁常数）下计算相对基准工况 $\mathrm{C5}$ 的归一化比值 $\mathrm{RIH}_{\mathrm{MC}} = \Phi(C_i)/\Phi(C_5)$。
