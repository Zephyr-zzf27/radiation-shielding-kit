# 06 · Radiation Detection Principles & Gamma-Ray Spectroscopy

> **中文导读 / Summary**: 依据 Glenn F. Knoll 经典教材《辐射探测与测量》，系统对比三大核辐射探测器家族——气体探测器（电离室、正比计数管、盖革–弥勒 GM 管）、无机闪烁体 $\text{NaI(Tl)}$ 与高纯锗半导体探测器 $\text{HPGe}$；解析能量分辨率（FWHM、Fano 因子）与 $\gamma$ 能谱核心特征峰（全能峰、康普顿坪/边、反散射峰、单/双逃逸峰）。

---

## 1. Three Pillars of Ionizing Radiation Instrumentation

Shielding calculations must always be validated by direct radiological measurement. Following Glenn F. Knoll (*Radiation Detection and Measurement*, 4th ed.), practical nuclear detectors convert deposited ionizing energy $E_{\text{dep}}$ into an electrical charge pulse $Q = N_0 e \cdot M$ via three primary physical media:

### 1.1 Gas-Filled Detectors (Ionization, Proportional & Geiger–Müller Regions)

A cylindrical gas chamber (e.g., $\text{Ar/CH}_4$ P-10 gas or $^3\text{He}$/$\text{BF}_3$ for neutrons) biased with anode voltage $V$ traverses distinct operating regimes:

1. **Ionization Chamber ($M = 1$):** Collects primary ion pairs ($W_{\text{air}} \approx 34\text{ eV/pair}$) without gas multiplication. Ideal for high-flux reactor power-range monitoring and primary calibration dose-rate surveys.
2. **Proportional Counter ($M \sim 10^2\text{–}10^4$):** Near the thin central anode wire, electric field $\mathcal{E}(r) \propto 1/r$ triggers a localized **Townsend avalanche** strictly proportional to initial ionization. Enables pulse-height discrimination—vital for $^3\text{He}$ / $\text{BF}_3$ thermal-neutron counters rejecting gamma pileup!
3. **Geiger–Müller (GM) Counter ($M \sim 10^8\text{–}10^{10}$):** UV photons spread the avalanche along the entire anode wire until positive-ion space charge quenches the discharge. Every detected ionizing event produces an identical saturated pulse (**no energy spectroscopy**, finite **dead time** $\tau_d \sim 100\ \mu\text{s}$), making GM tubes rugged workhorses for contamination & dose-rate survey meters.

### 1.2 Inorganic Scintillators: $\text{NaI(Tl)}$ & $\text{LaBr}_3(\text{Ce})$

In thallium-activated sodium iodide $\text{NaI(Tl)}$ ($\rho = 3.67\text{ g/cm}^3$, high-$Z$ Iodine $Z = 53$):
- Gamma energy excites electron–hole pairs that migrate to $\text{Tl}^+$ activator luminescence centers, emitting $\sim 38,000$ optical photons per MeV around $415\text{ nm}$ (decay time $\sim 230\text{ ns}$).
- Coupled to a **Photomultiplier Tube (PMT)** or **SiPM**, $\text{NaI(Tl)}$ offers **high intrinsic full-energy peak efficiency** at room temperature, with moderate energy resolution ($\text{FWHM} \approx 6.5\text{–}7.5\%$ at $662\text{ keV}$).
- Modern $\text{LaBr}_3(\text{Ce})$ improves resolution to $\sim 2.8\%$ at $662\text{ keV}$ with ultrafast $16\text{ ns}$ decay.

### 1.3 Semiconductor Detectors: High-Purity Germanium (HPGe)

In cryogenically cooled ($77\text{ K}$ liquid nitrogen) **HPGe** ($E_g = 0.67\text{ eV}$, ionization energy $\varepsilon = 2.96\text{ eV}$ per $e^-h^+$ pair):
- A $1\text{ MeV}$ gamma creates **$N \approx 338,000$ charge carriers**—nearly **100× more statistical quanta** than the photoelectrons leaving a $\text{NaI(Tl)}$ photocathode!
- Moreover, charge creation is sub-Poissonian with a **Fano factor** $F \approx 0.11$, shrinking statistical width dramatically:

$$\text{FWHM}_{\text{stat}} = 2.355 \sqrt{F \, \varepsilon \, E}$$

| Detector Family | Energy per Quantum | Typical FWHM @ $662\text{ keV}$ | Operating Temp | Primary Nuclear Role |
| :--- | :---: | :---: | :---: | :--- |
| **Geiger–Müller (GM)** | $\sim 30\text{ eV/ion pair}$ | N/A (binary count) | Ambient | Area survey, contamination frisking |
| **$\text{NaI(Tl)}$ Scintillator** | $\sim 100\text{–}300\text{ eV/p.e.}$ | **$\sim 46\text{ keV}$ (7.0%)** | Ambient | Portal monitors, field isotope ID, high efficiency |
| **$\text{LaBr}_3(\text{Ce})$** | $\sim 60\text{ eV/p.e.}$ | **$\sim 19\text{ keV}$ (2.9%)** | Ambient | Fast timing, compact spectroscopy |
| **HPGe Semiconductor** | **$2.96\text{ eV/}e^-h^+$** | **$\sim 1.3\text{ keV}$ (0.20%)** | $77\text{ K}$ ($\text{LN}_2$) | Precision radionuclide assay, environmental remediation verification |

---

## 2. Anatomy of a Gamma-Ray Pulse-Height Spectrum

When monoenergetic $\gamma$-rays of energy $E_\gamma$ strike a finite-volume $\text{NaI(Tl)}$ or HPGe crystal, the recorded pulse-height histogram mirrors the exact Chapter 1 interaction physics:

1. **Full-Energy Photopeak ($E = E_\gamma$):** Photoelectric absorption (or multiple Compton scatters ending in photoelectric capture) deposits 100% of $E_\gamma$. The photopeak centroid identifies the radionuclide; its net area yields activity $A$.
2. **Compton Continuum & Sharp Compton Edge ($E_C$):** Single Compton scatters where the scattered photon escapes the crystal produce a broad continuum cutting off at the $180^\circ$ backscatter energy:
   $$E_C = E_\gamma \left(1 - \frac{1}{1 + 2 E_\gamma / m_e c^2}\right)$$
   - For $^{137}\text{Cs}$ ($E_\gamma = 661.7\text{ keV}$): $E_C = \mathbf{477.3\text{ keV}}$ (gap to photopeak $\Delta E = 184.4\text{ keV}$).
   - For $^{60}\text{Co}$ ($1332.5\text{ keV}$): $E_C = \mathbf{1118.1\text{ keV}}$.
3. **Backscatter Peak ($E_{\text{bs}}$):** Source photons that scatter $180^\circ$ off the **surrounding Lead shield** and enter the detector appear as a broad bump at:
   $$E_{\text{bs}} = \frac{E_\gamma}{1 + 2 E_\gamma / m_e c^2} \xrightarrow{E_\gamma \gg m_e c^2} \frac{m_e c^2}{2} = 255.5\text{ keV}$$
   *(Engineering detail: graded-Z lead caves line the inner Pb wall with thin Cd + Cu sheets to absorb $75\text{–}85\text{ keV}$ Pb K-shell fluorescence X-rays!)*
4. **Single-Escape & Double-Escape Peaks (for $E_\gamma > 1.022\text{ MeV}$):** When pair production occurs inside the crystal, one or both $511\text{ keV}$ positron annihilation photons may escape, producing sharp satellite peaks at:
   $$E_{\text{SE}} = E_\gamma - 0.511\text{ MeV}, \qquad E_{\text{DE}} = E_\gamma - 1.022\text{ MeV}$$
   For $^{16}\text{N}$ ($6.129\text{ MeV}$) in a PWR primary-coolant HPGe monitor, the double-escape peak at $5.107\text{ MeV}$ and single-escape peak at $5.618\text{ MeV}$ often tower over the full-energy peak itself!

---

## 3. Minimum Detectable Activity (MDA) & Shielding Background

In environmental radiological assay (such as verifying purified effluent or soil remediation), detector shielding directly governs the **Currie Minimum Detectable Activity (MDA)**:

$$\text{MDA} = \frac{2.71 + 4.65\sqrt{B_{\text{bg}}}}{\varepsilon(E)\, y_\gamma \, t_{\text{live}} \, m}$$

Surrounding an HPGe crystal with $10\text{ cm}$ of low-background aged Lead + graded Tin/Copper liner slashes ambient background $B_{\text{bg}}$ by over $100\times$, enabling sub-$\text{Bq/kg}$ detection of $^{137}\text{Cs}$, $^{60}\text{Co}$, and $^{131}\text{I}$—the quantitative foundation of environmental nuclear protection.
