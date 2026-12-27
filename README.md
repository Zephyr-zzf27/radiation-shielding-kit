<div align="center">

# `radiation-shielding-kit`

### Multi-Layer Gamma/Neutron Shielding, Frank–Tamm Cherenkov Electrodynamics & ICRP-74 Dosimetry

**English** · [简体中文](README.zh-CN.md) · [Interactive Web App (GitHub Pages)](https://zephyr-zzf27.github.io/radiation-shielding-kit/) · [Author Homepage](https://zephyr-zzf27.github.io/)

[![License: MIT](https://img.shields.io/badge/License-MIT-123B5D.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-475569.svg)](pyproject.toml)
[![Physics Tests](https://img.shields.io/badge/Unit%20Tests-21%2F21%20Passing-1F6E5C.svg)](tests/test_shielding.py)
[![Monograph](https://img.shields.io/badge/Monograph-7%20Chapters-9A3412.svg)](notes/07-reactor-biological-shielding-and-spent-fuel.md)

</div>

---

`radiation-shielding-kit` (Tier 05 of 05) is a verified Python/NumPy/SciPy numerical radiation physics package paired with an offline-capable interactive web application (`docs/`) and a seven-chapter monograph (`notes/`). All cross-sections, buildup formulations, electrodynamic yields, and radiological protection criteria are grounded directly in canonical references:

- **Glenn F. Knoll**, *Radiation Detection and Measurement* (4th ed., John Wiley & Sons, 2010)
- **J. Kenneth Shultis & Richard E. Faw**, *Radiation Shielding* (American Nuclear Society, 2000)
- **NIST XCOM**, Photon Cross Sections Database ($0.05\text{–}10.0\text{ MeV}$, including K-edge discontinuities)
- **ANSI/ANS-6.4.3**, Gamma-Ray Attenuation Coefficients and Taylor Buildup Factors (Broder & Kitazume multi-layer synthesis)
- **ICRP Publication 74 / 103** & **GB 18871-2002**, AP photon fluence-to-effective-dose conversion and ALARA zone criteria
- **I. M. Frank & I. E. Tamm (1937)**, Relativistic Cherenkov threshold kinematics, Mach cone geometry, and $1/\lambda^2$ optical spectrum

Author: **Zefeng Zhang (`Zephyr-zzf27`)**, B.Eng. in Nuclear Engineering and Nuclear Technology (2025 cohort), College of Nuclear Science and Technology, **Harbin Engineering University**.

---

## Interactive Web Application (`docs/`)

Zero-CDN GitHub Pages application (`docs/index.html`) styled in a light-first archival paper layout with optional matte dark toggle, English / 中文 interface switching, and bundled offline KaTeX math rendering:

1. **01 · Multi-Layer Shielding Solver**: Evaluate $^{60}\text{Co}$, $^{137}\text{Cs}$, $^{131}\text{I}$, $^{192}\text{Ir}$, $^{16}\text{N}$ ($6.129\text{ MeV}$ PWR coolant prompt $\gamma$), or monoenergetic $0.05\text{–}10.0\text{ MeV}$ sources across up to 5 stacked slabs (`Lead`, `Tungsten`, `Steel`, `Concrete`, `Water`, `Borated PE`). Includes five benchmark presets—among them the **$30\text{ cm}$ PWR Spent-Fuel Dry Cask** (`Steel + Lead + Borated PE + Steel`)—real-time NIST XCOM interaction-weighted photon transport, log-scale depth-transmission profiles, Broder/Kitazume buildup comparison, HVL/TVL, ALARA stay time and stand-off distance, and two-group neutron shielding assessment.
2. **02 · Cherenkov & Frank–Tamm Lab**: Vary electron kinetic energy ($0.05\text{–}5.00\text{ MeV}$) and dielectric refractive index ($1.02\text{–}1.80$, with presets for $\text{H}_2\text{O}$, $\text{D}_2\text{O}$, silica aerogel, and flint glass) across $E_{\text{th}} = m_e c^2(n/\sqrt{n^2-1} - 1)$ to inspect Huygens spherical wavelets forming a coherent Mach wavefront ($\cos\theta_c = 1/(n\beta)$) alongside the interactive Frank–Tamm $1/\lambda^2$ photon yield and $1/\lambda^3$ spectral energy density curves ($380\text{–}700\text{ nm}$).
3. **03 · Seven-Chapter Monograph Reader**: Full-text search, offline KaTeX typesetting, and embedded white-paper vector SVG figures covering photon interactions through PWR $^{16}\text{N}$ biological shielding and spent-fuel dry-cask design.

---

## Verified Physics Benchmarks (`21/21` Unit Tests Passing)

| Physics Benchmark | Computed Value (`shielding`) | Canonical Reference |
| :--- | :---: | :--- |
| **Lead HVL** @ $^{137}\text{Cs}$ ($0.6617\text{ MeV}$) | **$0.5813\text{ cm}$** | NIST XCOM / Knoll ($0.56\text{–}0.60\text{ cm}$) |
| **Lead HVL** @ $^{60}\text{Co}$ avg ($1.25\text{ MeV}$) | **$1.056\text{ cm}$** | NIST XCOM / Shultis & Faw ($1.04\text{–}1.10\text{ cm}$) |
| **Tungsten HVL** @ $^{137}\text{Cs}$ ($0.6617\text{ MeV}$) | **$0.3891\text{ cm}$** | NIST XCOM ($\rho = 19.25\text{ g/cm}^3$) |
| **Lead K-Edge Discontinuity** ($88.005\text{ keV}$) | **$4.64\times$ upward $\tau/\rho$ jump** | NIST XCOM ($1.57 \to 7.28\text{ cm}^2/\text{g}$) |
| **Electron Cherenkov Threshold** in $\text{H}_2\text{O}$ | **$0.2618\text{ MeV}$** ($n=1.333$) / **$0.2641\text{ MeV}$** ($n=1.330$) | Exact $m_e c^2(n/\sqrt{n^2-1} - 1)$ |
| **Cherenkov Asymptotic Cone Angle** ($\beta \to 1, \text{H}_2\text{O}$) | **$41.39^\circ$** | Exact $\arccos(1/1.333) = 41.395^\circ$ |
| **Frank–Tamm Visible Yield** ($1.5\text{ MeV}\ e^-, 380\text{–}700\text{ nm}$) | **$219.7\text{ photons/cm}$** | Frank & Tamm (1937) analytic & quadrature |
| **$^{60}\text{Co}$ Specific Effective Dose Constant** ($1\text{ GBq} @ 1\text{ m}$) | **$302.49\ \mu\text{Sv/h}$** | ICRP-74 AP ($\approx 305\ \mu\text{Sv/h}$) |
| **$^{137}\text{Cs}$ Specific Effective Dose Constant** ($1\text{ GBq} @ 1\text{ m}$) | **$73.12\ \mu\text{Sv/h}$** | ICRP-74 AP ($\approx 75\ \mu\text{Sv/h}$) |
| **PWR $^{16}\text{N}$ Radial Shield** ($20\text{ H}_2\text{O} + 20\text{ Fe} + 150\text{ Conc}$, $10\text{ TBq} @ 3\text{ m}$) | **$391.7\text{ mSv/h} \to 1.51\ \mu\text{Sv/h}$** ($B_{\text{eff}} = 8.02$) | GB 18871-2002 $\le 2.5\ \mu\text{Sv/h}$ boundary |
| **PWR Dry Cask** ($4\text{ Fe} + 10\text{ Pb} + 14\text{ BPE} + 2\text{ Fe}$, $1\text{ TBq}\ ^{60}\text{Co} @ 2\text{ m}$) | **$31.97\ \mu\text{Sv/h}$** ($T_{\text{fast}} = 2.15 \times 10^{-2}$) | IAEA SSR-6 $\le 100\ \mu\text{Sv/h}$ @ $2\text{ m}$ |

---

## Vector Scientific Figures (`assets/figures/`)

All five figures are generated directly from `shielding` NumPy/SciPy numerical outputs without `matplotlib` (`py -3.10 scripts/generate_figures.py`), styled on white archival paper for publication clarity:

<p align="center">
  <img src="assets/figures/01-nist-mass-attenuation.svg" alt="NIST XCOM Mass Attenuation Coefficients" width="94%"/>
</p>
<p align="center">
  <img src="assets/figures/03-cherenkov-cone-and-spectrum.svg" alt="Cherenkov Mach Cone and Frank-Tamm Visible Spectrum" width="94%"/>
</p>
<p align="center">
  <img src="assets/figures/04-composite-shield-profile.svg" alt="Composite 50 cm Multi-Layer Reactor Shield Profile" width="94%"/>
</p>

Additional figures in `assets/figures/`:
- [`02-buildup-vs-uncollided.svg`](assets/figures/02-buildup-vs-uncollided.svg) — Narrow-Beam vs. Broad-Beam Taylor Buildup Factor across $0\text{–}12\text{ mfp}$
- [`05-alara-dose-comparison.svg`](assets/figures/05-alara-dose-comparison.svg) — Seven-Decade Logarithmic Ionizing Radiation Dose Scale & ICRP-103 / GB 18871-2002 Limits

---

## Python Quickstart

```bash
# 1. Run all 21 physics verification tests
py -3.10 -m unittest discover -s tests -v

# 2. Regenerate all 5 archival vector SVG figures
py -3.10 scripts/generate_figures.py

# 3. Rebuild docs/data.js (syncing NIST XCOM / Taylor / ICRP-74 + 7 monographs)
node build.mjs
```

```python
from shielding import (
    ShieldLayer,
    point_source_dose_rate,
    attenuate_neutrons,
    integrated_cherenkov_yield,
)

# 1. PWR primary biological shield against 10 TBq N-16 (6.129 / 7.115 MeV) at 3.0 m
pwr = [ShieldLayer("water", 20.0), ShieldLayer("steel", 20.0), ShieldLayer("concrete", 150.0)]
n16 = point_source_dose_rate(activity_gbq=1e4, distance_m=3.0, isotope="n16", layers=pwr)
print(f"PWR N-16: {n16['unshielded_usv_h']/1e3:.1f} mSv/h -> {n16['shielded_usv_h']:.2f} uSv/h (B={n16['effective_buildup']:.2f})")

# 2. Spent-fuel dry storage cask (30 cm Steel / Pb / Borated PE / Steel) at 2.0 m
cask = [ShieldLayer("steel", 4.0), ShieldLayer("lead", 10.0), ShieldLayer("borated_pe", 14.0), ShieldLayer("steel", 2.0)]
cs = point_source_dose_rate(activity_gbq=1e4, distance_m=2.0, isotope="cs137", layers=cask)
co = point_source_dose_rate(activity_gbq=1e3, distance_m=2.0, isotope="co60", layers=cask)
nr = attenuate_neutrons(cask)
print(f"Dry Cask: Cs-137 (10 TBq)={cs['shielded_usv_h']:.3f} uSv/h | Co-60 (1 TBq)={co['shielded_usv_h']:.2f} uSv/h | T_fast={nr['fast_transmission']:.2e}")

# 3. Relativistic Cherenkov radiation in light water (n = 1.333)
cher = integrated_cherenkov_yield(kinetic_energy_mev=1.5, refractive_index=1.333)
print(f"Cherenkov: E_th={cher['threshold_mev']:.4f} MeV, theta_c={cher['theta_deg']:.2f} deg, yield={cher['photons_per_cm']:.1f} ph/cm")
```

---

## Seven-Chapter Monograph (`notes/`)

| # | Monograph | Core Topics |
| :---: | :--- | :--- |
| **01** | [`01-photon-matter-interactions.md`](notes/01-photon-matter-interactions.md) | Photoelectric ($Z^4/E^3$, K-edges), Klein–Nishina Compton, Pair Production ($>1.022\text{ MeV}$) |
| **02** | [`02-attenuation-hvl-and-buildup.md`](notes/02-attenuation-hvl-and-buildup.md) | Narrow vs. broad beam, HVL/TVL, ANSI/ANS-6.4.3 Taylor buildup, Broder & Kitazume multi-layer synthesis |
| **03** | [`03-neutron-shielding-and-hydrogenous-layers.md`](notes/03-neutron-shielding-and-hydrogenous-layers.md) | Elastic lethargy gain $\xi$, fast-neutron removal $\Sigma_R$, $^{10}\text{B}(n,\alpha)^7\text{Li}$ capture & 50 cm composite shield |
| **04** | [`04-cherenkov-radiation-and-frank-tamm.md`](notes/04-cherenkov-radiation-and-frank-tamm.md) | Relativistic wavefronts, Mach cone $\cos\theta_c = 1/(n\beta)$, Frank–Tamm (1937) $1/\lambda^2$ optical spectrum |
| **05** | [`05-dosimetry-and-alara-protection.md`](notes/05-dosimetry-and-alara-protection.md) | Absorbed (Gy), Equivalent & Effective Dose (Sv), ICRP-74 / ICRP-103 / GB 18871-2002 limits, Time–Distance–Shielding |
| **06** | [`06-radiation-detection-principles.md`](notes/06-radiation-detection-principles.md) | Gas-filled detectors (Ion/Prop/GM), $\text{NaI(Tl)}$ scintillators, HPGe Fano resolution, Compton edge & escape peaks |
| **07** | [`07-reactor-biological-shielding-and-spent-fuel.md`](notes/07-reactor-biological-shielding-and-spent-fuel.md) | PWR $^{16}\text{N}$ ($6.129\text{ MeV}$) primary biological shielding, spent-fuel dry-cask wall design ($^{137}\text{Cs}/^{60}\text{Co}/n$) & layer-ordering trade-offs |

---

## Repository Structure

```text
radiation-shielding-kit/
├── shielding/                   # Verified Python/NumPy/SciPy radiation physics package
│   ├── nist_xcom.py             # NIST XCOM partial cross-sections (Pb, W, Fe, Concrete, H2O, BPE)
│   ├── attenuation.py           # Taylor/Broder/Kitazume buildup, HVL/TVL & fast-neutron removal
│   ├── cherenkov.py             # Relativistic kinematics, Mach cone & Frank-Tamm spectrum
│   └── dosimetry.py             # ICRP-74 AP conversion, radionuclide lines, ALARA & decay/DF
├── tests/test_shielding.py      # 21 benchmark unit tests
├── scripts/generate_figures.py  # Pure-Python white-paper SVG figure generator
├── assets/figures/              # 5 archival vector SVG figures
├── notes/                       # 7 illustrated Markdown monographs
├── docs/                        # Zero-CDN GitHub Pages interactive web application
│   ├── index.html, styles.css, app.js, data.js, .nojekyll
│   ├── vendor/                  # Offline KaTeX + fonts + Marked
│   └── assets/figures/          # Synced vector SVG figures
├── build.mjs                    # Syncs Python physics tables, monographs & vendors into docs/
├── .github/workflows/ci.yml     # Automated Python, SVG & Web App verification CI
├── CITATION.cff                 # Academic citation metadata
└── LICENSE                      # MIT License (Copyright 2026 Zefeng Zhang)
```

---

## Citation & License

Released under the [MIT License](LICENSE). See [`CITATION.cff`](CITATION.cff) for citation metadata.
Contact: **Zefeng Zhang (`Zephyr-zzf27`)** — `3526575431@qq.com` · Harbin Engineering University.
