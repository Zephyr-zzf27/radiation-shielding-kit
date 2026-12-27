<div align="center">

# `radiation-shielding-kit`

### 多层 γ/中子辐射屏蔽、Frank–Tamm 切伦科夫电动力学与 ICRP-74 剂量学工具箱

[English](README.md) · **简体中文** · [交互式 Web 应用 (GitHub Pages)](https://zephyr-zzf27.github.io/radiation-shielding-kit/) · [作者学术主页](https://zephyr-zzf27.github.io/)

[![License: MIT](https://img.shields.io/badge/License-MIT-123B5D.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-475569.svg)](pyproject.toml)
[![Physics Tests](https://img.shields.io/badge/物理基准测试-21%2F21%20通过-1F6E5C.svg)](tests/test_shielding.py)
[![Monograph](https://img.shields.io/badge/辐射物理专著-7%20章完整版-9A3412.svg)](notes/07-reactor-biological-shielding-and-spent-fuel.md)

</div>

---

`radiation-shielding-kit`（核工程学术体系 Tier 05 / 05）将经过基准验证的 Python/NumPy/SciPy 数值求解包、全离线零 CDN 交互式 Web 计算实验室（`docs/`）与七章图文专著（`notes/`）整合于一体。全部截面数据、积累因子公式、电动力学产额与辐射防护限值严格依据以下权威文献与标准：

- **Glenn F. Knoll**，《*Radiation Detection and Measurement*》（第 4 版，John Wiley & Sons，2010）
- **J. Kenneth Shultis & Richard E. Faw**，《*Radiation Shielding*》（American Nuclear Society，2000）
- **NIST XCOM** 光子相互作用截面数据库（$0.05\text{–}10.0\text{ MeV}$，含高 $Z$ K 吸收限阶跃）
- **ANSI/ANS-6.4.3** $\gamma$ 射线衰减系数与 Taylor 积累因子（Broder / Kitazume 多层复合模型）
- **ICRP 74 号 / 103 号出版物** 与 **GB 18871-2002**（电离辐射防护与辐射源安全基本标准）
- **I. M. Frank & I. E. Tamm (1937)** 切伦科夫辐射阈值运动学、马赫锥几何与 $1/\lambda^2$ 光谱公式

作者：**张泽峰 (`Zephyr-zzf27`)**，哈尔滨工程大学核科学与技术学院 · 核工程与核技术专业（2025 级）。

---

## 交互式 Web 应用（`docs/`）

零外部 CDN 依赖的静态 Web 应用（`docs/index.html`），默认采用高对比度浅色学术论文纸面风格，支持暗色主题切换、中/英双语界面及全离线 KaTeX 数学公式渲染：

1. **01 · 多层屏蔽求解器**：支持 $^{60}\text{Co}$、$^{137}\text{Cs}$、$^{131}\text{I}$、$^{192}\text{Ir}$、压水堆一回路瞬发 $6.129\text{ MeV}$ $^{16}\text{N}$ $\gamma$ 及自定义 $0.05\text{–}10.0\text{ MeV}$ 单能光子；可自由堆叠与调序最多 5 层屏蔽体（铅、钨、碳钢、混凝土、轻水、含硼聚乙烯）。内置 5 组工程基准预设（含 **$30\text{ cm}$ 压水堆乏燃料干式贮存容器**：碳钢 + 铅 + 含硼聚乙烯 + 碳钢），同步展示 NIST XCOM 截面加权光子输运、对数深度衰减曲线、Broder/Kitazume 宽束积累因子、HVL/TVL、ALARA 停留时间与安全距离及快/热中子透射评估。
2. **02 · 切伦科夫与 Frank–Tamm 实验**：连续调节电子动能 $E_k$（$0.05\text{–}5.00\text{ MeV}$）与电介质折射率 $n$（$1.02\text{–}1.80$，预设轻水、重水、二氧化硅气凝胶、火石玻璃），跨越阈值 $E_{\text{th}} = m_e c^2(n/\sqrt{n^2-1} - 1)$ 观察惠更斯球面子波包络形成相干马赫锥（$\cos\theta_c = 1/(n\beta)$），并在 $380\text{–}700\text{ nm}$ 范围内交互式读取 Frank–Tamm $1/\lambda^2$ 光子数谱与 $1/\lambda^3$ 辐射能流密度谱。
3. **03 · 七章辐射物理专著阅读器**：支持关键词检索、离线 KaTeX 公式排版与矢量 SVG 科学图谱嵌入，涵盖从光子截面基础到压水堆 $^{16}\text{N}$ 主生物屏蔽及乏燃料干式贮存容器工程设计。

---

## 核心物理基准验证（`21/21` 单元测试通过）

| 物理验证基准 | `shielding` 计算结果 | 权威标准参考 |
| :--- | :---: | :--- |
| **铅对 $^{137}\text{Cs}$ ($0.6617\text{ MeV}$) 半值层 HVL** | **$0.5813\text{ cm}$** | NIST XCOM / Knoll ($0.56\text{–}0.60\text{ cm}$) |
| **铅对 $^{60}\text{Co}$ ($1.25\text{ MeV}$) 半值层 HVL** | **$1.056\text{ cm}$** | NIST XCOM / Shultis & Faw ($1.04\text{–}1.10\text{ cm}$) |
| **钨对 $^{137}\text{Cs}$ 半值层 HVL** | **$0.3891\text{ cm}$** | NIST XCOM ($\rho = 19.25\text{ g/cm}^3$) |
| **铅 K 吸收限阶跃** ($88.005\text{ keV}$) | **光电截面 $\tau/\rho$ 跃升 $4.64\times$** | NIST XCOM ($1.57 \to 7.28\text{ cm}^2/\text{g}$) |
| **轻水中电子切伦科夫阈值动能 $E_{\text{th}}$** | **$0.2618\text{ MeV}$** ($n=1.333$) / **$0.2641\text{ MeV}$** ($n=1.330$) | 严格相对论公式 $m_e c^2(n/\sqrt{n^2-1} - 1)$ |
| **轻水中超相对论切伦科夫极限半角 $\theta_{\max}$** | **$41.39^\circ$** | 严格解 $\arccos(1/1.333) = 41.395^\circ$ |
| **Frank–Tamm 可见光产额** ($1.5\text{ MeV}\ e^-, 380\text{–}700\text{ nm}$) | **$219.7\text{ 光子/cm}$** | Frank & Tamm (1937) 解析与数值积分一致 |
| **$^{60}\text{Co}$ 比有效剂量常数** ($1\text{ GBq} @ 1\text{ m}$) | **$302.49\ \mu\text{Sv/h}$** | ICRP-74 AP 标准 ($\approx 305\ \mu\text{Sv/h}$) |
| **$^{137}\text{Cs}$ 比有效剂量常数** ($1\text{ GBq} @ 1\text{ m}$) | **$73.12\ \mu\text{Sv/h}$** | ICRP-74 AP 标准 ($\approx 75\ \mu\text{Sv/h}$) |
| **PWR $^{16}\text{N}$ 径向主生物屏蔽** ($20\text{ 水} + 20\text{ 钢} + 150\text{ 混凝土}, 10\text{ TBq} @ 3\text{ m}$) | **$391.7\text{ mSv/h} \to 1.51\ \mu\text{Sv/h}$** ($B_{\text{eff}} = 8.02$) | 满足 GB 18871-2002 $\le 2.5\ \mu\text{Sv/h}$ 限值 |
| **乏燃料干式容器** ($4\text{ 钢} + 10\text{ 铅} + 14\text{ 含硼 PE} + 2\text{ 钢}, 1\text{ TBq}\ ^{60}\text{Co} @ 2\text{ m}$) | **$31.97\ \mu\text{Sv/h}$** ($T_{\text{fast}} = 2.15 \times 10^{-2}$) | 满足 IAEA SSR-6 $2\text{ m}$ 处 $\le 100\ \mu\text{Sv/h}$ 限值 |

---

## 七章辐射物理专著（`notes/`）

| 章节 | 文件 | 核心内容 |
| :---: | :--- | :--- |
| **01** | [`01-photon-matter-interactions.md`](notes/01-photon-matter-interactions.md) | 光电效应（$Z^4/E^3$、K 吸收限）、Klein–Nishina 康普顿散射、电子对效应（$>1.022\text{ MeV}$） |
| **02** | [`02-attenuation-hvl-and-buildup.md`](notes/02-attenuation-hvl-and-buildup.md) | 窄束与宽束衰减、HVL/TVL、ANSI/ANS-6.4.3 Taylor 积累因子、Broder 与 Kitazume 多层模型 |
| **03** | [`03-neutron-shielding-and-hydrogenous-layers.md`](notes/03-neutron-shielding-and-hydrogenous-layers.md) | 弹性慢化对数能降 $\xi$、快中子移出截面 $\Sigma_R$、$^{10}\text{B}(n,\alpha)^7\text{Li}$ 俘获与 50 cm 复合屏蔽 |
| **04** | [`04-cherenkov-radiation-and-frank-tamm.md`](notes/04-cherenkov-radiation-and-frank-tamm.md) | 相对论惠更斯子波、马赫锥 $\cos\theta_c = 1/(n\beta)$、Frank–Tamm (1937) $1/\lambda^2$ 光学辐射谱 |
| **05** | [`05-dosimetry-and-alara-protection.md`](notes/05-dosimetry-and-alara-protection.md) | 吸收剂量 (Gy)、当量与有效剂量 (Sv)、ICRP-74 / ICRP-103 / GB 18871-2002 限值与时间-距离-屏蔽 |
| **06** | [`06-radiation-detection-principles.md`](notes/06-radiation-detection-principles.md) | 气体探测器（电离室/正比管/GM 管）、$\text{NaI(Tl)}$ 闪烁体、HPGe Fano 分辨率与 $\gamma$ 能谱特征 |
| **07** | [`07-reactor-biological-shielding-and-spent-fuel.md`](notes/07-reactor-biological-shielding-and-spent-fuel.md) | 压水堆 $^{16}\text{N}$ ($6.129\text{ MeV}$) 主生物屏蔽、乏燃料干式贮存容器复合壁体设计（$^{137}\text{Cs}/^{60}\text{Co}/n$）及排布权衡 |

---

## 矢量科学图谱（`assets/figures/`）

全部 5 幅矢量 SVG 图谱均由 `scripts/generate_figures.py` 基于 `shielding` 数值计算结果直接输出（无 `matplotlib` 依赖，白底学术出版配色）：

- [`01-nist-mass-attenuation.svg`](assets/figures/01-nist-mass-attenuation.svg) — 铅/钨/钢/混凝土/轻水 $0.05\text{–}10\text{ MeV}$ 双对数质量衰减系数与三大作用主导区
- [`02-buildup-vs-uncollided.svg`](assets/figures/02-buildup-vs-uncollided.svg) — $1.0\text{ MeV}$ 窄束指数衰减与 ANSI/ANS-6.4.3 Taylor 宽束积累因子对比（$0\text{–}12\text{ mfp}$）
- [`03-cherenkov-cone-and-spectrum.svg`](assets/figures/03-cherenkov-cone-and-spectrum.svg) — 轻水中 $1.5\text{ MeV}$ 电子惠更斯马赫锥与 Frank–Tamm 可见光谱（380–700 nm）
- [`04-composite-shield-profile.svg`](assets/figures/04-composite-shield-profile.svg) — 50 cm 反应堆复合屏蔽体（水 + 钢 + 铅 + 含硼聚乙烯）$\gamma$ 与快中子深度衰减剖面
- [`05-alara-dose-comparison.svg`](assets/figures/05-alara-dose-comparison.svg) — 跨越 7 个数量级的电离辐射剂量对数标尺与 ICRP-103 / GB 18871-2002 限值对比

---

## 快速运行与复现

```bash
# 1. 运行全部 21 项辐射物理与屏蔽基准单元测试
py -3.10 -m unittest discover -s tests -v

# 2. 重新生成全部 5 幅矢量 SVG 图谱
py -3.10 scripts/generate_figures.py

# 3. 同步 Python 截面数据与 7 章专著至 docs/ Web 应用
node build.mjs
```

---

## 许可与联系

本项目基于 [MIT License](LICENSE) 开源，引用信息详见 [`CITATION.cff`](CITATION.cff)。
作者：**张泽峰 (`Zephyr-zzf27`)** · 哈尔滨工程大学核科学与技术学院 · `3526575431@qq.com`。
