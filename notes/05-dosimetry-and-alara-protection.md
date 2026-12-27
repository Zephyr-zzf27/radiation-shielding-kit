# 05 · Radiation Dosimetry, ICRP-74 Conversion & ALARA Protection

> **中文导读 / Summary**: 阐明核辐射防护计量体系的三级阶梯——吸收剂量（Gy）、当量剂量（Sv，引入辐射权重因子 $w_R$）与有效剂量（Sv，引入组织权重因子 $w_T$）；解析 ICRP-74 注量–有效剂量转换系数、点源平方反比律、ICRP-103 与中国国家标准 **GB 18871-2002** 剂量限值，以及外照射防护 **ALARA（时间–距离–屏蔽）** 三原则。

---

## 1. The Dosimetric Hierarchy: Gray (Gy) vs. Sievert (Sv)

Quantifying biological hazard from ionizing radiation proceeds through three rigorously defined quantities (ICRP Publication 103; Shultis & Faw, Ch. 5):

1. **Absorbed Dose ($D$, Gray $\text{Gy} = \text{J/kg}$):**
   Physical energy deposited per unit mass of tissue:
   $$D = \frac{d\bar{\varepsilon}}{dm}$$
   Absorbed dose is purely physical—it does not distinguish sparsely ionizing $\gamma$-rays from densely ionizing $\alpha$-particles or fast neutrons.

2. **Equivalent Dose ($H_T$, Sievert $\text{Sv}$):**
   Weights absorbed dose in organ $T$ by the **radiation weighting factor** $w_R$ reflecting linear energy transfer (LET) and relative biological effectiveness:
   $$H_T = \sum_R w_R \, D_{T,R}$$
   - Photons ($\gamma, X$), electrons ($\beta^\pm$): $w_R = 1$
   - Protons: $w_R = 2$
   - Alpha particles, fission fragments, heavy ions: $w_R = 20$
   - Neutrons: continuous energy-dependent curve peaking at $w_R \approx 20.7$ around $1\text{ MeV}$!

3. **Effective Dose ($E$, Sievert $\text{Sv}$):**
   Sums organ equivalent doses using **tissue weighting factors** $w_T$ ($\sum_T w_T = 1$, e.g., bone marrow $0.12$, lung $0.12$, colon $0.12$, stomach $0.12$, breast $0.12$, gonads $0.08$, thyroid $0.04$) to express stochastic risk for non-uniform irradiation:
   $$E = \sum_T w_T \, H_T$$

---

## 2. Point-Source Gamma Dosimetry & ICRP Publication 74

For a point isotropic radionuclide of activity $A$ ($\text{Bq}$) emitting photon lines $(E_i, y_i)$ at distance $r$ ($\text{cm}$) behind a multi-layer slab shield with broad-beam transmission $T_i = B_{\text{eff}}(E_i, X_i)\exp(-X_i)$, the uncollided fluence rate per line follows the **inverse-square law**:

$$\phi_{0,i} = \frac{A \, y_i}{4\pi r^2} \quad [\text{cm}^{-2}\text{s}^{-1}]$$

Converting fluence rate to whole-body effective dose rate ($\mu\text{Sv/h}$) via the **ICRP Publication 74** antero-posterior (AP) fluence-to-effective-dose coefficient $h_E(E_i)$ ($\text{pSv}\cdot\text{cm}^2$):

$$\dot{E} = 3.6 \times 10^{-3} \sum_i \frac{A \, y_i}{4\pi r^2} \, T_i(E_i) \, h_E(E_i) \quad [\mu\text{Sv/h}]$$

### Benchmark Specific Gamma Effective Dose Constants (`shielding.dosimetry`)

| Radionuclide | Half-Life $T_{1/2}$ | Principal $\gamma$ Lines (MeV, yield) | $\Gamma_{\text{eff}}$ @ $1\text{ GBq}, 1\text{ m}$ ($\mu\text{Sv/h}$) | Typical Role |
| :--- | :---: | :--- | :---: | :--- |
| **$^{60}\text{Co}$** | $5.271\text{ yr}$ | $1.173\ (99.9\%)$, $1.332\ (100\%)$ | **302.5** | Structural activation, industrial irradiator |
| **$^{137}\text{Cs}$** | $30.08\text{ yr}$ | $0.662\ (85.1\%)$ | **73.1** | Long-lived fission product, calibration source |
| **$^{131}\text{I}$** | $8.025\text{ d}$ | $0.364\ (81.5\%)$, $0.637\ (7.2\%)$ | **51.5** | Thyroid nuclear medicine, volatile fission product |
| **$^{192}\text{Ir}$** | $73.83\text{ d}$ | $0.317\ (82.8\%)$, $0.468\ (47.8\%)$, ... | **104.2** | Weld NDT radiography, HDR brachytherapy |
| **$^{16}\text{N}$** | $7.13\text{ s}$ | $6.129\ (67.0\%)$, $7.115\ (4.9\%)$ | **355.0** | PWR primary loop prompt activation gamma |

---

## 3. Dose Scale & ICRP-103 / GB 18871-2002 Regulatory Limits

To build quantitative intuition for radiation safety—essential both for reactor operations and for public nuclear science communication—the chart below places everyday natural/medical exposures alongside international (ICRP-103) and Chinese national (**GB 18871-2002**, *Basic Standards for Protection Against Ionizing Radiation and for the Safety of Radiation Sources*) limits on a 7-decade logarithmic scale:

![Logarithmic Ionizing Radiation Effective Dose Scale and ICRP-103 Limits](../assets/figures/05-alara-dose-comparison.svg)

---

## 4. The ALARA Principle: Time · Distance · Shielding

**ALARA** (*As Low As Reasonably Achievable*, economic and societal factors being taken into account) is operationalized through three physical levers:

1. **Time ($D = \dot{E}\cdot t$):** Minimize exposure duration via pre-job mock-up rehearsals, remote tooling, and strict stay-time budgets:
   $$t_{\text{stay}} = \frac{D_{\text{budget}}}{\dot{E}}$$
   For example, at $10\ \mu\text{Sv/h}$, a full $2000\text{-hour}$ work year reaches the $20\text{ mSv/yr}$ occupational limit; in a $1\text{ mSv/h}$ hot zone, a $200\ \mu\text{Sv}$ daily task budget allows only **$12\text{ minutes}$**!
2. **Distance ($\dot{E} \propto 1/r^2$):** Doubling stand-off distance cuts dose rate to **$1/4$**; moving from $10\text{ cm}$ (bare hand) to $1\text{ m}$ (long-handled tongs) reduces dose rate by **$100\times$**! The required stand-off radius to meet a boundary limit $\dot{E}_{\text{target}}$ (such as $2.5\ \mu\text{Sv/h}$ for an uncontrolled area) is:
   $$r_{\text{safe}} = r \sqrt{\frac{\dot{E}(r)}{\dot{E}_{\text{target}}}}$$
3. **Shielding ($\dot{E} \propto B_{\text{eff}}\,e^{-\sum \mu_i x_i}$):** Interpose engineered multi-layer attenuation tailored to radiation type (high-$Z$ for $\gamma$, low-$Z$ + $^{10}\text{B}$ for neutrons, low-$Z$ plastic/aluminum before Pb for $\beta^-$ to suppress bremsstrahlung!).
