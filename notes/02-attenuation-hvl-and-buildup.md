# 02 · Narrow-Beam vs. Broad-Beam Attenuation, HVL & Taylor Buildup Factors

> **中文导读 / Summary**: 从理想“窄束”指数衰减（比尔–朗伯定律、半值层 HVL、什值层 TVL）到工程实际“宽束”几何中的**积累因子（Buildup Factor）**理论：深入解析 ANSI/ANS-6.4.3 Taylor 双指数拟合、几何级数（G–P）方法以及多层复合屏蔽体的 Broder 与 Kitazume 积累因子合成法则。

---

## 1. Narrow-Beam Exponential Law, HVL & TVL

In a tightly collimated **narrow-beam ("good geometry")** experiment, any photon that undergoes either absorption *or* Compton scattering through even a tiny angle misses the detector. The uncollided photon flux $\phi_u(x)$ satisfies the differential Beer–Lambert equation:

$$\frac{d\phi_u}{dx} = -\mu(E)\,\phi_u(x) \implies \phi_u(x) = \phi_0\, e^{-\mu x}$$

Two engineering metrics summarize single-material narrow-beam effectiveness:

- **Mean Free Path (MFP):** $\lambda = 1 / \mu$, the average distance a photon travels before its first interaction. The dimensionless product $X = \mu x$ is the **optical thickness** in mean free paths.
- **Half-Value Layer (HVL):** thickness reducing uncollided intensity by $50\%$:
  $$\text{HVL} = \frac{\ln 2}{\mu} \approx \frac{0.6931}{\mu}$$
- **Tenth-Value Layer (TVL):** thickness reducing uncollided intensity by $90\%$:
  $$\text{TVL} = \frac{\ln 10}{\mu} \approx \frac{2.3026}{\mu} = 3.3219\,\text{HVL}$$

For a stacked multi-layer slab of $N$ materials with thicknesses $x_1, \dots, x_N$, the narrow-beam transmission is strictly multiplicative and **independent of layer ordering**:

$$T_{\text{uncollided}} = \prod_{i=1}^{N} e^{-\mu_i x_i} = \exp\!\left(-\sum_{i=1}^{N} \mu_i x_i\right)$$

---

## 2. Broad-Beam Geometry & The Buildup Factor $B(E, \mu x)$

Real nuclear shields—reactor pressure vessels, hot-cell walls, spent-fuel casks, and radiotherapy bunkers—are **broad-beam ("poor geometry")** systems. Photons initially directed away from the detector can Compton-scatter inside the slab *back* toward the receptor, and pair-produced positrons emit $0.511\text{ MeV}$ annihilation gammas. Relying blindly on $e^{-\mu x}$ can **underestimate actual biological dose by a factor of $10\times$ to $100\times$** in thick water or concrete shields!

To retain the algebraic simplicity of point-kernel shielding while honoring full Boltzmann transport physics, nuclear engineers define the **exposure/dose buildup factor** (Shultis & Faw, Ch. 7):

$$B(E, \mu x) \equiv \frac{\dot{H}_{\text{total}}(x)}{\dot{H}_{\text{uncollided}}(x)} = 1 + \frac{\dot{H}_{\text{scattered}}(x)}{\dot{H}_{\text{uncollided}}(x)} \ge 1$$

so that the true broad-beam transmission becomes:

$$\frac{\dot{H}(x)}{\dot{H}_0} = B(E, \mu x)\, e^{-\mu x}$$

![Narrow-Beam vs Broad-Beam Photon Transmission and Taylor Buildup Factor](../assets/figures/02-buildup-vs-uncollided.svg)

### Why Water Has Much Higher Buildup Than Lead at $1.0\text{ MeV}$

Look closely at Panel B above: at $\mu x = 10\text{ mfp}$ for $1.0\text{ MeV}$ photons, $B_{\text{Water}} \approx 23.8$ whereas $B_{\text{Lead}} \approx 3.60$. Why?

- In **low-$Z$ Water** ($Z_{\text{eff}} = 7.42$), a Compton-scattered photon downgraded to $0.3\text{ MeV}$ or $0.1\text{ MeV}$ STILL encounters almost pure Compton scattering ($\tau/\rho \ll \sigma/\rho$). Photons survive dozens of random-walk scatters and diffuse deep into the shield!
- In **high-$Z$ Lead** ($Z = 82$), once a $1.0\text{ MeV}$ photon loses energy in a single Compton collision to $\lesssim 0.4\text{ MeV}$, the $Z^4/E^3$ photoelectric cross-section spikes enormously and **immediately terminates** the scattered photon before it can reach the detector.
- Conversely, at very high photon energies ($6\text{–}10\text{ MeV}$), Lead's buildup rises steeply at large $\mu x$ because pair-production positrons and energetic electrons spawn secondary bremsstrahlung and $0.511\text{ MeV}$ annihilation radiation near the Pb minimum!

---

## 3. Analytical Parameterizations: Taylor vs. Geometric Progression (G–P)

### 3.1 Taylor Bi-Exponential Formula (Implemented in `shielding.attenuation`)

The **Taylor representation** expresses buildup as a clean two-exponential sum:

$$B(E, X) = A_1 e^{-\alpha_1 X} + (1 - A_1) e^{-\alpha_2 X}, \qquad X = \mu x$$

Its mathematical elegance is unmatched for analytical point-kernel integration (converting $B(\mu x)e^{-\mu x}$ into two modified exponential kernels $A_1 e^{-(1+\alpha_1)\mu x} + (1-A_1)e^{-(1+\alpha_2)\mu x}$):

- At zero thickness ($X = 0$), $B(E, 0) = A_1 + (1 - A_1) = 1$ **identically**.
- With $A_1 > 1$, $\alpha_1 < 0$, and $\alpha_2 \ge 0$, its derivative $dB/dX = A_1(-\alpha_1)e^{-\alpha_1 X} + (A_1 - 1)\alpha_2 e^{-\alpha_2 X} > 0$ guarantees strict physical monotonicity $B(X) \ge 1$ everywhere.

### 3.2 ANSI/ANS-6.4.3 Geometric Progression (G–P) Formula

For benchmark-grade transport up to $40\text{ mfp}$, the ANSI/ANS-6.4.3 standard uses Harima's 5-parameter **G–P formula**:

$$B(E, X) = 1 + (b - 1)\frac{K^X - 1}{K - 1} \quad (K \neq 1), \qquad K(X) = c X^a + d\frac{\tanh(X/X_k - 2) - \tanh(-2)}{1 - \tanh(-2)}$$

which captures K-edge fluorescence bumps and deep-penetration bremsstrahlung within $\pm 3\%$.

---

## 4. Multi-Layer Composite Buildup: Broder & Kitazume Synthesis

When a shield consists of $N$ dissimilar slabs with cumulative optical thicknesses $X_k = \sum_{j=1}^k \mu_j x_j$, single-material buildup tables no longer apply directly. Two classical multi-layer syntheses are implemented in `shielding.attenuation.multi_layer_buildup`:

1. **Broder Telescoping Formula:**
   $$B_{\text{Broder}} = B_N(X_N) + \sum_{k=1}^{N-1}\left[B_k(X_k) - B_{k+1}(X_k)\right] = B_1(X_1) + \sum_{k=2}^{N}\left[B_k(X_k) - B_k(X_{k-1})\right]$$
   Written in telescoping form, every bracket $B_k(X_k) - B_k(X_{k-1}) \ge 0$, guaranteeing $B_{\text{Broder}} \ge 1$ and exact invariance when a homogeneous slab is subdivided.
2. **Kitazume High-$Z$ Ordering Correction:**
   While uncollided attenuation $e^{-\sum \mu_i x_i}$ is commutative, **broad-beam dose depends on slab order!** Placing a **low-$Z$ slab (Water/Concrete) first** and a **high-$Z$ slab (Lead/Tungsten) on the detector side** yields lower total photon dose than the reverse order, because the downstream high-$Z$ slab photoelectrically sweeps up the soft Compton-scattered photons generated in the upstream low-$Z$ layer. Kitazume models this via an exponential suppression factor $\exp(-\alpha_k \Delta X_k)$ whenever $Z_k > Z_{k-1}$.

> **Shielding Rule of Thumb:** Never design a thick water or concrete shield using HVL tables alone—always evaluate $B_{\text{eff}}(E, \sum \mu_i x_i)$ and check layer ordering!
