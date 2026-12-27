# 01 · Photon–Matter Interactions & NIST XCOM Regimes

> **中文导读 / Summary**: 光子与物质相互作用的三大主导机制——光电效应（$\tau \propto Z^4/E^3$）、康普顿散射（Klein–Nishina 微分截面）与电子对效应（$E > 2m_e c^2 = 1.022\text{ MeV}$），及其在 NIST XCOM 质量衰减系数 $\mu/\rho$ 谱线中的 K 吸收限与铅最小衰减谷物理成因。

---

## 1. Macroscopic Attenuation and Interaction Cross-Sections

Unlike charged particles (which lose energy continuously via thousands of Coulomb collisions and therefore possess a finite range), **X-rays and gamma photons** are electrically neutral and interact stochastically in discrete catastrophic events. For a narrow, monoenergetic beam of photon energy $E$, the total **linear attenuation coefficient** $\mu(E)$ ($\text{cm}^{-1}$) is the sum of the macroscopic probabilities per unit path length of all competing interactions (Knoll, Ch. 2; Shultis & Faw, Ch. 3):

$$\mu(E) = \tau(E) + \sigma_{\text{incoh}}(E) + \kappa(E) \quad (+ \sigma_{\text{coh}})$$

Dividing by the material mass density $\rho$ ($\text{g/cm}^3$) removes state/density dependence and yields the **mass attenuation coefficient** $\mu/\rho$ ($\text{cm}^2/\text{g}$), tabulated in the **NIST XCOM** database:

$$\frac{\mu}{\rho}(E) = \frac{\tau}{\rho} + \frac{\sigma}{\rho} + \frac{\kappa}{\rho} = \frac{N_A}{A}\left(\sigma_{\text{pe}} + Z\,\sigma_{\text{KN}} + \sigma_{\text{pair}}\right)$$

![NIST XCOM Photon Mass Attenuation Coefficients](../assets/figures/01-nist-mass-attenuation.svg)

---

## 2. The Three Dominant Interaction Mechanisms

### 2.1 Photoelectric Absorption ($\tau/\rho$)

An incident photon of energy $h\nu$ transfers **100% of its energy** to a tightly bound inner-shell orbital electron (typically K- or L-shell), ejecting a photoelectron with kinetic energy:

$$E_{e^-} = h\nu - E_b$$

where $E_b$ is the shell binding energy. Conservation of momentum requires the recoil of the entire parent atom; hence **a free electron cannot absorb a photon photoelectrically**. Across the X-ray and low-energy $\gamma$ domain ($E \lesssim 0.5\text{ MeV}$ in high-$Z$ absorbers), the atomic photoelectric cross-section scales dramatically with atomic number $Z$ and energy $E$:

$$\tau_{\text{atomic}} \propto \frac{Z^{n}}{E^{3.0\text{–}3.5}}, \qquad n \in [4, 5]$$

**Absorption Edges (K-Edges):** Whenever $h\nu$ crosses upward past the K-shell binding energy ($E_K = 88.005\text{ keV}$ for Lead $Z=82$; $E_K = 69.525\text{ keV}$ for Tungsten $Z=74$), two deeply bound K-shell electrons suddenly become kinematically accessible, creating a razor-sharp **upward discontinuity** in $\tau/\rho$ (a $4.6\times$ jump in Lead from $1.57$ to $7.28\text{ cm}^2/\text{g}$). The ensuing inner-shell vacancy relaxes via characteristic **X-ray fluorescence** or **Auger electron** emission.

### 2.2 Incoherent Compton Scattering ($\sigma/\rho$)

In the intermediate nuclear-reactor gamma band ($0.5\text{–}3.0\text{ MeV}$), photon energies vastly exceed atomic binding energies, and photons scatter elastically off quasi-free electrons. Relativistic energy-momentum conservation gives the scattered photon energy $E'$ as a function of deflection angle $\theta$:

$$E'(\theta) = \frac{E}{1 + \alpha(1 - \cos\theta)}, \qquad \alpha \equiv \frac{E}{m_e c^2}$$

The maximum energy transfer occurs in a head-on backscatter ($\theta = 180^\circ$), defining the **Compton edge** in gamma spectroscopy:

$$T_{\max} = E - E'(180^\circ) = E \cdot \frac{2\alpha}{1 + 2\alpha}$$

The angular differential cross-section per electron is governed by the **Klein–Nishina formula**:

$$\frac{d\sigma_{\text{KN}}}{d\Omega} = \frac{r_e^2}{2}\left(\frac{E'}{E}\right)^2\left(\frac{E'}{E} + \frac{E}{E'} - \sin^2\theta\right)$$

Because the atomic Compton cross-section scales linearly with electron count ($Z$) while atomic mass scales as $A \approx 2Z$, the Compton mass attenuation $\sigma/\rho \propto Z/A \approx 0.4\text{–}0.5$ is **nearly independent of material composition** (except hydrogen, where $Z/A = 1$, making Water and Polyethylene slightly superior Compton scatterers per unit mass!).

### 2.3 Electron–Positron Pair Production ($\kappa/\rho$)

When the photon energy exceeds twice the electron rest mass,

$$E > 2 m_e c^2 = 1.021998\text{ MeV}$$

the photon can materialize in the nuclear Coulomb field into an $e^- e^+$ pair sharing excess kinetic energy $T_{e^-} + T_{e^+} = E - 2 m_e c^2$. Near threshold, the Bethe–Heitler phase-space cross-section rises steeply ($\propto (E - 2m_e c^2)^3$), and at multi-MeV energies scales approximately as:

$$\kappa_{\text{atomic}} \propto Z^2 \ln\!\left(\frac{2E}{m_e c^2}\right) \implies \frac{\kappa}{\rho} \propto \frac{Z^2}{A} \approx \frac{Z}{2}$$

Once the positron thermalizes, it annihilates with an ambient electron into **two collinear $0.511\text{ MeV}$ annihilation photons**—a critical secondary radiation source in high-energy shielding ($^{16}\text{N}$ $6.13\text{ MeV}$ PWR coolant gammas).

---

## 3. Verified Shielding Benchmarks from `shielding.nist_xcom`

Because $\tau/\rho$ falls steeply as $E^{-3}$ while $\kappa/\rho$ rises logarithmically above $1.022\text{ MeV}$, heavy elements exhibit a characteristic **minimum in $\mu/\rho$** (around $3.5\text{–}4.0\text{ MeV}$ for Lead and Tungsten). Paradoxically, a $10\text{ MeV}$ photon is *more* readily attenuated in Lead than a $3.8\text{ MeV}$ photon!

| Material | Density $\rho$ ($\text{g/cm}^3$) | $Z_{\text{eff}}$ | $\mu/\rho$ @ $0.662\text{ MeV}$ ($\text{cm}^2/\text{g}$) | HVL @ $^{137}\text{Cs}$ (cm) | HVL @ $^{60}\text{Co}$ $1.25\text{ MeV}$ (cm) | Dominant @ $1.0\text{ MeV}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Tungsten (W)** | 19.25 | 74.0 | 0.0925 | **0.389** | 0.660 | Compton (81%) + PE (19%) |
| **Lead (Pb)** | 11.34 | 82.0 | 0.1051 | **0.581** | **1.056** | Compton (74%) + PE (26%) |
| **Steel (Fe)** | 7.87 | 26.0 | 0.0724 | 1.216 | 1.651 | Compton (99.4%) |
| **Concrete** | 2.30 | 11.6 | 0.0765 | 3.941 | 5.298 | Compton (99.9%) |
| **Water ($\text{H}_2\text{O}$)** | 1.00 | 7.42 | 0.0856 | 8.097 | 10.95 | Compton (99.99%) |
| **Borated PE** | 0.95 | 5.50 | 0.0877 | 8.319 | 11.25 | Compton (99.99%) |

> **Engineering Takeaway:** For compact gamma shields below $2\text{ MeV}$, mass density $\rho$ and high $Z$ reign supreme (Tungsten cuts thickness by ~33% relative to Lead). Yet once we include fast neutrons or structural containment cost, high-$Z$ metals alone are never sufficient—motivating the multi-layer broad-beam theory in Chapter 2 and neutron moderation in Chapter 3.
