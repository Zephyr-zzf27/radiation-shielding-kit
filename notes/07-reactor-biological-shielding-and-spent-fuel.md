# 07 · PWR Primary Biological Shielding & Spent-Fuel Dry-Cask Design

> **中文导读 / Summary**: 将前六章的截面积分、宽束积累因子、中子慢化与 ICRP-74 剂量学理论综合应用于两类核心核工程屏蔽设计问题：（1）**压水堆（PWR）主生物屏蔽**——分析一回路冷却水 $^{16}\text{O}(n,p){}^{16}\text{N}$ 反应产生的 $6.129\text{ MeV}$ 瞬发高能 $\gamma$、堆芯漏出快中子与次级俘获 $\gamma$ 穿透“轻水 + 碳钢热屏蔽/压力容器 + 混凝土生物屏蔽层”的输运耦合；（2）**乏燃料干式贮存容器（Dry Cask）**——针对长冷却期 $^{137}\text{Cs}$ 裂变产物、$^{60}\text{Co}$ 结构活化 $\gamma$ 与次锕系核素自发裂变中子，定量评估“碳钢 + 铅 + 含硼聚乙烯 + 碳钢”复合壁体的宽束剂量率、Broder/Kitazume 排布权衡及 GB 18871-2002 / ICRP-74 限值符合性。

---

## 1. PWR Primary Biological Shielding

During full-power operation of a Pressurized Water Reactor (PWR), the radial biological shield surrounding the Reactor Pressure Vessel (RPV) and primary coolant loops must simultaneously attenuate three coupled radiation fields (Shultis & Faw, *Radiation Shielding*, Ch. 10–11):

1. **Core Prompt Fission & Inelastic/Capture $\gamma$-Rays:** Continuous fission photon spectrum ($0.5\text{–}7\text{ MeV}$) plus secondary radiative-capture photons generated inside the steel thermal shield and RPV wall ($^{56}\text{Fe}(n,\gamma)^{57}\text{Fe}$, prominent lines near $7.63\text{ MeV}$) and water reflector ($^{1}\text{H}(n,\gamma)^{2}\text{H}$ at $2.223\text{ MeV}$).
2. **Core Leakage Fast & Epithermal Neutrons:** Fission neutrons ($\bar{E} \approx 2.0\text{ MeV}$) escaping the active core and downcomer annulus, which govern both RPV fast-neutron embrittlement ($\text{fluence } E > 1\text{ MeV}$) and secondary capture-$\gamma$ production inside the primary concrete wall.
3. **Primary-Coolant $^{16}\text{N}$ Activation Photons ($6.129\text{ MeV}$):** Fast neutrons exceeding the $10.2\text{ MeV}$ threshold trigger the endothermic $(n,p)$ reaction on coolant oxygen:

$$^{16}\text{O} + n_{\text{fast}} \longrightarrow\ ^{16}\text{N} + p \quad (Q = -9.64\text{ MeV}, \; E_{\text{th}} \approx 10.2\text{ MeV})$$

$$^{16}\text{N} \xrightarrow{T_{1/2} = 7.13\text{ s}} {}^{16}\text{O}^* + \beta^- \longrightarrow\ {}^{16}\text{O} + \gamma \quad \begin{cases} 6.129\text{ MeV} & (67.0\%) \\ 7.115\text{ MeV} & (4.9\%) \end{cases}$$

Because the primary coolant transit time from the core outlet to the steam generators and primary piping is only $2\text{–}5\text{ s}$ (comparable to $T_{1/2} = 7.13\text{ s}$), $^{16}\text{N}$ dominates external gamma dose rates throughout the primary loop compartments during power operation, then decays by $>10^3\times$ within two minutes after reactor scram.

### 1.1 High-Energy Attenuation & Pair-Production Regime at $6.129\text{ MeV}$

Unlike $^{137}\text{Cs}$ ($0.662\text{ MeV}$) or $^{60}\text{Co}$ ($1.25\text{ MeV}$), $6.129\text{ MeV}$ photons lie far above the $2 m_e c^2 = 1.022\text{ MeV}$ pair-production threshold. Table 1 lists exact NIST XCOM linear attenuation coefficients, HVL/TVL, and interaction mechanism shares computed by `shielding.attenuation.hvl_tvl` and `shielding.nist_xcom.interaction_fractions` at $E = 6.129\text{ MeV}$:

| Material | $\rho$ ($\text{g/cm}^3$) | $\mu$ ($\text{cm}^{-1}$) | HVL (cm) | TVL (cm) | Photoelectric | Compton | Pair Production |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Water ($\text{H}_2\text{O}$)** | 1.00 | 0.0274 | 25.26 | 83.92 | 0.0% | 87.6% | 12.4% |
| **Borated PE** | 0.95 | 0.0259 | 26.76 | 88.90 | 0.0% | 90.4% | 9.6% |
| **Concrete** | 2.30 | 0.0617 | 11.24 | 37.33 | 0.0% | 80.4% | 19.5% |
| **Steel (Fe)** | 7.87 | 0.2403 | 2.88 | 9.58 | 0.1% | 65.5% | **34.4%** |
| **Lead (Pb)** | 11.34 | 0.4990 | 1.39 | 4.61 | 2.2% | 38.3% | **59.5%** |
| **Tungsten (W)** | 19.25 | 0.7974 | 0.87 | 2.89 | 1.5% | 41.4% | **57.1%** |

Two engineering consequences follow directly from Table 1:
- **Concrete HVL triples** relative to $^{137}\text{Cs}$ ($11.24\text{ cm}$ vs. $3.94\text{ cm}$), explaining why PWR primary loop compartment walls and biological shields require $1.2\text{–}2.0\text{ m}$ of structural concrete.
- **Pair production dominates in high-$Z$ shields** ($59.5\%$ in Pb, $34.4\%$ in Fe), producing energetic $e^-e^+$ pairs whose annihilation photons ($0.511\text{ MeV}$) and bremsstrahlung elevate the deep-penetration buildup factor $B(6\text{ MeV}, X)$ in ANSI/ANS-6.4.3 tables.

### 1.2 Worked Radial Biological Shield Benchmark

Consider a simplified radial PWR primary shield stack separating a $10\text{ TBq}$ ($10^4\text{ GBq}$) point-equivalent $^{16}\text{N}$ primary-coolant source at receptor distance $r = 3.0\text{ m}$:

$$\text{Stack: } \underbrace{20\text{ cm H}_2\text{O}}_{\text{downcomer}} \;+\; \underbrace{20\text{ cm Steel}}_{\text{thermal shield + RPV}} \;+\; \underbrace{150\text{ cm Concrete}}_{\text{primary biological shield}} \quad (x_{\text{tot}} = 190\text{ cm},\; \rho x = 522.4\text{ g/cm}^2)$$

Evaluating via `shielding.dosimetry.point_source_dose_rate` (ICRP-74 AP conversion) and `shielding.attenuation.attenuate_neutrons`:

| Layer | Thickness (cm) | Optical Depth at $6.129\text{ MeV}$ (mfp) | Fast-Neutron $\Sigma_R x$ | Areal Mass ($\text{g/cm}^2$) | Primary Engineering Function |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Water ($\text{H}_2\text{O}$)** | 20.0 | 0.55 | 2.06 | 20.0 | Fast-neutron elastic moderation, heat removal |
| **Steel (Fe)** | 20.0 | 4.81 | 3.36 | 157.4 | Pressure boundary, inelastic $n$ scatter, $\gamma$ heating absorption |
| **Concrete** | 150.0 | 9.25 | 12.90 | 345.0 | Bulk $6.13\text{ MeV}$ $\gamma$ attenuation & structural biological wall |
| **Composite Total** | **190.0** | **14.61** | **18.32** | **522.4** | Combined $\gamma$ + fast-neutron biological isolation |

- **Unshielded $^{16}\text{N}$ dose rate** ($r = 3.0\text{ m}$): $\dot{E}_0 = \mathbf{391.7\text{ mSv/h}}$ ($3.92 \times 10^5\ \mu\text{Sv/h}$).
- **Narrow-beam uncollided dose rate**: $\dot{E}_{\text{unc}} = 0.188\ \mu\text{Sv/h}$ (dose-weighted optical depth $X = 14.56\text{ mfp}$ across $6.129$ and $7.115\text{ MeV}$ lines).
- **Broad-beam effective dose rate (Broder $B_{\text{eff}} = 8.02$)**: $\dot{E}_{\text{broad}} = \mathbf{1.51\ \mu\text{Sv/h}}$ (Kitazume: $1.51\ \mu\text{Sv/h}$, $B_{\text{eff}} = 8.04$). This satisfies the $2.5\ \mu\text{Sv/h}$ uncontrolled-area boundary design criterion under **GB 18871-2002** and **ICRP-103**.
- **Fast-neutron removal attenuation**: $T_{\text{fast}} = \exp(-18.32) = \mathbf{1.11 \times 10^{-8}}$, while thermal-neutron transmission through the steel + concrete reaches $2.04 \times 10^{-3}$ (further suppressed in practice by boron-frit additives or borated concrete liners to limit $^{56}\text{Fe}$ and $^{40}\text{Ca}$ capture gammas).

> **Thermal Stress Design Constraint:** Nuclear heat deposition inside concrete must stay below $\sim 10\text{ mW/cm}^3$ ($\Delta T \lesssim 30\text{–}40^\circ\text{C}$) to prevent dehydration and thermal cracking. Placing the $20\text{ cm}$ steel thermal shield + RPV *ahead* of concrete absorbs $\approx 99\%$ of incident core gamma heating before the flux enters the concrete biological wall.

---

## 2. Spent-Fuel Dry Storage Cask Shielding

After discharge from a PWR core (typical burnup $40\text{–}50\text{ GWd/tHM}$) and $5\text{–}15\text{ years}$ of wet spent-fuel pool cooling, short-lived fission products ($^{131}\text{I}$, $^{140}\text{Ba}/^{140}\text{La}$, $^{95}\text{Zr}/^{95}\text{Nb}$) have decayed away. Dry storage and transport casks (e.g., dual-purpose metal/composite casks regulated under **IAEA SSR-6**, **10 CFR 72**, and **GB 11806 / GB 18871-2002**) must shield a persistent mixed $\gamma + n$ decay source:

1. **Fission-Product Gamma Source — $^{137}\text{Cs} / ^{137\text{m}}\text{Ba}$:** Half-life $T_{1/2} = 30.08\text{ yr}$, monoenergetic $0.6617\text{ MeV}$ ($85.1\%$ yield). Dominates total gamma activity for cooling times $t_c \in [10, 100]\text{ yr}$.
2. **Structural Hardware Activation — $^{60}\text{Co}$:** Formed via $^{59}\text{Co}(n,\gamma)^{60}\text{Co}$ in Inconel spacer grids and stainless-steel end fittings ($T_{1/2} = 5.271\text{ yr}$, $1.1732$ and $1.3325\text{ MeV}$ lines). Although lower in total becquerels than $^{137}\text{Cs}$, $^{60}\text{Co}$ has **$4.1\times$ higher unshielded dose constant** ($302.5$ vs. $73.1\ \mu\text{Sv/h}$ per $\text{GBq}$ at $1\text{ m}$) and nearly **$2\times$ longer Lead HVL** ($1.056$ vs. $0.581\text{ cm}$), so $^{60}\text{Co}$ frequently governs cask wall thickness during the first $5\text{–}20\text{ yr}$ of cooling.
3. **Transuranic Neutron Source — $^{244}\text{Cm}$:** Spontaneous fission of $^{244}\text{Cm}$ ($T_{1/2} = 18.1\text{ yr}$) plus $(\alpha,n)$ reactions on $\text{UO}_2$ oxygen emit a Watt-like fast neutron spectrum ($\bar{E} \approx 2\text{ MeV}$), requiring an integrated hydrogenous + $^{10}\text{B}$ neutron shield.

### 2.1 Composite Dry-Cask Wall Architecture (`PWR Spent-Fuel Cask` Preset)

The standard engineering preset implemented in `docs/app.js` models a $30.0\text{ cm}$ composite dry-cask wall (areal mass $173.9\text{ g/cm}^2$):

$$\text{Wall: } \underbrace{4.0\text{ cm Steel}}_{\text{inner canister}} \;+\; \underbrace{10.0\text{ cm Lead}}_{\text{primary }\gamma\text{ shield}} \;+\; \underbrace{14.0\text{ cm Borated PE}}_{\text{neutron moderator + }^{10}\text{B}} \;+\; \underbrace{2.0\text{ cm Steel}}_{\text{outer shell}}$$

Table 2 compares exact broad-beam photon attenuation (Broder and Kitazume multi-layer buildup) and two-group neutron shielding at the $r = 2.0\text{ m}$ regulatory compliance plane (where IAEA SSR-6 / 10 CFR 72 restricts exclusive-use transport dose rate to $\le 100\ \mu\text{Sv/h}$):

| Source Term ($r = 2.0\text{ m}$) | Unshielded $\dot{E}_0$ | Total $X$ (mfp) | Uncollided $\dot{E}_{\text{unc}}$ | Broder $B_{\text{eff}}$ | Broder $\dot{E}_{\text{broad}}$ | Kitazume $\dot{E}_{\text{broad}}$ | Attenuation Factor |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$10\text{ TBq}$ $^{137}\text{Cs}$** ($0.662\text{ MeV}$) | $182.8\text{ mSv/h}$ | $16.51$ | $0.0123\ \mu\text{Sv/h}$ | $23.69$ | **$0.292\ \mu\text{Sv/h}$** | $0.282\ \mu\text{Sv/h}$ | $6.26 \times 10^5\times$ |
| **$1\text{ TBq}$ $^{60}\text{Co}$** ($1.17 / 1.33\text{ MeV}$) | $75.6\text{ mSv/h}$ | $9.92$ | $3.975\ \mu\text{Sv/h}$ | $8.04$ | **$31.97\ \mu\text{Sv/h}$** | $30.89\ \mu\text{Sv/h}$ | $2.37 \times 10^3\times$ |

Simultaneous neutron shielding across the $30.0\text{ cm}$ composite cask wall:
- **Fast-neutron removal:** $\sum \Sigma_{R,i} x_i = 3.84 \implies T_{\text{fast}} = \mathbf{2.15 \times 10^{-2}}$ (dominated by $14\text{ cm}$ Borated PE contributing $1.65\text{ mfp}$ plus $10\text{ cm}$ Lead + $6\text{ cm}$ Steel inelastic removal).
- **Thermal-neutron capture:** $\sum \Sigma_{a,i} x_i = 27.26 \implies T_{\text{th}} = \mathbf{1.45 \times 10^{-12}}$ via $^{10}\text{B}(n,\alpha){}^{7}\text{Li}$ ($0.478\text{ MeV}$ soft capture $\gamma$, subsequently attenuated by the $2.0\text{ cm}$ outer steel shell).

![Composite 50 cm Multi-Layer Reactor Shield Attenuation Profile](../assets/figures/04-composite-shield-profile.svg)

---

## 3. Layer-Ordering Physics vs. Thermal-Mechanical Constraints

In Chapter 2 we established that uncollided transmission $\exp(-\sum \mu_i x_i)$ is strictly invariant to slab ordering, whereas broad-beam transmission $B_{\text{eff}}\exp(-\sum \mu_i x_i)$ is **order-dependent** under the Kitazume model. Testing the cask wall against $1\text{ TBq}$ $^{60}\text{Co}$ ($r = 2.0\text{ m}$) demonstrates this effect quantitatively:

| Cask Layer Ordering (Source $\to$ Detector) | Uncollided $\dot{E}_{\text{unc}}$ | Kitazume $B_{\text{eff}}$ | Kitazume $\dot{E}_{\text{broad}}$ | Engineering Feasibility |
| :--- | :---: | :---: | :---: | :--- |
| **Fe (4) $\to$ Pb (10) $\to$ BPE (14) $\to$ Fe (2)** *(standard)* | $3.975\ \mu\text{Sv/h}$ | $7.77$ | $30.89\ \mu\text{Sv/h}$ | Standard industrial design: Pb conducts decay heat; BPE shielded from high inner $\gamma$ dose & $T > 150^\circ\text{C}$ |
| **Fe (4) $\to$ BPE (14) $\to$ Pb (10) $\to$ Fe (2)** *(reversed)* | $3.975\ \mu\text{Sv/h}$ | $5.73$ | $22.78\ \mu\text{Sv/h}$ | Lower $\gamma$ buildup ($-26\%$), but polymer degrades rapidly under inner core heat & radiolysis |

This trade-off exemplifies practical nuclear shielding design: pure photon-transport optimization favors placing high-$Z$ Lead outside low-$Z$ Borated PE to sweep up forward Compton scatter, yet **decay-heat conduction, polymer radiolysis limits, and radial geometry economics** (placing the denser, higher-cost Lead at a smaller inner radius substantially reduces total cask mass!) dictate putting Lead inside and Borated PE outside, capped by a structural steel outer shell that also attenuates the $0.478\text{ MeV}$ $^{10}\text{B}$ capture gammas.

---

## 4. Reproducible Verification Script

All values in Sections 1–3 can be reproduced directly using the `shielding` Python package:

```python
from shielding import ShieldLayer, point_source_dose_rate, attenuate_neutrons

# 1. PWR primary biological shield against 10 TBq N-16 at 3.0 m
pwr = [ShieldLayer("water", 20.0), ShieldLayer("steel", 20.0), ShieldLayer("concrete", 150.0)]
n16_res = point_source_dose_rate(1e4, 3.0, isotope="n16", layers=pwr, buildup_method="broder")
print(f"PWR N-16: {n16_res['unshielded_usv_h']/1e3:.1f} mSv/h -> {n16_res['shielded_usv_h']:.2f} uSv/h (B={n16_res['effective_buildup']:.2f})")

# 2. Spent-fuel dry storage cask (30 cm composite wall) at 2.0 m
cask = [ShieldLayer("steel", 4.0), ShieldLayer("lead", 10.0), ShieldLayer("borated_pe", 14.0), ShieldLayer("steel", 2.0)]
cs_res = point_source_dose_rate(1e4, 2.0, isotope="cs137", layers=cask, buildup_method="broder")
co_res = point_source_dose_rate(1e3, 2.0, isotope="co60", layers=cask, buildup_method="broder")
n_res = attenuate_neutrons(cask)
print(f"Cask Cs-137 (10 TBq): {cs_res['shielded_usv_h']:.3f} uSv/h | Co-60 (1 TBq): {co_res['shielded_usv_h']:.2f} uSv/h")
print(f"Cask Neutrons: T_fast={n_res['fast_transmission']:.2e}, T_th={n_res['thermal_transmission']:.2e}")
```

### Primary References
1. J. K. Shultis & R. E. Faw, *Radiation Shielding*, American Nuclear Society (ANS), 2000.
2. G. F. Knoll, *Radiation Detection and Measurement*, 4th ed., John Wiley & Sons, 2010.
3. ANSI/ANS-6.4.3-1991, *Gamma-Ray Attenuation Coefficients and Buildup Factors for Engineering Materials*.
4. ICRP Publication 74 (1996) & ICRP Publication 103 (2007), *Conversion Coefficients and Recommendations for Radiological Protection*.
5. GB 18871-2002, *Basic Standards for Protection Against Ionizing Radiation and for the Safety of Radiation Sources* (中华人民共和国国家标准).
