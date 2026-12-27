# 04 · Relativistic Cherenkov Radiation & The Frank–Tamm Spectrum

> **中文导读 / Summary**: 为什么水下核反应堆堆芯会散发令人震撼的深蓝色切伦科夫辉光？本章从狭义相对论运动学（洛伦兹因子 $\gamma$、速度 $\beta = v/c$）、电介质中的“超光速”电磁激波（惠更斯马赫锥 $\cos\theta_c = 1/(n\beta)$）与 **Frank–Tamm 公式**（$d^2N/(dx\,d\lambda) \propto 1/\lambda^2$，能流密度 $\propto 1/\lambda^3$）出发，给出轻水中电子阈值动能 $E_{\text{th}} \approx 0.262\text{ MeV}$ 与极限锥角 $41.4^\circ$ 的完整推导。

---

## 1. Superluminal Phase Velocity in a Dielectric Medium

While Einstein's special relativity forbids any massive particle from exceeding the **vacuum speed of light** $c = 2.99792 \times 10^8\text{ m/s}$, light slows down inside a transparent optical dielectric of refractive index $n > 1$ to a phase velocity:

$$v_p = \frac{c}{n}$$

In light water ($n = 1.333$), $v_p = 0.750\,c$. High-energy beta electrons emitted by fission products (and Compton-recoil electrons knocked loose by prompt reactor $\gamma$-rays) routinely travel at $0.85\,c\text{–}0.99\,c$—**faster than light travels in water**!

As this relativistic charge $q = z e$ zips through the dielectric, it transiently polarizes surrounding $\text{H}_2\text{O}$ molecules. Because the particle outruns the electromagnetic relaxation wavelets it excites, those spherical Huygens wavelets interfere constructively along a coherent **electromagnetic shockwave cone**—the optical exact analog of a supersonic jet's acoustic Mach cone!

---

## 2. Relativistic Kinematics, Threshold Energy & Cone Half-Angle

For a charged particle of rest energy $m_0 c^2$ ($0.5110\text{ MeV}$ for $e^-$) and kinetic energy $E_k$:

$$\gamma = 1 + \frac{E_k}{m_0 c^2}, \qquad \beta = \frac{v}{c} = \sqrt{1 - \frac{1}{\gamma^2}}$$

### 2.1 Cherenkov Threshold Condition

Coherent emission occurs if and only if $v > c/n$, i.e., $n\beta > 1$. Setting $\beta_{\text{th}} = 1/n$ gives the threshold Lorentz factor and kinetic energy:

$$\gamma_{\text{th}} = \frac{1}{\sqrt{1 - 1/n^2}} = \frac{n}{\sqrt{n^2 - 1}}, \qquad E_{\text{th}} = m_0 c^2 \left(\frac{n}{\sqrt{n^2 - 1}} - 1\right)$$

| Dielectric Medium | Refractive Index $n$ | $\beta_{\text{th}} = 1/n$ | Electron $E_{\text{th}}$ (MeV) | Max Angle $\theta_{\max} = \arccos(1/n)$ | Application |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Silica Aerogel** | 1.050 | 0.9524 | **1.163 MeV** | $17.75^\circ$ | Particle-ID threshold counters (RICH) |
| **Heavy Water ($\text{D}_2\text{O}$)** | 1.328 | 0.7530 | **0.266 MeV** | $41.15^\circ$ | SNO solar neutrino observatory, CANDU pools |
| **Light Water ($\text{H}_2\text{O}$)** | 1.333 | 0.7502 | **0.262 MeV** | **$41.39^\circ$** | Swimming-pool research reactors, Super-K |
| **Lead Flint Glass (SF57)** | 1.620 | 0.6173 | **0.140 MeV** | $51.88^\circ$ | Electromagnetic calorimeters, hot-cell windows |

### 2.2 Cherenkov Mach-Cone Geometry

During time $\Delta t$, the electron advances a distance $v\,\Delta t = \beta c\,\Delta t$, while an optical wavelet emitted at $t = 0$ expands to radius $(c/n)\Delta t$. The wavefront normal $\vec{k}$ makes the **Cherenkov half-angle** $\theta_c$ with the particle velocity vector:

$$\cos\theta_c = \frac{(c/n)\,\Delta t}{\beta c\,\Delta t} = \frac{1}{n\beta}, \qquad \theta_c = \arccos\!\left(\frac{1}{n\beta}\right)$$

- At threshold ($E_k = E_{\text{th}}$), $\theta_c = 0^\circ$ (emission collapses strictly forward with zero yield).
- As $E_k \gg m_0 c^2$ ($\beta \to 1$) in water ($n = 1.333$), $\theta_c$ saturates at **$41.39^\circ$**.

![Relativistic Cherenkov Shockwave Cone and Frank-Tamm Visible Spectrum](../assets/figures/03-cherenkov-cone-and-spectrum.svg)

---

## 3. The Frank–Tamm Formula: Why Reactor Pools Glow Electric Blue

Solved in 1937 by Ilya Frank and Igor Tamm (earning the 1958 Nobel Prize in Physics jointly with Pavel Cherenkov), the differential number of Cherenkov photons radiated per unit track length $dx$ and unit wavelength interval $d\lambda$ is:

$$\frac{d^2 N}{dx\,d\lambda} = \frac{2\pi\alpha z^2}{\lambda^2}\left(1 - \frac{1}{n(\lambda)^2 \beta^2}\right) = \frac{2\pi\alpha z^2}{\lambda^2}\sin^2\theta_c$$

where $\alpha = e^2 / (4\pi\varepsilon_0 \hbar c) \approx 1/137.036$ is the fine-structure constant. Multiplying by the energy per photon $E_\gamma = hc/\lambda$ yields the **spectral energy density**:

$$\frac{d^2 E}{dx\,d\lambda} = \frac{2\pi\alpha h c z^2}{\lambda^3}\sin^2\theta_c \propto \frac{1}{\lambda^3}$$

Look at what the $\lambda^{-2}$ photon law and $\lambda^{-3}$ energy law mean across the visible band ($380\text{–}700\text{ nm}$):

1. **Short-Wavelength Dominance:** Violet-blue photons at $400\text{ nm}$ are emitted **$3.06\times$ more abundantly in count** (and **$5.36\times$ higher in radiated power!**) than red photons at $700\text{ nm}$.
2. **Ultraviolet Cutoff + Human Scotopic Vision:** Even more Cherenkov radiation is emitted in the near-UV ($200\text{–}380\text{ nm}$), where water begins absorbing strongly below $\sim 200\text{ nm}$ and the human eye's cornea/lens blocks $<380\text{ nm}$. Convolving the rising $\lambda^{-2}$ tail with the eye's blue-sensitive S-cones and rod sensitivity produces the unmistakable **deep electric-blue Cherenkov luminescence**.
3. **Quantitative Yield in a Reactor Pool:** Integrating analytically over $380\text{–}700\text{ nm}$:
   $$\frac{dN}{dx} = 2\pi\alpha z^2 \sin^2\theta_c \left(\frac{1}{\lambda_{\min}} - \frac{1}{\lambda_{\max}}\right)$$
   For a $1.5\text{ MeV}$ fission-product beta electron in water ($n = 1.333$, $\beta = 0.967$), `shielding.cherenkov.integrated_cherenkov_yield` yields **$219.7\text{ visible photons/cm}$** ($606\text{ eV/cm}$ — tiny compared to the electron's $\sim 2\text{ MeV/cm}$ collisional ionization loss, yet multiplied across $10^{17}\text{ fissions/s}$ in a megawatt pool reactor, bright enough to illuminate the entire reactor bay!).

> **Engineering Applications:** Beyond visual core inspection, Cherenkov light powers **IAEA spent-fuel verification (ICVD)**, **on-line reactor thermal power monitoring**, **water-Cherenkov neutrino telescopes** (Super-Kamiokande, JUNO outer veto), and **medical FLASH radiotherapy dosimetry**.
