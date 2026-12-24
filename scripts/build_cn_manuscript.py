import os
import docx
from docx.shared import Pt, Inches
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

os.makedirs("submission_Artificial_Organs", exist_ok=True)


def set_cn_font(run, size_pt=12, bold=False, italic=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic


def init_doc():
    doc = docx.Document()
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    style.font.size = Pt(12)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)
    return doc


def add_p(doc, text, size=12, bold=False, italic=False, style_name=None):
    p = doc.add_paragraph(style=style_name) if style_name else doc.add_paragraph()
    r = p.add_run(text)
    set_cn_font(r, size_pt=size, bold=bold, italic=italic)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    set_cn_font(r, size_pt=14 if level == 1 else 12, bold=True)
    return p


def add_table(doc, headers, rows, caption=None, footnote=None):
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(8)
        pc.paragraph_format.space_after = Pt(3)
        rc = pc.add_run(caption)
        set_cn_font(rc, size_pt=10.5, bold=True)
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    for j, h in enumerate(headers):
        p = hdr_cells[j].paragraphs[0]
        r = p.add_run(h)
        set_cn_font(r, size_pt=9.5, bold=True)
    for i, row in enumerate(rows):
        cells = table.rows[i + 1].cells
        for j, val in enumerate(row):
            p = cells[j].paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(str(val))
            set_cn_font(r, size_pt=9.5)
    if footnote:
        pf = doc.add_paragraph()
        pf.paragraph_format.space_before = Pt(3)
        pf.paragraph_format.space_after = Pt(6)
        rf = pf.add_run(footnote)
        set_cn_font(rf, size_pt=9.5, italic=True)
    else:
        doc.add_paragraph()


doc = init_doc()

# 标题
add_p(doc, "基准离心血泵与喷嘴实验对标模型溶血预测的不确定度分解", size=15, bold=True)

# 摘要
add_heading(doc, "摘要", level=1)
abs_parts = [
    ("背景：", "计算流体动力学（CFD）已用于医疗器械在 ASME V&V 40-2018、ASME VVUQ 40.1-2026 及 2023 年 FDA 可信度指南下的临床前血液相容性评估，但针对 FDA 基准离心血泵的跨实验室溶血预测结果仍相差三至四个数量级。"),
    ("方法：", "参考测量不确定度表示指南（GUM）建立对数尺度不确定度预算（u_log10，单位：数量级 decades），综合分析涵盖 FDA 血泵、喷嘴对标实验、正交因子流变测试、多项式混沌随机 CFD 及网格收敛性的八项同行评审基准研究，并在 FDA 官方粒子图像测速（PIV）叶道速度场（C1–C6 工况，每工况 6,297–6,441 个有效流体节点）上开展 10,000 次蒙特卡洛敏感性传播分析。"),
    ("结果：", "在血泵盲测数据集中，实验室间差异占 log10(fHb) 总方差的 94.0%（总标准差 SD = 1.333 decades；逐工况名义 95% 因子为 482×–1,146×），运行工况仅占 2.0%。单因素湍流模型回归（R² = 70.5%）存在混杂效应：同采用 k-ω SST 的提交结果仍跨越 2.2 个数量级（实验均值的 0.87×–135.59×）。基于平衡正交数据（N = 81）的四因素方差分析（ANOVA）表明，溶血公式形式占方差的 54.0%，幂律经验常数占 30.2%，标量应力定义占 3.6%。相对归一化（RIH1、RIH2）使实验室间平均变异系数（CV）从 210.2% 降至 63.3%–84.2%（合并 log10 SD = 0.350 decades），与喷嘴体外实验的跨实验室离散度（54%–85% CV）处于同一量级。PIV 蒙特卡洛传播中，锁定猪血常数（0.137–0.153 decades）或采用 RIH 归一化（0.099–0.121 decades）均使 u_log10 较无约束常数（0.650–0.738 decades）降低 5–6 倍。"),
    ("结论：", "监管申报应以相对排序使用环境（RIH）替代未标定的绝对 fHb 终点指标，锁定物种匹配的经验常数与粘性标量应力不变量，并将基准工况标定与非设计工况验证严格区分。"),
]
for lbl, txt in abs_parts:
    p = doc.add_paragraph()
    r1 = p.add_run(lbl)
    set_cn_font(r1, bold=True)
    r2 = p.add_run(txt)
    set_cn_font(r2)

p_kw = doc.add_paragraph()
r_k1 = p_kw.add_run("关键词：")
set_cn_font(r_k1, bold=True)
r_k2 = p_kw.add_run("FDA 基准血泵；FDA 喷嘴；溶血；不确定度分解；GUM；ASME V&V 40；ASME VVUQ 40.1；计算流体动力学")
set_cn_font(r_k2)

# 1. 引言
add_heading(doc, "1. 引言", level=1)
add_p(
    doc,
    "计算建模与仿真（CM&S）在心室辅助装置（VAD）及体外离心血泵等机械循环支持器械的临床前安全评价中应用日益广泛 [1,2]。监管审评主要依据 2023 年美国食品药品监督管理局（FDA）发布的 CM&S 可信度指南（规定了九步流程与八类可信度证据）[3]，以及获 FDA 认可的 ASME V&V 40-2018 标准（现由 ASME VVUQ 40 委员会维护）[4]。ASME V&V 40-2018 从验证、确认与适用性三个维度定义了 13 项可信度因子 [4]。其配套技术报告 ASME VVUQ 40.1-2026 以骨科胫骨托最恶劣工况排序为例，说明当使用环境（COU）聚焦相对排序或最恶劣工况识别而非未标定绝对失效阈值时，如何建立模型可信度 [5]；这一思路在概念上可迁移至血泵 VVUQ 评估 [6]。"
)
add_p(
    doc,
    "为提供公开的确认数据，FDA 科学与工程实验室办公室（OSEL）建立了包含双向喷嘴与离心血泵的标准化基准几何模型，并公布了实验压头、粒子图像测速（PIV）流场及猪血体外溶血数据集 [7–9]。在 FDA 血泵盲测跨实验室 CFD 研究（来自 23 个研究组的 24 份提交结果）中，多数团队预测的宏观压头位于实验两倍标准差以内 [10]。然而在提交溶血结果的 8 个团队中，定量预测值相差三至四个数量级 [10]。由于各团队自由组合了求解器、湍流封闭模型、网格、时间步进格式及未公开的溶血常数，组织者在原文中指出无法分离单一建模选择的独立影响 [10]。"
)
add_p(
    doc,
    "缺乏统一误差标尺时，工程师与审评人员难以在 13 项 ASME V&V 40 因子之间权衡离散误差（Discretization Error）与模型形式（Model Form）、模型输入（Model Inputs）或输出对比（Output Comparison），也难以区分 FDA 第 2 类（模型标定证据）、第 3 类（台架验证结果）与第 8 类（COU 计算验证与不确定度量化）证据 [3–5]。本文采用基于测量不确定度表示指南（GUM）的对数不确定度预算 [11]，将八项已发表血泵与喷嘴基准研究的方差分解与 FDA PIV 速度场 10,000 次蒙特卡洛敏感性传播相结合，重点回答三个问题：（1）跨实验室血细胞损伤离散度中，实验室间差异与泵运行工况各自占多大比例？（2）在受控条件下，溶血公式形式、经验常数及标量应力定义相对于网格加密与入口边界条件贡献了多少分散度？（3）在 ASME V&V 40、ASME VVUQ 40.1-2026 及 FDA 八类可信度框架下，应如何界定 COU 范围与各因子的严格程度要求？"
)

# 2. 数据来源与方法
add_heading(doc, "2. 数据来源与方法", level=1)
add_heading(doc, "2.1 多研究证据库", level=2)
add_p(doc, "本研究汇总了涵盖 FDA 离心血泵、FDA 喷嘴实验对标基准及受控剪切溶血测试的八项同行评审研究定量数据（见表 1）：")
bullets = [
    "Ponnaluri 等（2023）[10]：FDA 血泵盲测跨实验室 CFD 研究（24 份提交；其中 8 份报告了 C1–C6 六个工况的溶血预测：2.5–7.0 L/min、2500–3500 rpm）。求解器元数据提取自原文表 3，图 11 柱高（fHb，单位 mg/dL；RIH1 = fHb/fHb5；RIH2 = MIH/MIH5）从 PDF 内嵌无损光栅图像（965 × 1590 px）逐像素数字化提取。以工况 C5 归一化恒等式（RIH = 1.000）校核，数字化误差低于 1%（0.991–1.007），并将数字化 fHb(Ci)/fHb(C5) 与图 11b 中 RIH1 柱高交叉比对以确认内部一致性，共得 N = 100 条观测数据（6 个有效实验室共 35 个 CFD fHb 点、14 个 RIH1 点、25 个 RIH2 点及对应实验均值）。",
    "Herbertson 等（2015）[7]：FDA 喷嘴三实验室体外溶血基准研究（每工况 n = 26–36 次重复），给出了当日重复性（18% CV）、实验室内变异（47%–94% CV）、实验室间变异（54%–85% CV）、配对工况比值（4.24 ± 0.79；18.6% CV）及猪血粘度（4.06 ± 0.58 cP）。",
    "Yu 等（2017）[12]：溶血预测模型综述与受控对比研究，涵盖溶血公式形式（Model A、C、D、F、G）、Heuser 与 Opitz 猪血常数（HO：无量纲分数 HI、应力单位 Pa、时间单位 s 时，C = 1.8 × 10⁻⁸，α = 1.991，β = 0.765）[13]、Zhang 等羊血常数（ZT）[14]、Giersiepen 等人血常数（GW）[15]，以及三种标量应力不变量（σb、σp、σvm）在 250、600 与 1000 s⁻¹ 剪切率下的表现。我们从该综述原文表 3 提取了 Model A、C、D 构成的平衡正交 3 × 3 × 3 析因矩阵（N = 81 个预测值）[12]。",
    "Karimi 等（2021）[16] 与 Mohammadi 等（2022）[17]：基于非侵入式多项式混沌展开（PCE）与 Sobol' 全局敏感性的 FDA 血泵随机 CFD 研究。Karimi 等在固定幂律常数下考察 5 项物理与运行输入（粘度、密度、质量流量、转速、湍流强度）；Mohammadi 等扩展至含 (C, α, β) 在内的 12 项随机输入。",
    "Good 与 Manning（2020）[18] 及 Xiang 等（2023）[19]：FDA 血泵网格与边界条件敏感性基准研究。Good 与 Manning 报告了全局标准溶血指数（NIH）的 Roache 网格收敛指数（190 万–940 万网格下 GCI = 10.3%）以及牛顿/粘弹性流变差异 [18]；Xiang 等测试了大涡模拟（LES）网格加密（826 万–3,090 万单元）及工况 C5 入口速度分布敏感性 [19]。",
    "Morrison 等（2019）[2]：FDA 官方基于 ASME V&V 40-2018 的离心血泵可信度评估案例，对比了速度场预测（COU1）与全工况绝对溶血预测（COU2）的可信度差异。",
]
for b in bullets:
    add_p(doc, b, style_name="List Bullet")

add_heading(doc, "2.2 基于 GUM 的对数不确定度预算与方差分解", level=2)
add_p(
    doc,
    "由于幂律溶血模型（IH = C · τ^α · t^β）中各参数误差呈乘法放大并跨越多个数量级，本文将绝对溶血预测转换至以 10 为底的对数空间：Y_ij = log10(fHb_ij)，建模偏差 ΔY_ij = log10(fHb_CFD,ij / fHb_Exp,j)。参考 GUM 对认知性离散度的预算表达 [11]，定义标准不确定度 u_log10 = s_ΔY（单位：decades），覆盖因子 k = 2 对应的名义扩展不确定度倍数为 U_95× = 10^(2·u_log10)。该倍数用于统一跨研究离散度标尺，而非小样本实验室计数下的正态置信区间。对于文献中报告的相对变异系数（CoV = σ/μ）或有界百分比偏移（δ），分别按 u_log10 = log10(e) · sqrt(ln(1 + CoV²)) 与 |log10(1 + δ)| 换算至对数标准不确定度，其中 GCI 范围除以 2 以对齐标准不确定度。所有不确定度来源分为第一层级 Tier A（多因素综合离散度）与第二层级 Tier B（其余条件固定时的单因素受控敏感性）。"
)
add_p(
    doc,
    "在 Ponnaluri 等（2023）[10] 数据集中，6 个实验室与 6 个工况构成略微非平衡的无重复双因素表（C1 缺失 1 个数据点，总计 N = 35）。我们将 Y_ij 的总平方和 SS_total 分解为运行工况（C1–C6）、实验室间参与者效应以及合并的工况 × 参与者交互/残差项。鉴于单实验室独有的湍流模型（P2 为 Realizable k-ε、P4 为 Spalart–Allmaras、P23 为 Unknown）会混杂单因素 R²，我们在同采用 k-ω SST 的三个提交组（P1、P11、P3s）内部进行分层对比，并将绝对 fHb 与消除前因子 C 的相对指标 RIH1、RIH2 进行对照。随后在提取自 Yu 等（2017）[12] 的平衡 N = 81 析因矩阵上，计算无混杂四因素 ANOVA 及固定其余因素后的单因素均方根标准不确定度。"
)

add_heading(doc, "2.3 演示性 PIV 蒙特卡洛敏感性与不确定度传播分析", level=2)
add_p(
    doc,
    "为在不引入特定 CFD 求解器建模假设的前提下，演示参数锁定与相对归一化在实测血泵流场上的传播效应，我们从 FDA OSEL 仓库 [9] 提取了第一象限叶道二维 PIV 平均速度与标准差网格（Δx = Δy = 0.3 mm；C1–C6 每工况 6,297–6,441 个有效流体节点）。利用中心差分计算局部平面速度梯度幅值 |∇|U|| 作为叶道剪切率代理量（均值 345.1–543.1 s⁻¹；第 95 百分位数 751.3–1,242.5 s⁻¹），每工况提取 100 个分位数（0.5% 至 99.5%）。平均停留时间按流量反比缩放为 t_bar,c = t_bar,5 · [Q_5 / (Q_c · ξ_Q)]，其中 C5 基准停留时间取名义假设值 t_bar,5 = 0.20 s（Q_5 = 6.0 L/min），名义流量抖动 ξ_Q ~ N(1.0, 0.04²)（截断至 [0.8, 1.2]）。"
)
add_p(
    doc,
    "我们在分位平均幂律源项速率 Φ_c = (1/100) Σ_q C · (μ · ξ_PIV,c · γ̇_c,q)^α · t_bar,c^β 上运行 N_MC = 10,000 次蒙特卡洛抽样（固定随机种子），设置三种情景：情景 A 以等离散概率（各 1/3）随机抽取 HO [13]、ZT [14] 或 GW [15] 常数并叠加组内标定抖动（C 取对数正态 σ_lnC = 0.20；α 取正态 3% CV；β 取正态 5% CV），以模拟盲测中跨物种常数混用；同时叠加猪血粘度 μ ~ N(4.06, 0.58²) cP（截断至 [2.0, 7.0] cP）[7]、流量抖动 ξ_Q 及各工况 PIV 梯度测量噪声 ξ_PIV,c ~ N(1.0, σ_rel,c²)（中位相对标准差 5.4%–9.4%，截断至 [0.5, 1.8]）。情景 B 锁定猪血 HO 常数（C = 1.8 × 10⁻⁸，α = 1.991，β = 0.765 [13]）并保留相同的物理与 PIV 噪声。情景 C 计算配对样本下的相对指标 RIH_MC = Φ(C_i)/Φ(C_5)，其中 μ、ξ_Q 与 (C, α, β) 在 C_i 与 C_5 间共享配对抽样，而 PIV 噪声 ξ_PIV,c 按工况独立抽样。"
)
add_p(
    doc,
    "AI 辅助工具披露：在稿件准备过程中，作者使用了大语言模型工具（Gemini, Google）辅助 Python 脚本结构整理与英文语言润色。该工具未决定本研究的试验设计、核心论点或科学结论。作者已对照原始文献与 FDA 官方数据集独立核验了全部数字化数据、运行并审计了所有分析脚本、核对了全部引文与计算结果，并对稿件内容的准确性与学术诚信承担全部责任。"
)

# 3. 结果
add_heading(doc, "3. 结果", level=1)
add_heading(doc, "3.1 绝对溶血预测的跨实验室离散度", level=2)
add_p(
    doc,
    "在 Ponnaluri 等（2023）[10] 的 24 份提交中，16 份未报告溶血结果；另有两份（P5 与 P14）因疑似 fHb 单位或汇报错误被原研究从图 11a 中剔除，但在 RIH2 中予以保留。在剩余 6 份有效 fHb 提交结果（N = 35 个观测点）中，相同运行工况下的预测最大值与最小值之比达 3,699× 至 10,054×（表 2）。C1 与 C2 出现相同的 3,698.9× 比值，源于原图对数纵轴上最低与最高柱顶之间恰好相隔相同的 304 像素。部分高达 3,214–5,371 mg/dL 的上限预测已接近全血总血红蛋白的相当比例，反映出未标定幂律模型的外推失真。各工况 u_log10 介于 1.341 至 1.530 decades 之间（名义 95% 因子 481.6× 至 1,146.3×）。在全部 35 个观测点上，log10(fHb) 总标准差为 1.333 decades（464× 因子），log10(CFD/Exp) 标准差为 1.332 decades（460.4× 因子）。总方差分解（SS_total = 60.387）显示，94.0% 源于实验室间差异，2.0% 源于运行工况（C1–C6），3.9% 归因于合并的工况 × 参与者交互/残差项。"
)

add_heading(doc, "3.2 混杂因素审计与工况逐点趋势分析", level=2)
add_p(
    doc,
    "对建模偏差 ΔY_ij 进行单因素边际回归，得到 turbulence_model 的 R² = 70.5%、hemolysis_model 为 20.0%、log10(cells) 为 10.0%、time_integration 为 2.2%。分层审计证实这些边际 R² 受 6 组样本量与非正交设计的严重混杂。在同采用 k-ω SST 的三个提交组（图 1a）中，平均偏差仍跨越 2.2 个数量级（组内 SD = 0.974 decades，88.9× GUM 因子）：P1 为 -0.063 dec（0.87×），P11 为 +1.013 dec（10.31×），P3s 为 +2.132 dec（135.59×）。即便同用 k-ω SST 且同为拉格朗日幂律模型的 P1 与 P11，两者仍相差 11.8 倍。"
)
add_p(
    doc,
    "将各组预测值归一化至工况 C5（RIH1 与 RIH2）可消去线性前因子 C。在 C1–C4 与 C6 工况上，实验室间平均 CV 从 210.2%（fHb，N = 29）降至 63.3%（RIH1，N = 14）和 84.2%（RIH2，N = 25）。在对数尺度上，|log10(CFD/Exp)| 中位数降低 5–7 倍，从 fHb 的 1.127 decades（四分位距 IQR = 2.242 dec）降至 RIH1 的 0.217 decades（IQR = 0.314 dec）和 RIH2 的 0.163 decades（IQR = 0.318 dec），合并 RIH 标准不确定度为 u_log10 = 0.350 decades（N = 39；图 1b）。分工况剖面（图 2）进一步揭示了汇总指标所掩盖的现象：在绝对 fHb 空间（图 2a）中，P11、P1、P23 等曲线走势大致与实验平行，符合常数选择导致的垂直乘法偏移；但在 C5 对齐后（图 2b–c），非设计工况下仍存在显著偏离——部分模型在低流量/低转速下出现尖峰（C2 时 P23 = 3.43、P2 = 4.84，对比实验 0.68 与 1.63；P5 在 C1 与 C4 分别达 6.69 与 4.49），而在最高流量工况 C6（实验 RIH1 = 3.69、RIH2 = 3.09）时，8 个提交组中有 5 个（P23 = 0.79、P2 = 0.78、P3s = 0.94、P4 = 0.68、P14 = 0.88）仍停留在 1.0 以下。"
)

add_heading(doc, "3.3 正交析因分解与两级 GUM 不确定度层级", level=2)
add_p(
    doc,
    "对提取自 Yu 等（2017）[12] 的平衡 N = 81 析因矩阵进行四因素 ANOVA（总 SD = 1.066 decades，135.5× 因子），结果显示溶血公式形式（A vs. C vs. D）占方差的 54.0%，幂律常数（HO vs. ZT vs. GW）占 30.2%，标量应力定义（σb vs. σp vs. σvm）占 3.6%，剪切率工况占 9.2%，交互与残差占 3.0%（图 3a）。在完全相同的流场下，公式、常数与标量应力合计解释了 87.8% 的受控方差。"
)
add_p(
    doc,
    "将八项研究统一换算至两级 GUM 标尺（图 3b）可见，本构选择与已报道数值离散或边界条件敏感性之间存在 35 至 250 倍的 u_log10 差距。在 Tier A（多因素综合离散度）中，盲测全因素分散度（1.332 dec）与组合溶血模块分散度（1.066 dec）在 RIH 归一化后降至 0.350 dec。在 Tier B（单因素受控敏感性）中，仅溶血公式（0.976 dec）与跨物种常数（0.746 dec）远高于标量应力定义（0.249 dec）、物理与运行输入（Karimi 等 [16] 为 0.169 dec；本文 PIV 蒙特卡洛为 0.144 dec）、RANS 全局 NIH 网格 GCI（0.021 dec [18]）、LES 网格加密（0.0083 dec [19]）及 C5 入口边界条件上界（0.0039 dec [19]）。在单一猪血常数分布内，Mohammadi 等 [17] 报告 MIH 的 CoV 为 43.4%–48.4%（0.193 dec），RHI 的 Sobol' 敏感性由 α（0.49）、C（0.45）和 β（0.09）主导，血液粘度仅占 0.018。"
)

add_heading(doc, "3.4 双基准对标与 PIV 敏感性传播", level=2)
add_p(
    doc,
    "由于 FDA 血泵溶血实验仅在单个实验室完成 [8]，我们采用三实验室 FDA 喷嘴体外基准 [7] 作为跨实验室实验变异性的对标尺度（图 4a）。在喷嘴物理回路中，绝对 MIH 的跨实验室变异为 54%–85% CV（实验室内 47%–94% CV），而将 6 L/min 相对 5 L/min 归一化后，实验 CV 降至 18.6%（4.24 ± 0.79），与当日重复性（18.0% CV）相当。无约束绝对 fHb 的 CFD 离散度（210.2% CV）约为绝对实验跨实验室离散度的 3 倍；RIH1 与 RIH2 归一化（63.3%–84.2% CV）将其拉回绝对多实验室实验的同一量级，但仍比配对实验比值（18.6% CV）宽 3.4–4.5 倍。"
)
add_p(
    doc,
    "在实测叶道 PIV 速度场上的 10,000 次蒙特卡洛演示性传播复现了同向的离散度坍缩（表 3，图 4b）。无约束常数抽样（情景 A）给出 u_log10 = 0.650–0.738 decades（20.0×–30.0×），小于 1.333 decades 的盲测离散度（因情景 A 未纳入公式形式与湍流模型差异）。锁定猪血 HO 常数（情景 B）使 u_log10 降低约 5 倍至 0.137–0.153 decades（1.88×–2.03×），与 Karimi 等 [16] 的三维随机 PCE 结果（0.169 decades）接近。这是因为 log10(Φ) 在一阶近似下可加性分离为 log10(C) + α·log10(μ) + β·log10(t_bar) + log10(<γ̇^α>)，使参数与粘度主导的对数方差对未解析的三维局部峰值幅值不敏感。在配对 RIH_MC 归一化（情景 C）下，C1–C4 与 C6 的 u_log10 进一步降至 0.099–0.121 decades。"
)

# 4. 讨论
add_heading(doc, "4. 讨论", level=1)
add_p(
    doc,
    "上述两级不确定度层级有助于解释为何 FDA 的 ASME V&V 40-2018 案例研究 [2] 在速度场预测（COU1）上满足可信度要求，却在全工况绝对溶血预测（COU2）上未能通过。将均匀剪切流变测试 [12] 与三维旋转血泵对比，也说明了为何仅靠 RIH 消去前因子 C 仍会在 C1、C2、C4 与 C6 留下 0.350 decades 的跨实验室误差与趋势偏离（图 2）。不同于稳态 Couette 流动，离心血泵使红细胞经受毫秒级的叶顶间隙与蜗舌高剪切脉冲：欧拉线性化会偏离拉格朗日迹线积分 [20]，应力型与应变型公式对短时应力峰值响应不同 [21]，Couette 标定的幂律指数 (α, β) 亦缺乏跨几何普适性 [22]。此外，层流下粘性标量应力不变量（σb、σp、σvm）造成 0.249 decades 差异 [12]，而在湍流泵区内将 RANS 雷诺应力直接叠加到粘性应力中，会使有效标量剪切应力虚高一至两个数量级 [23,24]。叠加稳态冻结转子近似与高流量（C6：7.0 L/min）下的 RANS 分离误差，这种湍流应力处理方式可能是 5/8 的模型在 RIH 对齐后仍漏报 C6 溶血激增的原因之一（受限于盲测元数据混杂，目前尚无法直接分离）。最新关于供体间剪切溶血实验变异性的量化研究 [25] 也表明，缺乏不确定度感知标定的确定性绝对点预测在物理上并不适定。"
)
add_p(
    doc,
    "表 4 将本文量化的不确定度边界映射至 ASME V&V 40-2018 的 13 项可信度因子 [4]、ASME VVUQ 40.1-2026 的最恶劣工况排序范式 [5,6] 以及 2023 年 FDA CM&S 指南的八类可信度证据 [3]。据此提出四项监管申报建议："
)
recs = [
    "参照 ASME VVUQ 40.1-2026 的最恶劣构型排序框架 [5]，将 COU 界定为相对排序或最恶劣工况识别，避免使用未标定的绝对 fHb 阈值作为独立安全终点（第 3.1 节）。",
    "将设计点 C5 的基准归一化（RIH 恒等于 1.0）严格归类为 FDA 第 2 类（模型标定）证据 [3]，要求在低流量回流（C1、C2）及高流量激增（C6）工况上提供独立的第 3 类（台架验证）与第 6 类（涌现行为）检验（第 3.2 节），并将 C5 实验基准误差传播至所有 RIH 比值。",
    "将 ASME V&V 40 模型形式与模型输入验证精力 [4,6] 集中于锁定物种匹配的 (C, α, β)、从标量剪切应力中剔除未验证的 RANS 雷诺应力项 [23,24]，并报告第 8 类血液粘度不确定度传播（0.144–0.169 decades）[16]（第 3.3、3.4 节）。",
    "通过机器可读的参数锁定文件与单位审计防范 V&V 40 使用误差（Use Error），避免盲测中普遍漏报幂律常数及 P5、P14 因单位或定义不一致导致绝对 fHb 失效的情况 [10]（第 3.1 节）。",
]
for r in recs:
    add_p(doc, r, style_name="List Number")

add_p(
    doc,
    "研究局限性：1.332–1.333 decades 的跨实验室离散度代表当前非标准化实践（含跨物种常数混用与汇报失误）下的观测上界，而非标定完善 CFD 流程的固有误差下限。盲测数据集仅包含 6 组有效 fHb 观测且呈非正交分布，Tier B 亦合并了层流流变仪数据 [12] 与三维血泵敏感性结果 [16,18,19]。此外，ANOVA 方差占比（公式 54.0%、常数 30.2%）取决于 Yu 等 [12] 所选的特定离散因子水平，离散模型替换与单参数微扰之间的量级对比也以各文献设定范围为前提。同样，10.3% 的 RANS GCI（0.021 decades）[18] 针对全局 NIH 指标，可能低估了应力以 α ≈ 2 次方进入溶血计算的叶顶间隙及蜗舌局部高剪切区的 fHb 离散误差。最后，本文二维第一象限 PIV 蒙特卡洛模型基于 0.3 mm 间距的平面时均速度梯度，平滑了三维边界层与叶顶间隙峰值，因此仅作为相对对数方差坍缩的演示性传播分析，不用于预测三维绝对溶血量。未来在 ASME VVUQ 40 委员会框架下开展的多中心基准测试应强制要求湍流封闭模型、粘性与雷诺应力定义以及锁定幂律常数的正交化披露。"
)

# 5. 结论
add_heading(doc, "5. 结论", level=1)
add_p(
    doc,
    "在 FDA 基准血泵与喷嘴数据集中，CFD 溶血预测的跨实验室离散度（u_log10 = 1.332–1.333 decades；94.0% 为实验室间方差）主要由溶血公式形式与经验幂律常数（0.746–1.066 decades）主导，较已报道的全局 NIH 网格离散（0.021 decades）与 C5 入口边界条件上界（0.004 decades）高出 35 至 250 倍。结合 ASME V&V 40-2018、ASME VVUQ 40.1-2026 及 2023 年 FDA 八类可信度指南，未标定的绝对 fHb 不宜作为独立安全评价终点。通过锁定物种匹配常数与粘性应力不变量、区分基准标定（第 2 类）与非设计工况台架验证（第 3、6 类），并将相对溶血指标（RIH，63.3%–84.2% CV）与 COU 血液粘度不确定度传播（第 8 类）相结合，可将计算离散度拉回至绝对多实验室体外基准实验（54%–85% CV）同一量级，但仍比配对实验比值（18.6% CV）宽 3.4–4.5 倍。"
)

# 致谢与资助 / 作者贡献
add_heading(doc, "致谢与资助声明", level=1)
add_p(
    doc,
    "本研究未接受任何公共、商业或非营利机构的外部资助。作者感谢美国 FDA 科学与工程实验室办公室（OSEL）公开基准血泵 PIV 与跨实验室基准数据集。"
)

add_heading(doc, "作者贡献", level=1)
add_p(
    doc,
    "[姓名缩写]：研究构思与设计、数据收集与提取、统计分析与蒙特卡洛传播、数据解析、论文初稿撰写、论文关键修订及终稿审定。"
)

# 参考文献
add_heading(doc, "参考文献", level=1)
refs = [
    "1. Morrison TM, Pathmanathan P, Adwan M, Margerrison E. Advancing regulatory science with computational modeling for medical devices at the FDA's Office of Science and Engineering Laboratories. Front Med. 2018;5:241.",
    "2. Morrison TM, Hariharan P, Funkhouser CM, Afshari P, Goodin MS, Horner M. Assessing computational model credibility using a risk-based framework: application to hemolysis in centrifugal blood pumps. ASAIO J. 2019;65(4):349–60.",
    "3. U.S. Food and Drug Administration. Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions: Guidance for Industry and Food and Drug Administration Staff. Silver Spring, MD: FDA; 2023.",
    "4. American Society of Mechanical Engineers. Assessing Credibility of Computational Modeling through Verification and Validation: Application to Medical Devices (ASME V&V 40-2018). New York, NY: ASME; 2018.",
    "5. American Society of Mechanical Engineers. An Example of Assessing Computational Model Credibility Using the ASME V&V 40 Risk-Based Framework: Tibial Tray Component Worst-Case Size Identification for Fatigue Testing (ASME VVUQ 40.1-2026). New York, NY: ASME; 2026.",
    "6. Goodin MS, Taskin ME. Establishing the credibility of computational models of blood pumps through verification, validation, and uncertainty quantification. In: Horner M, Bischoff JE, Afshari P, editors. Computational Modeling and Simulation of Medical Devices: Verification, Validation, and Uncertainty Quantification. Cham: Springer; 2026. p. 473–98.",
    "7. Herbertson LH, Olia SE, Daly A, Noatch CP, Smith WA, Kameneva MV, et al. Multilaboratory study of flow-induced hemolysis using the FDA benchmark nozzle model. Artif Organs. 2015;39(3):237–48.",
    "8. Malinauskas RA, Hariharan P, Day SW, Herbertson LH, Buesen M, Steinseifer U, et al. FDA benchmark medical device flow models for CFD validation. ASAIO J. 2017;63(2):150–60.",
    "9. Hariharan P, Aycock KI, Buesen M, Day SW, Good BC, Herbertson LH, et al. Inter-laboratory characterization of the velocity field in the FDA blood pump model using particle image velocimetry (PIV). Cardiovasc Eng Technol. 2018;9(4):623–40.",
    "10. Ponnaluri SV, Hariharan P, Herbertson LH, Manning KB, Malinauskas RA, Craven BA. Results of the interlaboratory computational fluid dynamics study of the FDA benchmark blood pump. Ann Biomed Eng. 2023;51(1):253–69.",
    "11. Joint Committee for Guides in Metrology. Evaluation of Measurement Data: Guide to the Expression of Uncertainty in Measurement (JCGM 100:2008). Sèvres, France: BIPM; 2008.",
    "12. Yu H, Engel S, Janiga G, Thévenin D. A review of hemolysis prediction models for computational fluid dynamics. Artif Organs. 2017;41(7):603–21.",
    "13. Heuser G, Opitz R. A Couette viscometer for short time shearing of blood. Biorheology. 1980;17(1-2):17–24.",
    "14. Zhang T, Taskin ME, Fang HB, Pampori A, Jarvik R, Griffith BP, et al. Study of flow-induced hemolysis using novel Couette-type blood-shearing devices. Artif Organs. 2011;35(12):1180–6.",
    "15. Giersiepen M, Wurzinger LJ, Opitz R, Reul H. Estimation of shear stress-related blood damage in heart valve prostheses: in vitro comparison of 25 aortic valves. Int J Artif Organs. 1990;13(5):300–6.",
    "16. Karimi MS, Razzaghi P, Raisee M, Hendrick P, Nourbakhsh A. Stochastic simulation of the FDA centrifugal blood pump benchmark. Biomech Model Mechanobiol. 2021;20(5):1871–87.",
    "17. Mohammadi R, Karimi MS, Raisee M, Sharbatdar M. Probabilistic CFD analysis on the flow field and performance of the FDA centrifugal blood pump. Appl Math Model. 2022;109:555–77.",
    "18. Good BC, Manning KB. Computational modeling of the Food and Drug Administration's benchmark centrifugal blood pump. Artif Organs. 2020;44(7):E263–76.",
    "19. Xiang WJ, Huo JD, Wu WT, Wu P. Influence of inlet boundary conditions on the prediction of flow field and hemolysis in blood pumps using large-eddy simulation. Bioengineering. 2023;10(2):274.",
    "20. Taskin ME, Fraser KH, Zhang T, Wu C, Griffith BP, Wu ZJ. Evaluation of Eulerian and Lagrangian models for hemolysis estimation. ASAIO J. 2012;58(4):363–72.",
    "21. Lommel M, Froese V, Wolff H, Dirkes N, Vellguth K, Behr M, et al. Experimental investigation of the applicability of the stress-based and strain-based hemolysis models for short-term stress peaks typical for rotary blood pumps. Artif Organs. 2025;49(7):1108–18.",
    "22. Mantegazza A, Tobin NA, Manning KB, Craven BA. Examining the universality of the hemolysis power law model from simulations of the FDA nozzle using calibrated model coefficients. Biomech Model Mechanobiol. 2023;22(2):433–51.",
    "23. Hund SJ, Antaki JF, Massoudi M. On the representation of turbulent stresses for computing blood damage. Int J Eng Sci. 2010;48(11):1325–31.",
    "24. Faghih MM, Sharp MK. Modeling and prediction of flow-induced hemolysis: a review. Biomech Model Mechanobiol. 2019;18(4):845–81.",
    "25. Blum C, Mous M, Steinseifer U, Clauser JC, Neidlin M. Quantifying experimental variability in shear-induced hemolysis to support uncertainty-aware hemolysis models. Ann Biomed Eng. 2025;53(10):2551–61.",
]
for rf in refs:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(rf)
    set_cn_font(r, size_pt=10.5)

# 表格
add_heading(doc, "表格", level=1)
add_table(
    doc,
    ["研究文献", "几何模型", "主要不确定度维度", "核心定量指标"],
    [
        ["Ponnaluri 等 (2023) [10]", "FDA 血泵", "无约束跨实验室 CFD 离散度", "fHb (mg/dL), RIH1, RIH2 (N=74 CFD)"],
        ["Herbertson 等 (2015) [7]", "FDA 喷嘴", "体外跨实验室实验离散度", "MIH CV 54%–85%; 相对比值 18.6% CV"],
        ["Yu 等 (2017) [12]", "剪切流变仪", "公式形式 × 经验常数 × 标量应力 × 剪切率", "平衡 3×3×3×3 析因矩阵 (N=81)"],
        ["Karimi 等 (2021) [16]", "FDA 血泵", "5 项物理/运行输入（固定 C,α,β）", "RHI CoV ~40% (Sobol' PCE)"],
        ["Mohammadi 等 (2022) [17]", "FDA 血泵", "12 项输入（含 C, α, β）", "MIH CoV 43.4%–48.4%; RHI Sobol'"],
        ["Good & Manning (2020) [18]", "FDA 血泵", "网格 GCI (1.9M–9.4M) 与流变模型", "NIH GCI = 10.3%; C1 工况 WSS +16%"],
        ["Xiang 等 (2023) [19]", "FDA 血泵", "LES 网格 (8.26M–30.9M) 与入口边界", "HI_diff = -1.92% (网格), <0.91% (边界)"],
        ["Morrison 等 (2019) [2]", "FDA 血泵", "ASME V&V 40 可信度因子", "RH 实验不确定度 ±0.4; C1 误差 ~40%"],
    ],
    caption="表 1. 本研究综合的多研究证据库汇总。",
    footnote="缩写说明：CFD，计算流体动力学；CoV/CV，变异系数；fHb，血浆游离血红蛋白；GCI，网格收敛指数；HI，溶血指数；LES，大涡模拟；MIH，修正溶血指数；NIH，标准溶血指数；PCE，多项式混沌展开；RH/RHI，相对溶血指数；RIH1 = fHb/fHb5；RIH2 = MIH/MIH5；WSS，壁面剪切应力。",
)

add_table(
    doc,
    ["工况", "有效组数", "实验 fHb (mg/dL)", "CFD 几何均值", "CFD 范围 (mg/dL)", "最大/最小比", "u_log10 (dec)", "GUM 95% 因子"],
    [
        ["C1 (2.5 L/min, 2500 rpm)", "5", "16.53", "13.83", "0.87–3213.97", "3,698.9×", "1.446", "779.4×"],
        ["C2 (2.5 L/min, 3500 rpm)", "6", "22.86", "39.08", "1.27–4692.04", "3,698.9×", "1.341", "481.6×"],
        ["C3 (4.5 L/min, 3500 rpm)", "6", "36.20", "50.06", "1.30–4952.63", "3,800.3×", "1.348", "496.4×"],
        ["C4 (6.0 L/min, 2500 rpm)", "6", "33.38", "27.88", "0.41–4098.98", "10,054.2×", "1.456", "815.4×"],
        ["C5 (6.0 L/min, 3500 rpm)", "6", "29.96", "41.44", "0.87–5227.69", "6,016.5×", "1.443", "770.3×"],
        ["C6 (7.0 L/min, 3500 rpm)", "6", "101.09", "51.67", "0.74–5370.90", "7,269.5×", "1.530", "1,146.3×"],
    ],
    caption="表 2. Ponnaluri 等（2023）[10] 绝对 fHb 预测的逐工况 GUM 对数不确定度预算。",
    footnote="缩写说明：CFD，计算流体动力学；fHb，血浆游离血红蛋白；GUM，测量不确定度表示指南；u_log10，log10(CFD/Exp) 的标准差（decades）；GUM 95% 因子 = 10^(2·u_log10)。",
)

add_table(
    doc,
    ["工况", "有效 PIV 节点", "平均 |∇|U|| (s⁻¹)", "情景 A u_log10 (无约束)", "情景 B u_log10 (锁定 HO)", "情景 C u_log10 (RIH_MC)"],
    [
        ["C1", "6,437", "345.1", "0.650 (20.0×)", "0.141 (1.92×)", "0.106"],
        ["C2", "6,437", "448.8", "0.657 (20.6×)", "0.139 (1.89×)", "0.099"],
        ["C3", "6,438", "473.5", "0.664 (21.2×)", "0.142 (1.92×)", "0.102"],
        ["C4", "6,441", "366.0", "0.669 (21.8×)", "0.153 (2.03×)", "0.119"],
        ["C5", "6,441", "488.6", "0.679 (22.8×)", "0.149 (1.99×)", "0.000 (基准)"],
        ["C6", "6,297", "543.1", "0.738 (30.0×)", "0.137 (1.88×)", "0.121"],
    ],
    caption="表 3. FDA 血泵 C1–C6 工况下 10,000 次 PIV 蒙特卡洛演示性敏感性传播结果。",
    footnote="缩写说明：HO，Heuser–Opitz 猪血常数；PIV，粒子图像测速；RIH_MC，蒙特卡洛相对溶血指数 Φ(Ci)/Φ(C5)。括号内数值为名义 95% 扩展因子 10^(2·u_log10)。",
)

add_table(
    doc,
    ["ASME V&V 40 维度与因子 [4,5]", "FDA (2023) 证据类别 [3]", "量化 u_log10 (decades)", "建议严格度与监管操作"],
    [
        ["适用性：QoI 与验证活动对 COU 的相关性", "COU 界定（VVUQ 40.1-2026 相对/最恶劣工况框架）", "1.332 dec（绝对）vs. 0.350 dec（RIH）", "将 COU 界定为相对排序（RIH）或最恶劣工况识别；拒收未标定绝对 fHb。"],
        ["确认（模型）：模型形式", "第 6 类（涌现行为）与第 7 类（物理合理性）", "0.976 dec（公式）；0.249 dec（粘性 σ）；叠加雷诺应力可致未量化膨胀 [23,24]", "最高严格度：锁定公式、明确粘性应力不变量、剔除未验证雷诺应力并检验 C6 激增。"],
        ["确认（模型）：模型输入", "第 8 类（COU UQ）对比边界敏感性", "0.746 dec（常数）；0.144–0.169 dec（μ, Q）；0.0039 dec（C5 入口边界）", "高严格度锁定物种匹配 (C, α, β) 并传播粘度不确定度；按目标 COU 评估边界敏感性。"],
        ["确认（对标物）：试验样本与试验条件", "第 3 类（台架验证结果）", "54%–85% CV（绝对 MIH）vs. 18.6% CV（配对比例）", "采用同供体、同回路多工况配对相对比值，并计入 C5 基准实验误差。"],
        ["确认（评估）：输入等价性与输出对比", "第 2 类（标定）vs. 第 3 类（验证）", "C5 为 0.000 dec（标定）vs. 0.350 dec SD（C1–C4, C6 RIH）", "将 C5 归一化严格归为第 2 类标定证据；在独立非设计工况评估输出对比一致性。"],
        ["验证：离散误差、求解器误差与使用误差", "第 1 类（代码）与第 8 类（COU 计算验证）", "0.021 dec（RANS NIH GCI）；0.0083 dec（LES 网格）；P5/P14 单位错误", "针对叶顶/蜗舌高剪切区专门核查溶血网格收敛性；严格管控单位与常数使用误差。"],
    ],
    caption="表 4. 量化血细胞损伤不确定度来源向 ASME V&V 40-2018 可信度因子 [4]、ASME VVUQ 40.1-2026 [5] 与 FDA（2023）可信度证据类别 [3] 的风险分级映射。",
    footnote="缩写说明：COU，使用环境；QoI，关注物理量；RANS，雷诺平均 Navier–Stokes；RIH，相对溶血指数；UQ，不确定度量化。",
)

# 图注
add_heading(doc, "图注", level=1)
legends = [
    "图 1. (a) Ponnaluri 等（2023）[10] 中 6 个有效 fHb 提交组的跨实验室建模偏差 log10(fHb_CFD / fHb_Exp)，显示同采用 k-ω SST 的组别仍跨越超过 2 个数量级。(b) C1–C4 与 C6 工况下绝对 fHb 与相对指标 RIH1、RIH2 的实验室间平均变异系数（CV）对比。",
    "图 2. Ponnaluri 等（2023）[10] 中实验测量值与各 CFD 提交组在 C1–C6 工况下的逐点剖面对比：(a) 绝对 fHb（对数坐标），(b) RIH1 (fHb/fHb5)，(c) RIH2 (MIH/MIH5)。",
    "图 3. (a) 提取自 Yu 等（2017）[12] 的平衡 N = 81 析因数据集的四因素 ANOVA 方差占比分解。(b) 跨研究两级 GUM 标准不确定度层级（u_log10，单位 decades，附名义 95% 扩展因子 10^(2u)）。",
    "图 4. (a) FDA 喷嘴体外实验跨实验室 CV [7] 与 FDA 血泵 CFD 跨实验室 CV [10] 的双基准对比。(b) 情景 A、B、C 下 FDA PIV 叶道速度场 C1–C6 工况的 10,000 次蒙特卡洛演示性敏感性传播结果。",
]
for lg in legends:
    add_p(doc, lg)

out_path = "submission_Artificial_Organs/Main_Manuscript_CN.docx"
doc.save(out_path)
print("Generated:", out_path)
