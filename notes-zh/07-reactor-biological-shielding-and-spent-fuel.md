# 07 · 压水堆主生物屏蔽与乏燃料干式贮存容器工程设计

> **章节提要**：将前六章的 NIST XCOM 截面、宽束积累因子、中子移出/慢化与 ICRP-74 剂量学理论综合应用于两类核心核工程屏蔽问题：（1）**压水堆（PWR）径向主生物屏蔽**——定量评估一回路冷却水 $^{16}\text{O}(n,p){}^{16}\text{N}$ 活化产生的 $6.129\text{ MeV}$ 高能瞬发 $\gamma$、堆芯泄漏快中子及次级俘获 $\gamma$ 穿透“轻水 + 碳钢热屏蔽/压力容器 + 混凝土生物屏蔽墙”的输运耦合；（2）**乏燃料干式贮存容器（Dry Cask）**——针对长冷却期 $^{137}\text{Cs}$ 裂变产物、$^{60}\text{Co}$ 结构活化 $\gamma$ 与次锕系核素自发裂变中子，分析“碳钢 + 铅 + 含硼聚乙烯 + 碳钢”复合壁体的宽束剂量率、Broder/Kitazume 排布权衡及 GB 18871-2002 / IAEA SSR-6 限值符合性。

---

## 1. 压水堆（PWR）主生物屏蔽设计

压水堆满功率运行期间，环绕反应堆压力容器（RPV）与一回路主管道的径向主生物屏蔽必须同时抑制三类耦合辐射场（Shultis & Faw，《*Radiation Shielding*》，第 10–11 章）：

1. **堆芯瞬发裂变与非弹性/俘获 $\gamma$ 射线：** 连续裂变光子谱（$0.5\text{–}7\text{ MeV}$），叠加碳钢热屏蔽及 RPV 壁内 $^{56}\text{Fe}(n,\gamma)^{57}\text{Fe}$ 产生的 $7.63\text{ MeV}$ 硬俘获 $\gamma$ 以及轻水反射层 $^{1}\text{H}(n,\gamma)^{2}\text{H}$ 放出的 $2.223\text{ MeV}$ 俘获光子。
2. **堆芯泄漏快中子与超热中子：** 逃逸出活性区与下降环腔的裂变中子（$\bar{E} \approx 2.0\text{ MeV}$），既决定 RPV 钢材的快中子辐照脆化（$E > 1\text{ MeV}$ 积分注量），也在主混凝土生物屏蔽墙内部诱导次级俘获 $\gamma$ 与热释热。
3. **一回路冷却水 $^{16}\text{N}$ 活化高能 $\gamma$（$6.129\text{ MeV}$）：** 能量高于 $10.2\text{ MeV}$ 阈值的快中子与冷却水中的氧发生吸热 $(n,p)$ 核反应：

$$^{16}\text{O} + n_{\text{fast}} \longrightarrow\ ^{16}\text{N} + p \quad (Q = -9.64\text{ MeV}, \; E_{\text{th}} \approx 10.2\text{ MeV})$$

$$^{16}\text{N} \xrightarrow{T_{1/2} = 7.13\text{ s}} {}^{16}\text{O}^* + \beta^- \longrightarrow\ {}^{16}\text{O} + \gamma \quad \begin{cases} 6.129\text{ MeV} & (67.0\%) \\ 7.115\text{ MeV} & (4.9\%) \end{cases}$$

由于一回路冷却水从堆芯出口流经主管道与蒸汽发生器的输运时间仅 $2\text{–}5\text{ s}$（与半衰期 $T_{1/2} = 7.13\text{ s}$ 相当），$^{16}\text{N}$ 在功率运行期间主导了整个一回路隔间的外照射 $\gamma$ 剂量场，而在停堆后两分钟内即迅速衰减 $10^3\times$ 以上。

### 1.1 $6.129\text{ MeV}$ 高能衰减与电子对主导机制

不同于 $^{137}\text{Cs}$（$0.662\text{ MeV}$）或 $^{60}\text{Co}$（$1.25\text{ MeV}$），$6.129\text{ MeV}$ 光子远高于 $2 m_e c^2 = 1.022\text{ MeV}$ 的电子对产生阈值。表 1 汇总了由 `shielding.attenuation.hvl_tvl` 与 `shielding.nist_xcom.interaction_fractions` 算得的 $6.129\text{ MeV}$ 精确 NIST XCOM 参数：

| 屏蔽材料 | $\rho$（$\text{g/cm}^3$） | $\mu$（$\text{cm}^{-1}$） | 半值层 HVL（cm） | 什值层 TVL（cm） | 光电效应 | 康普顿散射 | 电子对效应 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **轻水（$\text{H}_2\text{O}$）** | 1.00 | 0.0274 | 25.26 | 83.92 | 0.0% | 87.6% | 12.4% |
| **含硼聚乙烯（BPE）** | 0.95 | 0.0259 | 26.76 | 88.90 | 0.0% | 90.4% | 9.6% |
| **普通混凝土** | 2.30 | 0.0617 | 11.24 | 37.33 | 0.0% | 80.4% | 19.5% |
| **碳钢（Fe）** | 7.87 | 0.2403 | 2.88 | 9.58 | 0.1% | 65.5% | **34.4%** |
| **铅（Pb）** | 11.34 | 0.4990 | 1.39 | 4.61 | 2.2% | 38.3% | **59.5%** |
| **钨（W）** | 19.25 | 0.7974 | 0.87 | 2.89 | 1.5% | 41.4% | **57.1%** |

表 1 直接揭示了两条关键工程规律：
- **混凝土半值层放大近三倍：** 相比 $^{137}\text{Cs}$ 的 $3.94\text{ cm}$，混凝土对 $6.129\text{ MeV}$ 光子的 HVL 增至 $11.24\text{ cm}$，这解释了为何压水堆一回路隔间墙与主生物屏蔽墙需要 $1.2\text{–}2.0\text{ m}$ 厚的结构混凝土；
- **高 $Z$ 材料进入电子对效应主导区：** 铅中电子对效应占比高达 $59.5\%$、钢中达 $34.4\%$，所产生的高能正负电子引发韧致辐射与 $0.511\text{ MeV}$ 湮没辐射，使 ANSI/ANS-6.4.3 表格中 $6\text{ MeV}$ 深穿透积累因子显著抬升。

### 1.2 压水堆径向主生物屏蔽基准算例

考虑一等效点源活度 $10\text{ TBq}$（$10^4\text{ GBq}$）的一回路 $^{16}\text{N}$ 源项，受照点位于径向距离 $r = 3.0\text{ m}$ 处，其间布置经典三层径向主屏蔽：

$$\text{屏蔽叠层：} \underbrace{20\text{ cm H}_2\text{O}}_{\text{下降环腔}} \;+\; \underbrace{20\text{ cm 碳钢}}_{\text{热屏蔽 + RPV 壁}} \;+\; \underbrace{150\text{ cm 混凝土}}_{\text{主生物屏蔽墙}} \quad (x_{\text{tot}} = 190\text{ cm},\; \rho x = 522.4\text{ g/cm}^2)$$

调用 `shielding.dosimetry.point_source_dose_rate`（ICRP-74 AP 转换）与 `shielding.attenuation.attenuate_neutrons` 计算结果如下：

| 屏蔽层 | 厚度（cm） | $6.129\text{ MeV}$ 光学厚度（mfp） | 快中子移出厚度 $\Sigma_R x$ | 面密度（$\text{g/cm}^2$） | 主要工程功能 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **轻水（$\text{H}_2\text{O}$）** | 20.0 | 0.55 | 2.06 | 20.0 | 快中子弹性慢化、堆芯与热屏冷却 |
| **碳钢（Fe）** | 20.0 | 4.81 | 3.36 | 157.4 | 一回路承压边界、快中子非弹性散射、吸收 $\gamma$ 释热 |
| **普通混凝土** | 150.0 | 9.25 | 12.90 | 345.0 | $6.13\text{ MeV}$ 高能 $\gamma$ 主衰减与结构生物屏蔽墙 |
| **复合总计** | **190.0** | **14.61** | **18.32** | **522.4** | $\gamma$ 与快中子协同生物防护隔离 |

- **裸源 $^{16}\text{N}$ 有效剂量率**（$r = 3.0\text{ m}$）：$\dot{E}_0 = \mathbf{391.7\text{ mSv/h}}$（$3.92 \times 10^5\ \mu\text{Sv/h}$）；
- **窄束未碰撞剂量率**：$\dot{E}_{\text{unc}} = 0.188\ \mu\text{Sv/h}$（对 $6.129$ 与 $7.115\text{ MeV}$ 两条谱线剂量加权光学厚度 $X = 14.56\text{ mfp}$）；
- **宽束屏蔽后有效剂量率（Broder $B_{\text{eff}} = 8.02$）**：$\dot{E}_{\text{broad}} = \mathbf{1.51\ \mu\text{Sv/h}}$（Kitazume 模型：$1.51\ \mu\text{Sv/h}$，$B_{\text{eff}} = 8.04$），满足 **GB 18871-2002** 与 **ICRP-103** 的 $2.5\ \mu\text{Sv/h}$ 非限制区边界设计限值；
- **快中子移出衰减**：$T_{\text{fast}} = \exp(-18.32) = \mathbf{1.11 \times 10^{-8}}$；碳钢加混凝土对热中子的透射率为 $2.04 \times 10^{-3}$（实际工程中通常在混凝土内表面掺入含硼骨料或硼砂衬层，以进一步压低 $^{56}\text{Fe}$ 与 $^{40}\text{Ca}$ 俘获 $\gamma$）。

> **热应力设计约束**：混凝土内部的核释热率必须控制在 $\sim 10\text{ mW/cm}^3$ 以下（温升 $\Delta T \lesssim 30\text{–}40^\circ\text{C}$），以防结晶水脱水与热致开裂。将 $20\text{ cm}$ 碳钢热屏蔽与压力容器置于混凝土**上游**，可在射线进入混凝土前先吸收约 $99\%$ 的堆芯 $\gamma$ 热沉积。

---

## 2. 乏燃料干式贮存容器（Dry Cask）屏蔽设计

压水堆乏燃料组件（典型卸料燃耗 $40\text{–}50\text{ GWd/tHM}$）在乏燃料水池湿法冷却 $5\text{–}15\text{ 年}$ 后，短寿命裂变产物（$^{131}\text{I}$、$^{140}\text{Ba}/^{140}\text{La}$、$^{95}\text{Zr}/^{95}\text{Nb}$）已基本衰变殆尽。用于长期干式贮存与运输的双用途容器（须满足 **IAEA SSR-6**、**10 CFR 72** 及中国国标 **GB 11806 / GB 18871-2002**）必须同时屏蔽持久存在的混合 $\gamma + n$ 源项：

1. **裂变产物 $\gamma$ 源——$^{137}\text{Cs} / ^{137\text{m}}\text{Ba}$：** 半衰期 $T_{1/2} = 30.08\text{ 年}$，发射 $0.6617\text{ MeV}$ 单能光子（产额 $85.1\%$），在冷却期 $t_c \in [10, 100]\text{ 年}$ 内主导总 $\gamma$ 活度。
2. **结构件活化 $\gamma$ 源——$^{60}\text{Co}$：** 由因科镍合金格架与不锈钢管座经 $^{59}\text{Co}(n,\gamma)^{60}\text{Co}$ 活化产生（$T_{1/2} = 5.271\text{ 年}$，发射 $1.1732$ 与 $1.3325\text{ MeV}$ 两条高能光子）。虽然总贝可勒尔活度低于 $^{137}\text{Cs}$，但 $^{60}\text{Co}$ 的**裸源比剂量常数高出 $4.1\times$**（$302.5$ 对比 $73.1\ \mu\text{Sv/h}\cdot\text{m}^2/\text{GBq}$），且在铅中的**半值层接近 $2\times$**（$1.056$ 对比 $0.581\text{ cm}$），因此在冷却初期 $5\text{–}20\text{ 年}$ 内往往是决定容器壁厚的主控核素。
3. **超铀次锕系中子源——$^{244}\text{Cm}$：** $^{244}\text{Cm}$（$T_{1/2} = 18.1\text{ 年}$）的自发裂变叠加 $\text{UO}_2$ 中氧的 $(\alpha,n)$ 反应产生类 Watt 快中子谱（$\bar{E} \approx 2\text{ MeV}$），要求容器壁体集成含氢 + $^{10}\text{B}$ 中子屏蔽层。

### 2.1 复合干式容器壁体结构（Web 端“压水堆乏燃料干式容器”预设）

`docs/app.js` 内置的工程预设对应一套总厚 $30.0\text{ cm}$、面密度 $173.9\text{ g/cm}^2$ 的四层复合干式容器壁体：

$$\text{壁体结构：} \underbrace{4.0\text{ cm 碳钢}}_{\text{内密封筒}} \;+\; \underbrace{10.0\text{ cm 铅}}_{\text{主 }\gamma\text{ 屏蔽层}} \;+\; \underbrace{14.0\text{ cm 含硼聚乙烯}}_{\text{中子慢化 + }^{10}\text{B 俘获}} \;+\; \underbrace{2.0\text{ cm 碳钢}}_{\text{外保护壳体}}$$

表 2 汇总了距容器 $r = 2.0\text{ m}$ 法规校核平面（IAEA SSR-6 / 10 CFR 72 规定专运模式下 $2\text{ m}$ 处剂量率 $\le 100\ \mu\text{Sv/h}$）上的精确宽束光子衰减（Broder 与 Kitazume）及双群中子屏蔽结果：

| 源项（校核距离 $r = 2.0\text{ m}$） | 裸源 $\dot{E}_0$ | 总光学厚度 $X$（mfp） | 窄束 $\dot{E}_{\text{unc}}$ | Broder $B_{\text{eff}}$ | Broder $\dot{E}_{\text{broad}}$ | Kitazume $\dot{E}_{\text{broad}}$ | 总衰减倍数 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$10\text{ TBq}$ $^{137}\text{Cs}$**（$0.662\text{ MeV}$） | $182.8\text{ mSv/h}$ | $16.51$ | $0.0123\ \mu\text{Sv/h}$ | $23.69$ | **$0.292\ \mu\text{Sv/h}$** | $0.282\ \mu\text{Sv/h}$ | $6.26 \times 10^5\times$ |
| **$1\text{ TBq}$ $^{60}\text{Co}$**（$1.17 / 1.33\text{ MeV}$） | $75.6\text{ mSv/h}$ | $9.92$ | $3.975\ \mu\text{Sv/h}$ | $8.04$ | **$31.97\ \mu\text{Sv/h}$** | $30.89\ \mu\text{Sv/h}$ | $2.37 \times 10^3\times$ |

同期 $30.0\text{ cm}$ 复合壁体对中子的屏蔽性能：
- **快中子移出：** $\sum \Sigma_{R,i} x_i = 3.84 \implies T_{\text{fast}} = \mathbf{2.15 \times 10^{-2}}$（其中 $14\text{ cm}$ 含硼聚乙烯贡献 $1.65\text{ mfp}$，叠加 $10\text{ cm}$ 铅与 $6\text{ cm}$ 碳钢的非弹性移出）；
- **热中子吸收：** $\sum \Sigma_{a,i} x_i = 27.26 \implies T_{\text{th}} = \mathbf{1.45 \times 10^{-12}}$，热中子通过 $^{10}\text{B}(n,\alpha){}^{7}\text{Li}$ 转化为 $0.478\text{ MeV}$ 软俘获 $\gamma$，并由最外层 $2.0\text{ cm}$ 碳钢壳体进一步吸收。

![50 cm 多层反应堆复合屏蔽体 γ 与快中子深度衰减剖面](../assets/figures/04-composite-shield-profile.svg)

---

## 3. 叠层排布物理效应与热工–力学约束的工程权衡

第 2 章已指出：未碰撞透射率 $\exp(-\sum \mu_i x_i)$ 严格与层序无关，但宽束剂量 $B_{\text{eff}}\exp(-\sum \mu_i x_i)$ 在 Kitazume 模型下**显著依赖屏蔽层顺序**。以 $1\text{ TBq}$ $^{60}\text{Co}$（$r = 2.0\text{ m}$）对比干式容器两种排布方案：

| 容器壁体排布顺序（源侧 $\to$ 探测器侧） | 窄束 $\dot{E}_{\text{unc}}$ | Kitazume $B_{\text{eff}}$ | Kitazume $\dot{E}_{\text{broad}}$ | 工程可行性评价 |
| :--- | :---: | :---: | :---: | :--- |
| **碳钢 (4) $\to$ 铅 (10) $\to$ 含硼 PE (14) $\to$ 碳钢 (2)** *（工业标准）* | $3.975\ \mu\text{Sv/h}$ | $7.77$ | $30.89\ \mu\text{Sv/h}$ | 工业标准构型：内侧铅层导出衰变热，并保护高分子含硼聚乙烯免受强内壁 $\gamma$ 辐解与 $>150^\circ\text{C}$ 高温老化 |
| **碳钢 (4) $\to$ 含硼 PE (14) $\to$ 铅 (10) $\to$ 碳钢 (2)** *（反置顺序）* | $3.975\ \mu\text{Sv/h}$ | $5.73$ | $22.78\ \mu\text{Sv/h}$ | 光子积累因子降低 $26\%$，但高分子聚合物置于内侧在高温与高剂量率下迅速热老化与辐照分解 |

这一经典权衡集中体现了真实核工程屏蔽设计的本质：单纯从光子输运角度看，将高 $Z$ 铅层放在低 $Z$ 含硼聚乙烯外侧更能“清扫”前向康普顿散射光子；然而**衰变热导出、高分子材料耐热/耐辐解上限以及圆柱径向几何重量经济性**（将高密度铅布置在较小内径处可大幅削减整罐质量）共同决定了“内铅外硼聚乙烯、外覆结构钢壳吸收 $0.478\text{ MeV}$ 硼俘获光子”的标准构型。

---

## 4. 可复现 Python 数值校验脚本

第 1–3 节全部基准数值均可通过 `shielding` 软件包直接复现：

```python
from shielding import ShieldLayer, point_source_dose_rate, attenuate_neutrons

# 1. 压水堆主生物屏蔽：10 TBq N-16 @ 3.0 m
pwr = [ShieldLayer("water", 20.0), ShieldLayer("steel", 20.0), ShieldLayer("concrete", 150.0)]
n16_res = point_source_dose_rate(1e4, 3.0, isotope="n16", layers=pwr, buildup_method="broder")
print(f"PWR N-16: {n16_res['unshielded_usv_h']/1e3:.1f} mSv/h -> {n16_res['shielded_usv_h']:.2f} uSv/h (B={n16_res['effective_buildup']:.2f})")

# 2. 乏燃料干式贮存容器（30 cm 复合壁体）@ 2.0 m
cask = [ShieldLayer("steel", 4.0), ShieldLayer("lead", 10.0), ShieldLayer("borated_pe", 14.0), ShieldLayer("steel", 2.0)]
cs_res = point_source_dose_rate(1e4, 2.0, isotope="cs137", layers=cask, buildup_method="broder")
co_res = point_source_dose_rate(1e3, 2.0, isotope="co60", layers=cask, buildup_method="broder")
n_res = attenuate_neutrons(cask)
print(f"Cask Cs-137 (10 TBq): {cs_res['shielded_usv_h']:.3f} uSv/h | Co-60 (1 TBq): {co_res['shielded_usv_h']:.2f} uSv/h")
print(f"Cask Neutrons: T_fast={n_res['fast_transmission']:.2e}, T_th={n_res['thermal_transmission']:.2e}")
```

### 核心参考文献与标准
1. J. K. Shultis & R. E. Faw, *Radiation Shielding*, American Nuclear Society (ANS), 2000.
2. G. F. Knoll, *Radiation Detection and Measurement*, 4th ed., John Wiley & Sons, 2010.
3. ANSI/ANS-6.4.3-1991, *Gamma-Ray Attenuation Coefficients and Buildup Factors for Engineering Materials*.
4. ICRP Publication 74 (1996) & ICRP Publication 103 (2007), *Conversion Coefficients and Recommendations for Radiological Protection*.
5. GB 18871-2002，《电离辐射防护与辐射源安全基本标准》（中华人民共和国国家标准）。
