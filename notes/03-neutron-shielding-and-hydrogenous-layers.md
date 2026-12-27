# 03 · Neutron Shielding, Hydrogenous Moderation & Multi-Layer Composite Shields

> **中文导读 / Summary**: 为什么“纯铅屏蔽”对快中子束手无策？从弹性散射对数能降 $\xi$ 与快中子移出截面 $\Sigma_R$ 出发，推导核反应堆复合屏蔽体的经典三段式架构：**重核非弹性散射 + 含氢慢化（$\text{H}_2\text{O}$ / 聚乙烯）→ $^{10}\text{B}$ 热中子低能吸收（$0.478\text{ MeV}$ 软 $\gamma$）→ 外层铅/钨吸收次级俘获光子**。

---

## 1. Why Lead Fails Against Fast Neutrons

A common misconception outside nuclear engineering is that "denser, heavier lead blocks all radiation." While Lead ($A = 207.2$) excels against gamma photons, it is **remarkably poor at slowing down neutrons by elastic scattering**!

Consider a neutron of mass $m_n \approx 1$ colliding elastically with a stationary target nucleus of mass number $A$. By conservation of kinetic energy and momentum, the minimum post-collision energy ratio is:

$$\alpha_A = \left(\frac{A - 1}{A + 1}\right)^2$$

and the average logarithmic energy decrement per elastic collision (**lethargy gain** $\xi$) is:

$$\xi = 1 + \frac{\alpha_A}{1 - \alpha_A}\ln\alpha_A \approx \frac{2}{A + 2/3}$$

Compare Hydrogen ($^1\text{H}, A = 1$) against Lead ($^{208}\text{Pb}, A = 208$) in slowing a $2\text{ MeV}$ fission neutron down to thermal equilibrium ($0.025\text{ eV}$, total lethargy span $\Delta u = \ln(2\times 10^6 / 0.025) \approx 18.2$):

| Moderator Nucleus | Mass $A$ | Max Energy Loss $(1-\alpha_A)$ | Lethargy Gain $\xi$ | Collisions to Thermalize ($2\text{ MeV} \to 0.025\text{ eV}$) | Thermal Capture $\sigma_a$ (barns) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Hydrogen ($^1\text{H}$)** | 1 | **100%** | **1.000** | **~18 collisions** | 0.332 (emits $2.22\text{ MeV}\ \gamma$) |
| **Carbon ($^{12}\text{C}$)** | 12 | 28.4% | 0.158 | ~115 collisions | 0.0035 |
| **Iron ($^{56}\text{Fe}$)** | 56 | 6.9% | 0.035 | ~520 collisions | 2.56 |
| **Lead ($^{208}\text{Pb}$)** | 208 | **1.9%** | **0.0096** | **~1,900 collisions** | 0.17 (poor thermal absorber) |
| **Boron-10 ($^{10}\text{B}$)** | 10 | 33.1% | 0.189 | Absorber (not moderator) | **3,837 barns** ($0.478\text{ MeV}\ \gamma$) |

A neutron bouncing off a Lead nucleus is like a ping-pong ball bouncing off a bowling ball: it retains $>98\%$ of its kinetic energy! Moreover, Lead's thermal neutron absorption cross-section is tiny ($\Sigma_{a,\text{th}} \approx 0.0056\text{ cm}^{-1}$), meaning neutrons leak straight through thick Lead walls unless hydrogenous moderation and thermal neutron poisons are engineered into the stack.

---

## 2. Fast-Neutron Macroscopic Removal Cross-Section ($\Sigma_R$)

In composite shields containing sufficient hydrogenous material (at least $6\text{–}10\text{ cm}$ of $\text{H}_2\text{O}$ or polyethylene downstream), any fast neutron ($E > 1\text{ MeV}$) that undergoes a large-angle elastic scatter or an inelastic collision $(n, n'\gamma)$ in heavy steel/lead is swiftly degraded by the subsequent hydrogen layer and captured. Albert–Welton **removal theory** captures this with a single effective exponential kernel (Shultis & Faw, Ch. 8):

$$\phi_{\text{fast}}(x) = \phi_{\text{fast},0} \exp\!\left(-\sum_{i=1}^{N} \Sigma_{R,i}\, x_i\right)$$

where the **mass removal cross-section** $\Sigma_R/\rho$ follows the empirical rule:

$$\frac{\Sigma_R}{\rho} \approx 0.206\, A^{-1/3}\, Z^{-0.294}\quad [\text{cm}^2/\text{g}]$$

Notice the engineering synergy:
- **Water ($\rho = 1.00$)**: $\Sigma_R = 0.103\text{ cm}^{-1}$ (outstanding per unit mass: $\Sigma_R/\rho = 0.103\text{ cm}^2/\text{g}$).
- **Borated Polyethylene (5 wt% B, $\rho = 0.95$)**: $\Sigma_R = 0.118\text{ cm}^{-1}$ AND $\Sigma_{a,\text{th}} = 1.85\text{ cm}^{-1}$ (330× stronger thermal capture than Lead!).
- **Steel / Iron ($\rho = 7.87$)**: $\Sigma_R = 0.168\text{ cm}^{-1}$ — high nuclear density provides strong **inelastic scattering** for fast neutrons $>1.5\text{ MeV}$, working hand-in-hand with an adjacent hydrogenous layer!

---

## 3. Capture-Gamma Trap & The Boron-10 Solution

Moderating neutrons with pure water or plain polyethylene creates a dangerous secondary radiation hazard: hydrogen radiative capture emits a penetrating **$2.223\text{ MeV}$ gamma ray**:

$$^1\text{H} + n_{\text{th}} \longrightarrow\ ^2\text{H} + \gamma\ (2.223\text{ MeV})$$

Similarly, iron radiative capture emits hard **$7.6\text{ MeV}$** capture gammas! To suppress hard secondary gammas, nuclear engineers dope polyethylene with **5 wt% Boron** (or use Boral / $\text{B}_4\text{C}$ liners), exploiting the massive $^{10}\text{B}(n,\alpha)^7\text{Li}$ cross-section ($\sigma_a = 3,837\text{ barns}$):

$$^{10}\text{B} + n_{\text{th}} \longrightarrow\ \begin{cases} ^7\text{Li}^* + \alpha + 2.31\text{ MeV} \longrightarrow\ ^7\text{Li} + \gamma\ (0.478\text{ MeV}) & (94\%) \\ ^7\text{Li} + \alpha + 2.79\text{ MeV} & (6\%) \end{cases}$$

The recoiling $\alpha$ and $^7\text{Li}$ ions stop within micrometers, and the single **$0.478\text{ MeV}$ soft gamma** is over **10× easier to shield in Lead** than Hydrogen's $2.22\text{ MeV}$ capture gamma!

---

## 4. Anatomy of a 50 cm Composite Reactor Shield

The figure below, directly computed by `shielding.attenuation.composite_shield_profile`, illustrates a classic marine/research reactor biological shield stack (**20 cm Water + 10 cm Steel + 5 cm Lead + 15 cm Borated PE**):

![Composite 50 cm Multi-Layer Reactor Shield Attenuation Profile](../assets/figures/04-composite-shield-profile.svg)

1. **Inner Water Layer (0–20 cm):** Absorbs reactor thermal heat, slows fission neutrons rapidly via $^{1}\text{H}$ elastic collisions, and reduces core gamma intensity by ~1 decade.
2. **Structural Steel Thermal Shield (20–30 cm):** Handles gamma heating stress, degrades residual $>2\text{ MeV}$ fast neutrons via $^{56}\text{Fe}(n,n'\gamma)$ inelastic scattering, and adds $5.3\text{ mfp}$ of gamma attenuation.
3. **High-$Z$ Lead Layer (30–35 cm):** Delivers $3.3\text{ mfp}$ of concentrated photoelectric/Compton gamma attenuation in just $5\text{ cm}$, wiping out upstream steel capture gammas and scattered photons.
4. **Outer Borated Polyethylene Layer (35–50 cm):** Thermalizes any surviving epithermal neutrons and captures them silently via $^{10}\text{B}(n,\alpha)^7\text{Li}$, driving fast-neutron transmission below $1.5 \times 10^{-3}$ and thermal leakage to $<10^{-12}$! (In shipboard/compact reactor shields—such as marine nuclear propulsion studied at Harbin Engineering University—a final thin outer Pb skin of $1\text{–}2\text{ cm}$ is often added outside the BPE to absorb the residual $0.478\text{ MeV}$ boron-capture gammas.)
