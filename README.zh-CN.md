<div align="center">

[![English](https://img.shields.io/badge/Language-English-64748b?style=for-the-badge)](README.md)
[![简体中文](https://img.shields.io/badge/语言-简体中文-16a34a?style=for-the-badge)](README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![ASME V&V 40](https://img.shields.io/badge/ASME-V%26V%2040--2018-0d9488?style=flat-square)](#part-ii--精准学术与技术介绍)
[![ASME VVUQ 40.1](https://img.shields.io/badge/ASME-VVUQ%2040.1--2026-0d9488?style=flat-square)](#part-ii--精准学术与技术介绍)
[![FDA CM&S](https://img.shields.io/badge/FDA%202023-CM%26S%20可信度指南-1e5a99?style=flat-square)](#part-ii--精准学术与技术介绍)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab?style=flat-square)](#复现方法与仓库结构)

<br/>

<img src="assets/hero_banner.svg" alt="FDA 血泵溶血不确定度分解动态横幅" width="100%"/>

</div>

# 基准离心血泵与喷嘴实验对标模型溶血预测的不确定度分解

> **作者：** Dengtao Yu ｜ **拟投期刊：** *Artificial Organs* ｜ **开源仓库：** `fda-pump-hemolysis-uq-vv40`  
> **本仓库仅收录原始数据、可复现计算脚本、论文定稿及参考文献**

---

## 目录
- [Part I — 通俗易懂版：一分钟读懂这篇论文](#-part-i--通俗易懂版一分钟读懂这篇论文)
- [Part II — 精准学术与技术介绍（公式、数据与监管映射）](#-part-ii--精准学术与技术介绍)
- [论文核心图表展示（300 DPI）](#-论文核心图表展示)
- [复现方法与仓库结构](#-复现方法与仓库结构)
- [文献引用与参考文献库](#-文献引用与参考文献库)

---

## 💡 Part I — 通俗易懂版：一分钟读懂这篇论文

### 1. 这篇论文解决了什么“卡脖子”问题？
在人工心脏和离心血泵研发中，CFD 仿真早就能够把泵内部的**速度场**算得很准，但一到**溶血（红细胞破损，释放游离血红蛋白 $\mathrm{fHb}$）**预测，结果就变得极不可靠：
在 FDA 公开的国际盲测中，6 家实验室模拟**完全相同的血泵和工况**，算出来的溶血值却从 **$0.41\text{ mg/dL}$** 跨到 **$5,370.90\text{ mg/dL}$**——整整相差 **$10,054$ 倍**！更麻烦的是，大家在仿真时同时换了不同的湍流模型、溶血公式、动物血液常数和网格，谁也说不清**到底哪一步贡献了多少误差**。

### 2. 我们的做法：把五花八门的误差换算到同一把“尺子”上
不同文献汇报误差用的“货币单位”不一样：有的报相对变异系数（$\mathrm{CV}$），有的报百分比偏移（$\delta$），有的报网格收敛指数（$\mathrm{GCI}$）。就像美元、欧元、日元不能直接相加比较，我们引入计量学 **GUM 以 10 为底的对数标准不确定度**（$u_{\log_{10}}$，单位 **decades**，即“数量级”）：$1\text{ decade} = 10$ 倍，名义 $95\%$ 跨度倍数为 $10^{2\,u_{\log_{10}}}$。

<div align="center">
  <img src="assets/uq_animation.svg" alt="跨研究 GUM 标准不确定度层级动态对比" width="96%"/>
</div>

### 3. 四个一眼看懂的核心结论
1. **误差几乎全来自“人的建模选择”，而不是泵的运行工况：** 在 35 组盲测预测值中，**$94.0\%$** 的总方差来自实验室间的建模差异，运行工况（$C_1\text{–}C_6$）只占 **$2.0\%$**。哪怕同样使用 $k\text{-}\omega\text{ SST}$ 湍流模型，三家实验室的均值依然相差 **$2.2$ 个数量级**（$0.87\times\text{–}135.59\times$）。
2. **别再把算力浪费在盲目加密网格上：** 在完全正交的 $3\times 3\times 3\times 3 = 81$ 组流变仪析因数据中，**溶血公式形式（$54.0\%$）** 与 **幂律经验常数（$30.2\%$）** 合计主导了 **$84.2\%$** 的受控方差（$0.746\text{–}0.976\text{ dec}$），比全球公认的 RANS 网格误差（$0.021\text{ dec}$）和入口边界敏感性（$0.0039\text{ dec}$）高出 **$35$ 到 $250$ 倍**。
3. **相对指标（$\mathrm{RIH}$）很有用，但不能替代非设计工况验证：** 把每个模型除以自身在基准工况 $C_5$ 的数值后，实验室间 $\mathrm{CV}$ 从 **$210.2\%$** 骤降至 **$59.7\%\text{–}84.2\%$**，降到了与 FDA 喷嘴三实验室物理实验（**$54\%\text{–}85\%\text{ CV}$**）同一量级。但即便对齐了 $C_5$，**8 组中仍有 5 组漏报了高流量 $C_6$（$7.0\text{ L/min}$）下的真实溶血上升**。
4. **给监管申报与研发的直接建议：** 放弃未经标定的绝对 $\mathrm{fHb}$ 申报终点，改用**配对相对溶血排序（$\mathrm{RIH}$）**或最坏工况识别；锁定物种匹配常数与粘性标量应力不变量；并严格把 $C_5$ 归一化归为 **FDA Cat. 2（模型标定）**，在 $C_1, C_2, C_6$ 等非设计工况做独立的 **Cat. 3 / Cat. 6 台架验证**。

---

## 🔬 Part II — 精准学术与技术介绍

### 1. 数学模型与统计换算方法

#### 1.1 GUM 对数不确定度与方差分解
对于乘性幂律溶血模型（$\mathrm{HI} = C \cdot \tau^\alpha \cdot t^\beta$），我们在以 10 为底的对数尺度上定义预测值 $Y_{ij} = \log_{10}(\mathrm{fHb}_{ij})$ 与相对实验均值的建模偏差 $\Delta Y_{ij} = \log_{10}(\mathrm{fHb}_{\mathrm{CFD},ij} / \mathrm{fHb}_{\mathrm{Exp},j})$。GUM 对数标准不确定度与名义 $k=2$ 扩展倍数因子定义为：

$$u_{\log_{10}} = s_{\Delta Y} \quad [\text{decades}], \qquad U_{95\times} = 10^{2\,u_{\log_{10}}}$$

三类跨文献异构不确定度指标按以下精确恒等式统一换算至 $u_{\log_{10}}$：

$$u_{\log_{10}}(\mathrm{CoV}) = \log_{10}(e)\sqrt{\ln(1 + \mathrm{CoV}^2)}, \qquad u_{\log_{10}}(\delta) = \left|\log_{10}(1 + \delta)\right|, \qquad u_{\log_{10}}(\mathrm{GCI}) = \frac{\log_{10}(1 + \mathrm{GCI})}{2}$$

*(注：Roache 网格收敛指数 $\mathrm{GCI}$ 含有 $1.25$ 安全系数，对应约 $95\%$ 即 $2\sigma$ 区间，因此除以 $2$ 以对齐 $1\sigma$ 标准不确定度。)*

#### 1.2 FDA 2D PIV 叶道速度场 10,000 次蒙特卡洛传播（$N_{\mathrm{MC}} = 10{,}000$）
基于 FDA 官方公布的 2D PIV 象限 1（Quadrant 1）实测速度场网格（$\Delta x = \Delta y = 0.3\text{ mm}$；$C_1\text{–}C_6$ 各工况有效流体节点 $6{,}297\text{–}6{,}441$ 个），提取平面速度梯度模 $\dot{\gamma}_{c,q}$ 的 $100$ 个分位数，结合按流量反比缩放的平均停留时间 $\bar{t}_c = \bar{t}_5 \cdot [Q_5 / (Q_c \cdot \xi_Q)]$（$\bar{t}_5 = 0.20\text{ s}$），通过以下分位数平均源率代理量开展抽样：

$$\Phi_c = \frac{1}{100}\sum_{q=1}^{100} C \cdot \left(\mu \cdot \xi_{\mathrm{PIV},c} \cdot \dot{\gamma}_{c,q}\right)^\alpha \cdot \bar{t}_c^{\,\beta}$$

对比三种机制：**Regime A**（等概率无约束抽取猪血 $\mathrm{HO}$、羊血 $\mathrm{ZT}$ 与人血 $\mathrm{GW}$ 常数并叠加组内抖动）、**Regime B**（锁定猪血 $\mathrm{HO}$ 常数：$C = 1.8\times 10^{-8}$，$\alpha = 1.991$，$\beta = 0.765$）与 **Regime C**（在 Regime A 下共享参数计算配对 $\mathrm{RIH}_{\mathrm{MC}} = \Phi(C_i)/\Phi(C_5)$）。

### 2. 核心定量结果汇总

| 层级与不确定度来源 | 对标数据集 / 范围 | $u_{\log_{10}}$ (decades) | 名义 $95\%$ 因子 ($10^{2u}$) | 关键定量发现 |
| :--- | :--- | :---: | :---: | :--- |
| **Tier A：** 全因素盲测总离散度 | Ponnaluri 等 (2023) $\mathrm{fHb}$ ($N=35$) | **1.332** | **460.4×** | 实验室间占 $94.0\%$，工况占 $2.0\%$ |
| **Tier A：** 溶血模块联合离散度 | Yu 等 (2017) 四因素 ANOVA ($N=81$) | **1.066** | **135.5×** | 公式 $54.0\%$、常数 $30.2\%$、应力 $3.6\%$ |
| **Tier A：** 采用 $\mathrm{RIH}$ 后实验室间离散 | Ponnaluri 等 (2023) $\mathrm{RIH}_1$/$\mathrm{RIH}_2$ | **0.350** | **5.00×** | 平均 $\mathrm{CV}$ 从 $210.2\%$ 降至 $59.7\%\text{–}84.2\%$ |
| **Tier B：** 仅溶血公式形式 | Yu 等 (2017) Model A/C/D (RMS) | **0.976** | **89.6×** | 受控条件下第一大单因素不确定度源 |
| **Tier B：** 仅幂律经验常数 | Yu 等 (2017) $\mathrm{HO}$/$\mathrm{ZT}$/$\mathrm{GW}$ (RMS) | **0.746** | **31.0×** | 跨物种常数混用主导 $30.2\%$ 总方差 |
| **Tier B：** 仅粘性标量应力不变量 | Yu 等 (2017) $\sigma_b$/$\sigma_p$/$\sigma_{vm}$ (RMS) | **0.249** | **3.15×** | 纯层流粘性定义；不含 RANS 雷诺应力 |
| **Tier B：** 猪血常数与流量输入 | Mohammadi 等 (2022) PCE | **0.193** | **2.43×** | $\mathrm{CoV} = 43.4\%\text{–}48.4\%$ |
| **Tier B：** 5 项物理与运行输入 | Karimi 等 (2021) PCE | **0.169** | **2.18×** | 固定常数时血液粘度主导 RHI 变异 |
| **Tier B：** 粘度、流量与 PIV 噪声 | 本研究（Regime B，锁定 $\mathrm{HO}$） | **0.144** | **1.94×** | $0.137\text{–}0.153\text{ dec}$；$\mathrm{RIH}_{\mathrm{MC}}$ 为 $0.099\text{–}0.121\text{ dec}$ |
| **Tier B：** RANS 全局 $\mathrm{NIH}$ 网格 $\mathrm{GCI}$ | Good & Manning (2020) ($1.9\text{M–}9.4\text{M}$) | **0.021** | **1.10×** | $\mathrm{GCI} = 10.3\%$ |
| **Tier B：** LES 网格分辨率 | Xiang 等 (2023) ($8.26\text{M–}30.9\text{M}$) | **0.0083** | **1.04×** | $\mathrm{HI}_{\text{diff}} = -1.92\%$ |
| **Tier B：** $C_5$ 入口边界条件敏感性 | Xiang 等 (2023) | **0.0039** | **1.02×** | $\delta < 0.91\%$ |

### 3. 监管可信度分级映射（ASME V&V 40 / VVUQ 40.1-2026 / FDA 2023）

| ASME V&V 40 维度与因子 | FDA (2023) 证据分类 | 建议严格度与审评行动 |
| :--- | :--- | :--- |
| **Applicability：** QoI 与 COU 相关性 | 前置界定：COU Definition | 将 COU 限定为相对比较排序（$\mathrm{RIH}$）或最坏工况识别；拒绝未标定绝对 $\mathrm{fHb}$。 |
| **Validation (Model)：** Model Form | Cat. 6（涌现行为）& Cat. 7（合理性） | 最高严格度：锁定公式与粘性应力不变量，排除未验证雷诺应力，并验证高流量溶血上升（如 $C_6$）。 |
| **Validation (Model)：** Model Inputs | Cat. 8（COU UQ 与输入敏感性） | 高严格度：锁定物种匹配 $(C,\alpha,\beta)$ 并传播血液粘度与流量 UQ（$0.144\text{–}0.169\text{ dec}$）。 |
| **Validation (Comparator)：** 样本与条件 | Cat. 3（台架验证结果） | 采用同供体、同环路的配对相对实验比值，并计入基准工况实验测量误差。 |
| **Validation (Assessment)：** 输出对比 | Cat. 2（标定）vs. Cat. 3（验证） | 严格将基准点（如 $C_5$）归一化定性为 Cat. 2 标定，在独立非设计工况完成 Cat. 3 验证。 |
| **Verification：** 离散、求解与使用误差 | Cat. 1（代码验证）& Cat. 8（计算验证） | 针对叶顶/蜗壳高剪切区验证溶血网格收敛性；用参数锁文件核查单位与常数输入。 |

---

## 📊 论文核心图表展示

| Figure 1 — 跨实验室偏差与离散度坍缩 | Figure 2 — 逐工况轮廓（绝对 $\mathrm{fHb}$ vs. $\mathrm{RIH}$） |
| :---: | :---: |
| <img src="results/fig1_interlab_dispersion_and_rih.png" alt="Figure 1" width="100%"/> | <img src="results/fig2_condition_profiles_fhb_vs_rih.png" alt="Figure 2" width="100%"/> |
| **Figure 3 — 四因素 ANOVA ($N=81$) 与 GUM 层级** | **Figure 4 — 喷嘴物理对照与 PIV 蒙特卡洛** |
| <img src="results/fig3_uq_hierarchy_and_anova.png" alt="Figure 3" width="100%"/> | <img src="results/fig4_dual_benchmark_and_piv_mc.png" alt="Figure 4" width="100%"/> |

---

## ⚙️ 复现方法与仓库结构

```text
.
├── README.md / README.zh-CN.md             # 中英双语主页（顶部一键切换）
├── assets/                                 # SVG 动态横幅、动态图表与项目图标
├── data/                                   # 原始提取数据集与 RIS 参考文献库
│   ├── ponnaluri2023_fig11_digitized.csv   # 100 行 FDA 血泵盲测溶血提取值
│   ├── ponnaluri2023_table3_metadata.csv   # 24 个提交组求解器与网格元数据
│   ├── yu2017_table3.csv                   # Yu (2017) 平衡 3×3×3×3 (N=81) 与 F/G 原始数据
│   ├── bioeng2023_sensitivity_extracted.csv# Xiang (2023) LES 网格与入口边界原始数据
│   ├── consolidated_evidence_matrix.csv    # 8 项基准研究综合证据矩阵
│   └── NIWpaper_references.ris             # 全部 25 篇参考文献 RIS 数据库
├── scripts/                                # 统计计算、蒙特卡洛、出图与手稿生成脚本
│   ├── analyze_uncertainty.py              # 双因素方差分解与混杂审计
│   ├── piv_monte_carlo_uq.py               # 10,000 次 PIV 叶道蒙特卡洛传播
│   ├── run_full_synthesis.py               # 四因素 ANOVA、GUM 层级与图 1–3 生成
│   ├── generate_fig4.py                    # 双基准对照与 PIV 蒙特卡洛图 4 生成
│   └── make_300dpi_figs.py                 # 300 DPI 投稿高清图导出
├── results/                                # 统计汇总 CSV 与高清结果图
└── submission_Artificial_Organs/           # 论文定稿（DOCX/PDF）、Title Page、Cover Letter 与 300 DPI 主图
```

### 一键复现步骤

```bash
pip install numpy pandas scipy matplotlib openpyxl python-docx
python scripts/analyze_uncertainty.py
python scripts/piv_monte_carlo_uq.py
python scripts/make_300dpi_figs.py
```

*(注：运行 `piv_monte_carlo_uq.py` 需先从官方仓库 [OSEL-DAM/CFD-and-Blood-Damage-Benchmarks](https://github.com/OSEL-DAM/CFD-and-Blood-Damage-Benchmarks) 下载 2D PIV Excel 速度场文件并置于 `data/fda_benchmarks/` 下。)*

---

## 📚 文献引用与参考文献库

全篇 25 篇参考文献的完整题录已收录于 [`data/NIWpaper_references.ris`](data/NIWpaper_references.ris)。若您在研究或审评中使用本数据集或不确定度框架，欢迎引用：

```bibtex
@article{Yu2026FDAPumpUQ,
  author  = {Yu, Dengtao},
  title   = {Uncertainty Decomposition of Hemolysis Predictions for Benchmark Centrifugal Blood Pump and Nozzle Experimental Comparators},
  journal = {Artificial Organs},
  year    = {2026},
  note    = {Submitted; open-source data and scripts at https://github.com/destinYU006/fda-pump-hemolysis-uq-vv40}
}
```
