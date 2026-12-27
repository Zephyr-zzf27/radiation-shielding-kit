"""Generate publication-grade archival white-paper SVG figures from verified shielding physics.

Zero matplotlib dependency: computes exact curves via `shielding` (NumPy/SciPy) and
emits self-contained vector SVGs in `assets/figures/` styled for Physical Review /
Nuclear Science and Engineering monograph reproduction.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import List, Tuple
import numpy as np

# Ensure repo root is importable when executed as `py -3.10 scripts/generate_figures.py`
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from shielding import (
    ShieldLayer,
    mass_attenuation,
    taylor_buildup,
    composite_shield_profile,
    cherenkov_angle_deg,
    relativistic_beta,
    frank_tamm_spectrum,
    integrated_cherenkov_yield,
)

OUT_DIR = REPO_ROOT / "assets" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Archival Monograph Palette (White Paper, High-Contrast Scientific Ink)
PAPER = "#FFFFFF"
PLOT_BG = "#FCFBF9"
DIAGRAM_BG = "#FAF9F6"
BORDER = "#E2DFD7"
BORDER_STRONG = "#CBC6BA"
GRID = "#ECE9E2"
AXIS = "#1F2937"
INK = "#16181D"
SECONDARY = "#4B5563"
MUTED = "#6B7280"

PRUSSIAN = "#123B5D"
TERRACOTTA = "#9A3412"
PINE = "#1F6E5C"
VIOLET = "#5B4B8A"
CRIMSON = "#B91C1C"
SLATE = "#475569"


def _esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _polyline(pts: List[Tuple[float, float]]) -> str:
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)


def _svg_header(width: int, height: int, title: str, subtitle: str, extra_defs: str = "") -> List[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{_esc(title)}">',
        "  <defs>",
        "    <style>",
        "      text { font-family: 'Inter', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; }",
        "      .serif { font-family: 'Newsreader', 'Source Serif 4', Georgia, 'Times New Roman', serif; }",
        "      .mono { font-family: 'JetBrains Mono', 'Cascadia Code', Consolas, monospace; }",
        "    </style>",
        extra_defs,
        "  </defs>",
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="6" fill="{PAPER}" stroke="{BORDER}" stroke-width="1"/>',
        f'  <text x="34" y="36" fill="{INK}" font-size="18" font-weight="700" class="serif">{_esc(title)}</text>',
        f'  <text x="34" y="56" fill="{SECONDARY}" font-size="11.8">{_esc(subtitle)}</text>',
        f'  <text x="{width - 30}" y="35" fill="{PRUSSIAN}" font-size="10.5" font-weight="600" text-anchor="end" class="mono">radiation-shielding-kit · HEU</text>',
        f'  <line x1="34" y1="68" x2="{width - 30}" y2="68" stroke="{BORDER}" stroke-width="1"/>',
    ]


def generate_01_nist_mass_attenuation() -> Path:
    """Figure 1: Log-log NIST XCOM mu/rho vs photon energy (0.05 - 10 MeV)."""
    W, H = 960, 560
    x0, y0, pw, ph = 92, 92, 650, 385

    e_min, e_max = 0.05, 10.0
    y_min, y_max = 0.015, 15.0

    def sx(e: float) -> float:
        return x0 + pw * (math.log10(e) - math.log10(e_min)) / (math.log10(e_max) - math.log10(e_min))

    def sy(val: float) -> float:
        return y0 + ph * (1.0 - (math.log10(val) - math.log10(y_min)) / (math.log10(y_max) - math.log10(y_min)))

    svg = _svg_header(
        W, H,
        "NIST XCOM Photon Mass Attenuation Coefficients (0.05 – 10.0 MeV)",
        "Log-log total μ/ρ (cm²/g) for Pb, W, Fe, Concrete, and H₂O with Lead interaction dominance regimes",
    )

    # Plot surface
    svg.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="{PAPER}" stroke="{AXIS}" stroke-width="1"/>')

    # Subtle dominance regime shading for Lead
    x_pe_end = sx(0.52)
    x_co_end = sx(4.70)
    svg.append(f'  <rect x="{x0 + 0.5:.2f}" y="{y0 + 0.5:.2f}" width="{x_pe_end - x0 - 0.5:.2f}" height="{ph - 1}" fill="{VIOLET}" fill-opacity="0.045"/>')
    svg.append(f'  <rect x="{x_pe_end:.2f}" y="{y0 + 0.5:.2f}" width="{x_co_end - x_pe_end:.2f}" height="{ph - 1}" fill="{PRUSSIAN}" fill-opacity="0.035"/>')
    svg.append(f'  <rect x="{x_co_end:.2f}" y="{y0 + 0.5:.2f}" width="{x0 + pw - x_co_end - 0.5:.2f}" height="{ph - 1}" fill="{TERRACOTTA}" fill-opacity="0.045"/>')

    # Regime headers inside top of plot
    svg.append(f'  <text x="{(x0 + x_pe_end)/2:.1f}" y="{y0 + 20}" fill="{VIOLET}" font-size="10.4" font-weight="700" text-anchor="middle">PHOTOELECTRIC (Pb: Z⁴/E³)</text>')
    svg.append(f'  <text x="{(x_pe_end + x_co_end)/2:.1f}" y="{y0 + 20}" fill="{PRUSSIAN}" font-size="10.4" font-weight="700" text-anchor="middle">COMPTON SCATTERING</text>')
    svg.append(f'  <text x="{(x_co_end + x0 + pw)/2:.1f}" y="{y0 + 20}" fill="{TERRACOTTA}" font-size="10.4" font-weight="700" text-anchor="middle">PAIR (&gt;1.022 MeV)</text>')

    # Vertical dashed line at pair threshold 1.022 MeV
    x_pair = sx(1.022)
    svg.append(f'  <line x1="{x_pair:.2f}" y1="{y0 + 28}" x2="{x_pair:.2f}" y2="{y0 + ph}" stroke="{TERRACOTTA}" stroke-opacity="0.55" stroke-dasharray="4 3" stroke-width="1"/>')
    svg.append(f'  <text x="{x_pair + 6:.1f}" y="{y0 + ph - 10}" fill="{TERRACOTTA}" font-size="10.2" font-weight="600" class="mono">2mₑc² = 1.022 MeV</text>')

    # Gridlines X (log ticks)
    for tick in [0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0]:
        tx = sx(tick)
        svg.append(f'  <line x1="{tx:.2f}" y1="{y0}" x2="{tx:.2f}" y2="{y0 + ph}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{tx:.2f}" y1="{y0 + ph}" x2="{tx:.2f}" y2="{y0 + ph + 5}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{tx:.2f}" y="{y0 + ph + 20}" fill="{SECONDARY}" font-size="11" text-anchor="middle" class="mono">{tick:g}</text>')

    # Gridlines Y (log ticks)
    for tick in [0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0]:
        ty = sy(tick)
        svg.append(f'  <line x1="{x0}" y1="{ty:.2f}" x2="{x0 + pw}" y2="{ty:.2f}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{x0 - 5}" y1="{ty:.2f}" x2="{x0}" y2="{ty:.2f}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{x0 - 10}" y="{ty + 4:.2f}" fill="{SECONDARY}" font-size="11" text-anchor="end" class="mono">{tick:g}</text>')

    # Re-stroke plot frame crisply above gridlines
    svg.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="none" stroke="{AXIS}" stroke-width="1.1"/>')

    # Axis titles
    svg.append(f'  <text x="{x0 + pw/2:.1f}" y="{y0 + ph + 48}" fill="{INK}" font-size="12.5" font-weight="600" text-anchor="middle">Photon Energy E (MeV)</text>')
    svg.append(f'  <text x="26" y="{y0 + ph/2:.1f}" fill="{INK}" font-size="12.5" font-weight="600" text-anchor="middle" transform="rotate(-90 26 {y0 + ph/2:.1f})">Mass Attenuation Coefficient μ/ρ (cm²/g)</text>')

    # Dense energy grid preserving K-edge discontinuities
    e_grid = np.unique(
        np.concatenate(
            [
                np.geomspace(0.05, 0.06951, 25),
                np.array([0.06952, 0.06954]),
                np.geomspace(0.0696, 0.08799, 25),
                np.array([0.08800, 0.08802]),
                np.geomspace(0.0881, 10.0, 220),
            ]
        )
    )

    series = [
        ("lead", "Lead (Pb, Z=82, ρ=11.34)", TERRACOTTA, 2.5, ""),
        ("tungsten", "Tungsten (W, Z=74, ρ=19.25)", VIOLET, 2.1, ""),
        ("steel", "Steel / Iron (Fe, Z=26, ρ=7.87)", SLATE, 2.1, "6 3"),
        ("concrete", "Concrete (ρ=2.30)", PINE, 2.1, "8 3 2 3"),
        ("water", "Water (H₂O, ρ=1.00)", PRUSSIAN, 2.3, ""),
    ]

    for key, label, color, sw, dash in series:
        vals = mass_attenuation(key, e_grid, components=False)
        pts = [(sx(float(e)), sy(float(v))) for e, v in zip(e_grid, vals) if y_min <= v <= y_max]
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        svg.append(f'  <polyline fill="none" stroke="{color}" stroke-width="{sw}"{dash_attr} points="{_polyline(pts)}"/>')

    # Annotate Lead K-edge (88 keV) and Pb minimum (~3.8 MeV)
    xk = sx(0.08801)
    yk = sy(float(mass_attenuation("lead", 0.08802)))
    svg.append(f'  <circle cx="{xk:.2f}" cy="{yk:.2f}" r="3.8" fill="{PAPER}" stroke="{TERRACOTTA}" stroke-width="2"/>')
    svg.append(f'  <line x1="{xk + 5:.1f}" y1="{yk:.1f}" x2="{xk + 44:.1f}" y2="{yk - 16:.1f}" stroke="{TERRACOTTA}" stroke-width="1.1"/>')
    svg.append(f'  <text x="{xk + 48:.1f}" y="{yk - 13:.1f}" fill="{INK}" font-size="10.5" font-weight="600" class="mono">Pb K-edge (88.0 keV)</text>')

    xm = sx(3.8)
    ym = sy(float(mass_attenuation("lead", 3.8)))
    svg.append(f'  <circle cx="{xm:.2f}" cy="{ym:.2f}" r="3.8" fill="{PAPER}" stroke="{TERRACOTTA}" stroke-width="2"/>')
    svg.append(f'  <line x1="{xm:.1f}" y1="{ym - 5:.1f}" x2="{xm - 16:.1f}" y2="{ym - 44:.1f}" stroke="{TERRACOTTA}" stroke-width="1.1"/>')
    svg.append(f'  <text x="{xm - 20:.1f}" y="{ym - 48:.1f}" fill="{INK}" font-size="10.5" font-weight="600" text-anchor="middle" class="mono">Pb min (~3.8 MeV)</text>')

    # Right-side legend box
    lx, ly = 758, 92
    svg.append(f'  <rect x="{lx}" y="{ly}" width="180" height="240" rx="4" fill="{PLOT_BG}" stroke="{BORDER_STRONG}" stroke-width="1"/>')
    svg.append(f'  <text x="{lx + 14}" y="{ly + 24}" fill="{INK}" font-size="11" font-weight="700" letter-spacing="0.5">SHIELDING MEDIA</text>')
    svg.append(f'  <line x1="{lx + 14}" y1="{ly + 32}" x2="{lx + 166}" y2="{ly + 32}" stroke="{BORDER}" stroke-width="1"/>')
    for idx, (key, label, color, sw, dash) in enumerate(series):
        yy = ly + 52 + idx * 36
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        svg.append(f'  <line x1="{lx + 14}" y1="{yy}" x2="{lx + 40}" y2="{yy}" stroke="{color}" stroke-width="2.4"{dash_attr}/>')
        short = label.split(" (")[0]
        sub = "(" + label.split(" (")[1]
        svg.append(f'  <text x="{lx + 48}" y="{yy + 3}" fill="{INK}" font-size="11.2" font-weight="600">{_esc(short)}</text>')
        svg.append(f'  <text x="{lx + 48}" y="{yy + 16}" fill="{MUTED}" font-size="9.5" class="mono">{_esc(sub)}</text>')

    # Benchmark reference table under legend
    by = ly + 254
    svg.append(f'  <rect x="{lx}" y="{by}" width="180" height="131" rx="4" fill="{PLOT_BG}" stroke="{BORDER_STRONG}" stroke-width="1"/>')
    svg.append(f'  <text x="{lx + 14}" y="{by + 22}" fill="{PRUSSIAN}" font-size="10.8" font-weight="700" letter-spacing="0.4">HVL BENCHMARKS</text>')
    svg.append(f'  <line x1="{lx + 14}" y1="{by + 30}" x2="{lx + 166}" y2="{by + 30}" stroke="{BORDER}" stroke-width="1"/>')
    svg.append(f'  <text x="{lx + 14}" y="{by + 50}" fill="{SECONDARY}" font-size="10.2" class="mono">Pb  (¹³⁷Cs): 0.58 cm</text>')
    svg.append(f'  <text x="{lx + 14}" y="{by + 71}" fill="{SECONDARY}" font-size="10.2" class="mono">Pb  (⁶⁰Co) : 1.06 cm</text>')
    svg.append(f'  <text x="{lx + 14}" y="{by + 92}" fill="{SECONDARY}" font-size="10.2" class="mono">W   (¹³⁷Cs): 0.39 cm</text>')
    svg.append(f'  <text x="{lx + 14}" y="{by + 113}" fill="{SECONDARY}" font-size="10.2" class="mono">H₂O (1 MeV): 9.80 cm</text>')

    svg.append("</svg>")
    out = OUT_DIR / "01-nist-mass-attenuation.svg"
    out.write_text("\n".join(svg), encoding="utf-8")
    return out


def generate_02_buildup_vs_uncollided() -> Path:
    """Figure 2: Narrow-beam vs Broad-beam transmission + Taylor Buildup Factor at 1.0 MeV."""
    W, H = 960, 520
    svg = _svg_header(
        W, H,
        "Narrow-Beam vs. Broad-Beam Photon Transmission & Taylor Buildup (E = 1.0 MeV)",
        "Uncollided Beer–Lambert exp(−μx) compared with ANSI/ANS-6.4.3 Taylor broad-beam B(μx)·exp(−μx)",
    )

    # Panel A (left): Transmission vs mfp (0 to 12)
    ax0, ay0, apw, aph = 82, 102, 400, 336
    svg.append(f'  <rect x="{ax0}" y="{ay0}" width="{apw}" height="{aph}" fill="{PAPER}" stroke="{AXIS}" stroke-width="1"/>')
    svg.append(f'  <text x="{ax0}" y="{ay0 - 10}" fill="{INK}" font-size="12.2" font-weight="700">A. Transmission I / I₀ (Log Scale)</text>')

    mfp_max = 12.0
    t_min, t_max = 1e-5, 1.5

    def sx_a(m: float) -> float:
        return ax0 + apw * (m / mfp_max)

    def sy_a(t: float) -> float:
        return ay0 + aph * (1.0 - (math.log10(t) - math.log10(t_min)) / (math.log10(t_max) - math.log10(t_min)))

    for m in range(0, 13, 2):
        tx = sx_a(m)
        svg.append(f'  <line x1="{tx:.2f}" y1="{ay0}" x2="{tx:.2f}" y2="{ay0 + aph}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{tx:.2f}" y1="{ay0 + aph}" x2="{tx:.2f}" y2="{ay0 + aph + 5}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{tx:.2f}" y="{ay0 + aph + 19}" fill="{SECONDARY}" font-size="10.8" text-anchor="middle" class="mono">{m}</text>')

    for exp_i in [-5, -4, -3, -2, -1, 0]:
        val = 10.0 ** exp_i
        ty = sy_a(val)
        svg.append(f'  <line x1="{ax0}" y1="{ty:.2f}" x2="{ax0 + apw}" y2="{ty:.2f}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{ax0 - 5}" y1="{ty:.2f}" x2="{ax0}" y2="{ty:.2f}" stroke="{AXIS}" stroke-width="1"/>')
        lbl = "1" if exp_i == 0 else f"10^{exp_i}"
        svg.append(f'  <text x="{ax0 - 8}" y="{ty + 4:.2f}" fill="{SECONDARY}" font-size="10.5" text-anchor="end" class="mono">{lbl}</text>')

    svg.append(f'  <rect x="{ax0}" y="{ay0}" width="{apw}" height="{aph}" fill="none" stroke="{AXIS}" stroke-width="1.1"/>')
    svg.append(f'  <text x="{ax0 + apw/2:.1f}" y="{ay0 + aph + 44}" fill="{INK}" font-size="12" font-weight="600" text-anchor="middle">Optical Thickness μx (Mean Free Paths)</text>')
    svg.append(f'  <text x="24" y="{ay0 + aph/2:.1f}" fill="{INK}" font-size="12" font-weight="600" text-anchor="middle" transform="rotate(-90 24 {ay0 + aph/2:.1f})">Transmission Factor I / I₀</text>')

    mfps = np.linspace(0.0, mfp_max, 121)
    unc_pts = [(sx_a(float(m)), sy_a(float(math.exp(-m)))) for m in mfps if math.exp(-m) >= t_min]
    svg.append(f'  <polyline fill="none" stroke="{SLATE}" stroke-width="1.9" stroke-dasharray="6 4" points="{_polyline(unc_pts)}"/>')

    mats = [
        ("water", "Water (H₂O)", PRUSSIAN),
        ("concrete", "Concrete", PINE),
        ("steel", "Steel (Fe)", VIOLET),
        ("lead", "Lead (Pb)", TERRACOTTA),
    ]
    for key, label, color in mats:
        pts = []
        for m in mfps:
            val = taylor_buildup(key, 1.0, float(m)) * math.exp(-float(m))
            if t_min <= val <= t_max:
                pts.append((sx_a(float(m)), sy_a(val)))
        svg.append(f'  <polyline fill="none" stroke="{color}" stroke-width="2.3" points="{_polyline(pts)}"/>')

    # Annotation bracket at 10 mfp showing Water buildup multiplier
    x10 = sx_a(10.0)
    y10_unc = sy_a(math.exp(-10.0))
    b10_w = taylor_buildup("water", 1.0, 10.0)
    y10_w = sy_a(b10_w * math.exp(-10.0))
    svg.append(f'  <line x1="{x10:.1f}" y1="{y10_unc:.1f}" x2="{x10:.1f}" y2="{y10_w:.1f}" stroke="{TERRACOTTA}" stroke-width="1.8"/>')
    svg.append(f'  <circle cx="{x10:.1f}" cy="{y10_w:.1f}" r="3.4" fill="{PAPER}" stroke="{PRUSSIAN}" stroke-width="1.8"/>')
    svg.append(f'  <circle cx="{x10:.1f}" cy="{y10_unc:.1f}" r="3.4" fill="{PAPER}" stroke="{SLATE}" stroke-width="1.8"/>')
    svg.append(f'  <rect x="{x10 - 118:.1f}" y="{(y10_unc + y10_w)/2 - 13:.1f}" width="110" height="24" rx="3" fill="{PAPER}" stroke="{TERRACOTTA}" stroke-width="1"/>')
    svg.append(f'  <text x="{x10 - 63:.1f}" y="{(y10_unc + y10_w)/2 + 3:.1f}" fill="{TERRACOTTA}" font-size="10.4" font-weight="700" text-anchor="middle" class="mono">×{b10_w:.1f} buildup</text>')

    # Panel B (right): Exposure Buildup Factor B(mu*x) linear scale
    bx0, by0, bpw, bph = 542, 102, 386, 336
    svg.append(f'  <rect x="{bx0}" y="{by0}" width="{bpw}" height="{bph}" fill="{PAPER}" stroke="{AXIS}" stroke-width="1"/>')
    svg.append(f'  <text x="{bx0}" y="{by0 - 10}" fill="{INK}" font-size="12.2" font-weight="700">B. Taylor Buildup Factor B(1.0 MeV, μx)</text>')

    b_max = 35.0

    def sx_b(m: float) -> float:
        return bx0 + bpw * (m / mfp_max)

    def sy_b(b: float) -> float:
        return by0 + bph * (1.0 - b / b_max)

    for m in range(0, 13, 2):
        tx = sx_b(m)
        svg.append(f'  <line x1="{tx:.2f}" y1="{by0}" x2="{tx:.2f}" y2="{by0 + bph}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{tx:.2f}" y1="{by0 + bph}" x2="{tx:.2f}" y2="{by0 + bph + 5}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{tx:.2f}" y="{by0 + bph + 19}" fill="{SECONDARY}" font-size="10.8" text-anchor="middle" class="mono">{m}</text>')

    for bv in range(0, 36, 5):
        ty = sy_b(bv)
        svg.append(f'  <line x1="{bx0}" y1="{ty:.2f}" x2="{bx0 + bpw}" y2="{ty:.2f}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{bx0 - 5}" y1="{ty:.2f}" x2="{bx0}" y2="{ty:.2f}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{bx0 - 8}" y="{ty + 4:.2f}" fill="{SECONDARY}" font-size="10.5" text-anchor="end" class="mono">{bv}</text>')

    svg.append(f'  <rect x="{bx0}" y="{by0}" width="{bpw}" height="{bph}" fill="none" stroke="{AXIS}" stroke-width="1.1"/>')
    svg.append(f'  <text x="{bx0 + bpw/2:.1f}" y="{by0 + bph + 44}" fill="{INK}" font-size="12" font-weight="600" text-anchor="middle">Optical Thickness μx (Mean Free Paths)</text>')
    svg.append(f'  <text x="{bx0 - 40}" y="{by0 + bph/2:.1f}" fill="{INK}" font-size="12" font-weight="600" text-anchor="middle" transform="rotate(-90 {bx0 - 40} {by0 + bph/2:.1f})">Buildup Factor B(μx)</text>')

    for key, label, color in mats:
        pts = [(sx_b(float(m)), sy_b(min(b_max, taylor_buildup(key, 1.0, float(m))))) for m in mfps]
        svg.append(f'  <polyline fill="none" stroke="{color}" stroke-width="2.4" points="{_polyline(pts)}"/>')
        b_end = taylor_buildup(key, 1.0, 12.0)
        y_end = sy_b(min(b_max - 1.2, b_end))
        svg.append(f'  <text x="{bx0 + bpw - 8}" y="{y_end - 5:.1f}" fill="{color}" font-size="10.5" font-weight="700" text-anchor="end">{_esc(label)}: {b_end:.1f}</text>')

    # Shared Legend Bar at bottom
    ly = 490
    items = [
        ("Uncollided exp(−μx)", SLATE, "6 4"),
        ("Water (H₂O)", PRUSSIAN, ""),
        ("Concrete", PINE, ""),
        ("Steel (Fe)", VIOLET, ""),
        ("Lead (Pb)", TERRACOTTA, ""),
    ]
    cx = 86
    for lbl, col, dash in items:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        svg.append(f'  <line x1="{cx}" y1="{ly}" x2="{cx + 26}" y2="{ly}" stroke="{col}" stroke-width="2.4"{da}/>')
        svg.append(f'  <text x="{cx + 34}" y="{ly + 4}" fill="{INK}" font-size="11.2">{_esc(lbl)}</text>')
        cx += 174 if "Uncollided" in lbl else 142

    svg.append("</svg>")
    out = OUT_DIR / "02-buildup-vs-uncollided.svg"
    out.write_text("\n".join(svg), encoding="utf-8")
    return out


def generate_03_cherenkov_cone_and_spectrum() -> Path:
    """Figure 3: Cherenkov Huygens Mach Cone Geometry + Frank-Tamm 1/lambda^2 Visible Spectrum."""
    W, H = 960, 540
    extra_defs = """    <linearGradient id="visibleSpecBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#5B21B6"/>
      <stop offset="16%" stop-color="#1D4ED8"/>
      <stop offset="34%" stop-color="#0284C7"/>
      <stop offset="50%" stop-color="#15803D"/>
      <stop offset="67%" stop-color="#CA8A04"/>
      <stop offset="82%" stop-color="#C2410C"/>
      <stop offset="100%" stop-color="#B91C1C"/>
    </linearGradient>
    <linearGradient id="visibleSpecFill" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#5B21B6" stop-opacity="0.22"/>
      <stop offset="16%" stop-color="#1D4ED8" stop-opacity="0.20"/>
      <stop offset="34%" stop-color="#0284C7" stop-opacity="0.16"/>
      <stop offset="50%" stop-color="#15803D" stop-opacity="0.14"/>
      <stop offset="67%" stop-color="#CA8A04" stop-opacity="0.13"/>
      <stop offset="82%" stop-color="#C2410C" stop-opacity="0.13"/>
      <stop offset="100%" stop-color="#B91C1C" stop-opacity="0.13"/>
    </linearGradient>
    <marker id="arrowInk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#16181D"/>
    </marker>"""

    svg = _svg_header(
        W, H,
        "Relativistic Cherenkov Shockwave Cone & Frank–Tamm Visible Spectrum",
        "Superluminal electron (v > c/n) in light water (n = 1.333, E_th = 0.262 MeV): Huygens wavefront geometry & 1/λ² spectral yield",
        extra_defs=extra_defs,
    )

    # Panel A (left): Huygens Wavelets & Cherenkov Cone on clean archival diagram plate
    ax0, ay0, apw, aph = 34, 98, 416, 404
    svg.append(f'  <text x="{ax0}" y="{ay0 - 9}" fill="{INK}" font-size="12.2" font-weight="700">A. Huygens Wavefront Mach Cone (H₂O, n = 1.333)</text>')
    svg.append(f'  <rect x="{ax0}" y="{ay0}" width="{apw}" height="{aph}" rx="4" fill="{DIAGRAM_BG}" stroke="{BORDER_STRONG}" stroke-width="1"/>')

    ek_demo = 1.5
    n_w = 1.333
    beta = float(relativistic_beta(ek_demo))
    theta_deg = cherenkov_angle_deg(ek_demo, n_w)
    theta_rad = math.radians(theta_deg)
    sin_alpha = 1.0 / (n_w * beta)
    alpha = math.asin(sin_alpha)

    cy = ay0 + 188
    ex_tip = ax0 + 362
    track_start = ax0 + 52
    track_len = ex_tip - track_start

    # Restrained translucent cone interior
    cone_x = track_start
    cone_dy = track_len * math.tan(alpha)
    svg.append(
        f'  <polygon points="{ex_tip:.1f},{cy:.1f} {cone_x:.1f},{cy - cone_dy:.1f} {cone_x:.1f},{cy + cone_dy:.1f}" '
        f'fill="{PRUSSIAN}" fill-opacity="0.065"/>'
    )

    # Concentric Huygens spherical wavelets
    n_waves = 7
    for i in range(1, n_waves + 1):
        frac = i / (n_waves + 0.3)
        wx = ex_tip - frac * track_len
        r = (ex_tip - wx) * sin_alpha
        op = 0.24 + 0.44 * (1.0 - frac)
        svg.append(f'  <circle cx="{wx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{PRUSSIAN}" stroke-opacity="{op:.2f}" stroke-width="1.2"/>')
        svg.append(f'  <circle cx="{wx:.1f}" cy="{cy:.1f}" r="2.0" fill="{PRUSSIAN}" fill-opacity="0.55"/>')

    # Crisp tangent wavefront edges (Mach cone)
    svg.append(f'  <line x1="{ex_tip:.1f}" y1="{cy:.1f}" x2="{cone_x:.1f}" y2="{cy - cone_dy:.1f}" stroke="{PRUSSIAN}" stroke-width="2.4"/>')
    svg.append(f'  <line x1="{ex_tip:.1f}" y1="{cy:.1f}" x2="{cone_x:.1f}" y2="{cy + cone_dy:.1f}" stroke="{PRUSSIAN}" stroke-width="2.4"/>')

    # Electron trajectory axis
    svg.append(f'  <line x1="{track_start - 14}" y1="{cy:.1f}" x2="{ex_tip:.1f}" y2="{cy:.1f}" stroke="{TERRACOTTA}" stroke-width="1.8" stroke-dasharray="5 3"/>')
    svg.append(f'  <circle cx="{ex_tip:.1f}" cy="{cy:.1f}" r="5.0" fill="{TERRACOTTA}" stroke="{PAPER}" stroke-width="1.6"/>')
    svg.append(f'  <text x="{ex_tip - 4:.1f}" y="{cy - 16:.1f}" fill="{TERRACOTTA}" font-size="11" font-weight="700" text-anchor="end" class="mono">e⁻ (β={beta:.3f})</text>')

    # Wave normal vector k at angle theta_c from velocity axis
    kx0 = ex_tip - 0.56 * track_len
    ky0 = cy
    klen = 108.0
    kx1 = kx0 + klen * math.cos(theta_rad)
    ky1 = ky0 - klen * math.sin(theta_rad)
    svg.append(f'  <line x1="{kx0:.1f}" y1="{ky0:.1f}" x2="{kx1:.1f}" y2="{ky1:.1f}" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrowInk)"/>')
    svg.append(f'  <text x="{kx1 + 7:.1f}" y="{ky1 + 4:.1f}" fill="{INK}" font-size="10.8" font-weight="700" class="mono">k (wave normal)</text>')

    # Angle arc for theta_c
    arc_r = 44.0
    ax_end = kx0 + arc_r * math.cos(theta_rad)
    ay_end = ky0 - arc_r * math.sin(theta_rad)
    svg.append(f'  <path d="M {kx0 + arc_r:.1f},{ky0:.1f} A {arc_r:.1f},{arc_r:.1f} 0 0,0 {ax_end:.1f},{ay_end:.1f}" fill="none" stroke="{TERRACOTTA}" stroke-width="1.6"/>')
    svg.append(f'  <text x="{kx0 + 50:.1f}" y="{ky0 - 14:.1f}" fill="{TERRACOTTA}" font-size="11" font-weight="700" class="mono">θc = {theta_deg:.1f}°</text>')

    # Physics summary box inside Panel A
    svg.append(f'  <rect x="{ax0 + 14}" y="{ay0 + aph - 70}" width="{apw - 28}" height="56" rx="4" fill="{PAPER}" stroke="{BORDER}" stroke-width="1"/>')
    svg.append(f'  <text x="{ax0 + 26}" y="{ay0 + aph - 48}" fill="{PRUSSIAN}" font-size="10.8" font-weight="700" class="mono">cos(θc) = 1 / (n·β)   |   E_th = 0.262 MeV</text>')
    svg.append(f'  <text x="{ax0 + 26}" y="{ay0 + aph - 29}" fill="{SECONDARY}" font-size="10.4">E_k = 1.5 MeV: v = 0.967c &gt; c/n = 0.750c → θc = {theta_deg:.2f}° (asymptote 41.4°)</text>')

    # Panel B (right): Frank-Tamm Visible Spectrum (380 - 700 nm)
    bx0, by0, bpw, bph = 516, 108, 408, 334
    svg.append(f'  <rect x="{bx0}" y="{by0}" width="{bpw}" height="{bph}" fill="{PAPER}" stroke="{AXIS}" stroke-width="1"/>')
    svg.append(f'  <text x="{bx0}" y="{by0 - 12}" fill="{INK}" font-size="12.2" font-weight="700">B. Frank–Tamm Visible Yield d²N/(dx dλ) ∝ 1/λ²</text>')

    l_min, l_max = 380.0, 700.0
    lams = np.linspace(l_min, l_max, 161)
    spec_5 = frank_tamm_spectrum(lams, 5.0, n_w)["photons_per_cm_nm"]
    spec_15 = frank_tamm_spectrum(lams, 1.5, n_w)["photons_per_cm_nm"]
    spec_05 = frank_tamm_spectrum(lams, 0.5, n_w)["photons_per_cm_nm"]
    y_max = float(np.max(spec_5)) * 1.15

    def sx_b(lam: float) -> float:
        return bx0 + bpw * (lam - l_min) / (l_max - l_min)

    def sy_b(val: float) -> float:
        return by0 + bph * (1.0 - val / y_max)

    # Gridlines
    for lv in [400, 450, 500, 550, 600, 650, 700]:
        tx = sx_b(lv)
        svg.append(f'  <line x1="{tx:.2f}" y1="{by0}" x2="{tx:.2f}" y2="{by0 + bph}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{tx:.2f}" y1="{by0 + bph}" x2="{tx:.2f}" y2="{by0 + bph + 5}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{tx:.2f}" y="{by0 + bph + 27}" fill="{SECONDARY}" font-size="10.5" text-anchor="middle" class="mono">{lv}</text>')

    for yv in np.linspace(0.0, 1.4, 8):
        if yv <= y_max:
            ty = sy_b(float(yv))
            svg.append(f'  <line x1="{bx0}" y1="{ty:.2f}" x2="{bx0 + bpw}" y2="{ty:.2f}" stroke="{GRID}" stroke-width="1"/>')
            svg.append(f'  <line x1="{bx0 - 5}" y1="{ty:.2f}" x2="{bx0}" y2="{ty:.2f}" stroke="{AXIS}" stroke-width="1"/>')
            svg.append(f'  <text x="{bx0 - 9}" y="{ty + 4:.2f}" fill="{SECONDARY}" font-size="10.5" text-anchor="end" class="mono">{yv:.1f}</text>')

    # Subtle visible spectrum area fill under 1.5 MeV curve
    pts_15 = [(sx_b(float(l)), sy_b(float(v))) for l, v in zip(lams, spec_15)]
    poly_15 = pts_15 + [(sx_b(l_max), by0 + bph), (sx_b(l_min), by0 + bph)]
    svg.append(f'  <polygon points="{_polyline(poly_15)}" fill="url(#visibleSpecFill)"/>')

    # Reference optical wavelength strip directly below x-axis
    svg.append(f'  <rect x="{bx0}" y="{by0 + bph + 3}" width="{bpw}" height="7" rx="1.5" fill="url(#visibleSpecBar)" fill-opacity="0.82"/>')

    # Curves for 5.0, 1.5, 0.5 MeV
    pts_5 = [(sx_b(float(l)), sy_b(float(v))) for l, v in zip(lams, spec_5)]
    pts_05 = [(sx_b(float(l)), sy_b(float(v))) for l, v in zip(lams, spec_05)]
    svg.append(f'  <polyline fill="none" stroke="{PRUSSIAN}" stroke-width="2.2" stroke-dasharray="5 3" points="{_polyline(pts_5)}"/>')
    svg.append(f'  <polyline fill="none" stroke="{INK}" stroke-width="2.5" points="{_polyline(pts_15)}"/>')
    svg.append(f'  <polyline fill="none" stroke="{TERRACOTTA}" stroke-width="2.1" points="{_polyline(pts_05)}"/>')

    # Re-stroke plot border cleanly
    svg.append(f'  <rect x="{bx0}" y="{by0}" width="{bpw}" height="{bph}" fill="none" stroke="{AXIS}" stroke-width="1.1"/>')

    # Legend box
    y5 = integrated_cherenkov_yield(5.0, n_w)["photons_per_cm"]
    y15 = integrated_cherenkov_yield(1.5, n_w)["photons_per_cm"]
    y05 = integrated_cherenkov_yield(0.5, n_w)["photons_per_cm"]

    svg.append(f'  <rect x="{bx0 + 162}" y="{by0 + 16}" width="232" height="90" rx="4" fill="{PAPER}" fill-opacity="0.96" stroke="{BORDER_STRONG}" stroke-width="1"/>')
    svg.append(f'  <line x1="{bx0 + 174}" y1="{by0 + 36}" x2="{bx0 + 202}" y2="{by0 + 36}" stroke="{PRUSSIAN}" stroke-width="2.2" stroke-dasharray="5 3"/>')
    svg.append(f'  <text x="{bx0 + 210}" y="{by0 + 40}" fill="{INK}" font-size="10.5" class="mono">5.0 MeV ({y5:.0f} ph/cm)</text>')
    svg.append(f'  <line x1="{bx0 + 174}" y1="{by0 + 61}" x2="{bx0 + 202}" y2="{by0 + 61}" stroke="{INK}" stroke-width="2.5"/>')
    svg.append(f'  <text x="{bx0 + 210}" y="{by0 + 65}" fill="{INK}" font-size="10.5" class="mono">1.5 MeV ({y15:.0f} ph/cm)</text>')
    svg.append(f'  <line x1="{bx0 + 174}" y1="{by0 + 86}" x2="{bx0 + 202}" y2="{by0 + 86}" stroke="{TERRACOTTA}" stroke-width="2.1"/>')
    svg.append(f'  <text x="{bx0 + 210}" y="{by0 + 90}" fill="{INK}" font-size="10.5" class="mono">0.5 MeV ({y05:.0f} ph/cm)</text>')

    svg.append(f'  <text x="{bx0 + bpw/2:.1f}" y="{by0 + bph + 52}" fill="{INK}" font-size="12" font-weight="600" text-anchor="middle">Optical Wavelength λ (nm)</text>')
    svg.append(f'  <text x="{bx0 - 44}" y="{by0 + bph/2:.1f}" fill="{INK}" font-size="12" font-weight="600" text-anchor="middle" transform="rotate(-90 {bx0 - 44} {by0 + bph/2:.1f})">Photon Yield d²N/(dx dλ) [ph / (cm·nm)]</text>')

    svg.append("</svg>")
    out = OUT_DIR / "03-cherenkov-cone-and-spectrum.svg"
    out.write_text("\n".join(svg), encoding="utf-8")
    return out


def generate_04_composite_shield_profile() -> Path:
    """Figure 4: Multi-layer 50 cm composite reactor shield attenuation profile."""
    W, H = 960, 540
    layers = [
        ShieldLayer("water", 20.0),
        ShieldLayer("steel", 10.0),
        ShieldLayer("lead", 5.0),
        ShieldLayer("borated_pe", 15.0),
    ]
    prof = composite_shield_profile(layers, energy_mev=1.25, points_per_layer=35)
    depths = prof["depth_cm"]
    g_unc = prof["gamma_uncollided"]
    g_brd = prof["gamma_broad"]
    n_fst = prof["neutron_fast"]

    svg = _svg_header(
        W, H,
        "Composite 50 cm Multi-Layer Reactor Shield Attenuation Profile",
        "Water (20 cm) + Steel (10 cm) + Lead (5 cm) + Borated PE (15 cm) against ⁶⁰Co (1.25 MeV) γ & Fast Neutrons",
    )

    x0, y0, pw, ph = 92, 98, 824, 344
    d_max = 50.0
    t_min, t_max = 1e-6, 1.5

    def sx(d: float) -> float:
        return x0 + pw * (d / d_max)

    def sy(t: float) -> float:
        t_c = max(t_min, min(t_max, t))
        return y0 + ph * (1.0 - (math.log10(t_c) - math.log10(t_min)) / (math.log10(t_max) - math.log10(t_min)))

    svg.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="{PAPER}" stroke="{AXIS}" stroke-width="1"/>')

    # Subtle architectural material bands
    zones = [
        (0.0, 20.0, "WATER (20 cm)", "Fast n moderation", PRUSSIAN, 0.055),
        (20.0, 30.0, "STEEL (10 cm)", "Thermal & inelastic n", VIOLET, 0.055),
        (30.0, 35.0, "Pb (5 cm)", "Core γ", TERRACOTTA, 0.075),
        (35.0, 50.0, "BORATED PE (15 cm)", "Thermal n capture (¹⁰B)", PINE, 0.055),
    ]
    for d0, d1, title, role, col, op in zones:
        zx0, zx1 = sx(d0), sx(d1)
        svg.append(f'  <rect x="{zx0:.2f}" y="{y0}" width="{zx1 - zx0:.2f}" height="{ph}" fill="{col}" fill-opacity="{op}"/>')
        if d0 > 0:
            svg.append(f'  <line x1="{zx0:.2f}" y1="{y0}" x2="{zx0:.2f}" y2="{y0 + ph}" stroke="{col}" stroke-opacity="0.45" stroke-dasharray="4 3" stroke-width="1.1"/>')
        cx = (zx0 + zx1) / 2.0
        svg.append(f'  <text x="{cx:.1f}" y="{y0 + 20}" fill="{col}" font-size="10.8" font-weight="700" text-anchor="middle">{_esc(title)}</text>')
        svg.append(f'  <text x="{cx:.1f}" y="{y0 + 34}" fill="{SECONDARY}" font-size="9.5" text-anchor="middle">{_esc(role)}</text>')

    # Horizontal log grid
    for exp_i in range(-6, 1):
        val = 10.0 ** exp_i
        ty = sy(val)
        svg.append(f'  <line x1="{x0}" y1="{ty:.2f}" x2="{x0 + pw}" y2="{ty:.2f}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{x0 - 5}" y1="{ty:.2f}" x2="{x0}" y2="{ty:.2f}" stroke="{AXIS}" stroke-width="1"/>')
        lbl = "1" if exp_i == 0 else f"10^{exp_i}"
        svg.append(f'  <text x="{x0 - 10}" y="{ty + 4:.2f}" fill="{SECONDARY}" font-size="10.8" text-anchor="end" class="mono">{lbl}</text>')

    # Depth ticks
    for dv in range(0, 55, 5):
        tx = sx(dv)
        svg.append(f'  <line x1="{tx:.2f}" y1="{y0 + ph}" x2="{tx:.2f}" y2="{y0 + ph + 5}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{tx:.2f}" y="{y0 + ph + 20}" fill="{SECONDARY}" font-size="10.8" text-anchor="middle" class="mono">{dv}</text>')

    svg.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="none" stroke="{AXIS}" stroke-width="1.1"/>')
    svg.append(f'  <text x="{x0 + pw/2:.1f}" y="{y0 + ph + 44}" fill="{INK}" font-size="12.2" font-weight="600" text-anchor="middle">Cumulative Shield Depth x (cm)</text>')
    svg.append(f'  <text x="26" y="{y0 + ph/2:.1f}" fill="{INK}" font-size="12.2" font-weight="600" text-anchor="middle" transform="rotate(-90 26 {y0 + ph/2:.1f})">Relative Dose / Flux Transmission</text>')

    # Curves
    pts_g_unc = [(sx(float(d)), sy(float(v))) for d, v in zip(depths, g_unc)]
    pts_g_brd = [(sx(float(d)), sy(float(v))) for d, v in zip(depths, g_brd)]
    pts_n_fst = [(sx(float(d)), sy(float(v))) for d, v in zip(depths, n_fst)]

    svg.append(f'  <polyline fill="none" stroke="{SLATE}" stroke-width="1.9" stroke-dasharray="6 4" points="{_polyline(pts_g_unc)}"/>')
    svg.append(f'  <polyline fill="none" stroke="{TERRACOTTA}" stroke-width="2.6" points="{_polyline(pts_g_brd)}"/>')
    svg.append(f'  <polyline fill="none" stroke="{PRUSSIAN}" stroke-width="2.6" points="{_polyline(pts_n_fst)}"/>')

    # End value callouts
    end_g_brd = float(g_brd[-1])
    end_n_fst = float(n_fst[-1])
    svg.append(f'  <circle cx="{sx(50):.1f}" cy="{sy(end_g_brd):.1f}" r="4.0" fill="{PAPER}" stroke="{TERRACOTTA}" stroke-width="2.2"/>')
    svg.append(f'  <circle cx="{sx(50):.1f}" cy="{sy(end_n_fst):.1f}" r="4.0" fill="{PAPER}" stroke="{PRUSSIAN}" stroke-width="2.2"/>')
    svg.append(f'  <text x="{sx(50) - 10:.1f}" y="{sy(end_g_brd) - 10:.1f}" fill="{TERRACOTTA}" font-size="10.5" font-weight="700" text-anchor="end" class="mono">γ Broad: {end_g_brd:.2e}</text>')
    svg.append(f'  <text x="{sx(50) - 10:.1f}" y="{sy(end_n_fst) + 18:.1f}" fill="{PRUSSIAN}" font-size="10.5" font-weight="700" text-anchor="end" class="mono">Fast n: {end_n_fst:.2e}</text>')

    # Bottom legend
    ly = 512
    svg.append(f'  <line x1="92" y1="{ly}" x2="122" y2="{ly}" stroke="{TERRACOTTA}" stroke-width="2.6"/>')
    svg.append(f'  <text x="130" y="{ly + 4}" fill="{INK}" font-size="11.2">⁶⁰Co Broad-Beam γ (Broder B_eff · e⁻Σμx)</text>')
    svg.append(f'  <line x1="428" y1="{ly}" x2="458" y2="{ly}" stroke="{SLATE}" stroke-width="1.9" stroke-dasharray="6 4"/>')
    svg.append(f'  <text x="466" y="{ly + 4}" fill="{INK}" font-size="11.2">⁶⁰Co Uncollided γ (e⁻Σμx)</text>')
    svg.append(f'  <line x1="668" y1="{ly}" x2="698" y2="{ly}" stroke="{PRUSSIAN}" stroke-width="2.6"/>')
    svg.append(f'  <text x="706" y="{ly + 4}" fill="{INK}" font-size="11.2">Fast Neutron Removal (e⁻ΣΣ_R x)</text>')

    svg.append("</svg>")
    out = OUT_DIR / "04-composite-shield-profile.svg"
    out.write_text("\n".join(svg), encoding="utf-8")
    return out


def generate_05_alara_dose_comparison() -> Path:
    """Figure 5: Logarithmic radiation dose comparison chart (0.1 uSv to 500 mSv)."""
    W, H = 960, 540
    svg = _svg_header(
        W, H,
        "Logarithmic Ionizing Radiation Effective Dose Scale & ICRP-103 / GB 18871 Limits",
        "Seven orders of magnitude from natural background exposure (0.1 μSv) to occupational & emergency limits",
    )

    items = [
        ("Banana Equivalent Dose (⁴⁰K)", 0.1, "0.1 μSv", PINE),
        ("1-Hour High-Altitude Flight (Cosmic)", 5.0, "5 μSv", PINE),
        ("Dental Periapical X-Ray", 10.0, "10 μSv", PINE),
        ("Standard Chest Radiograph (PA)", 100.0, "0.1 mSv", PRUSSIAN),
        ("ICRP-103 Public Annual Dose Limit", 1000.0, "1.0 mSv/yr", PRUSSIAN),
        ("Global Natural Background (Annual)", 2400.0, "2.4 mSv/yr", PRUSSIAN),
        ("Diagnostic Chest CT Scan", 7000.0, "7.0 mSv", TERRACOTTA),
        ("ICRP-103 / GB 18871 Occupational Limit", 20000.0, "20 mSv/yr", TERRACOTTA),
        ("Max Single-Year Occupational Cap", 50000.0, "50 mSv", TERRACOTTA),
        ("Emergency Life-Saving / Acute Threshold", 500000.0, "500 mSv", CRIMSON),
    ]

    x0, y0, pw, ph = 295, 102, 575, 364
    d_min, d_max = 0.05, 1e6

    def sx(usv: float) -> float:
        return x0 + pw * (math.log10(usv) - math.log10(d_min)) / (math.log10(d_max) - math.log10(d_min))

    svg.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="{PAPER}" stroke="{AXIS}" stroke-width="1"/>')

    decades = [
        (0.1, "0.1 μSv"),
        (1.0, "1 μSv"),
        (10.0, "10 μSv"),
        (100.0, "0.1 mSv"),
        (1000.0, "1 mSv"),
        (10000.0, "10 mSv"),
        (100000.0, "100 mSv"),
        (1000000.0, "1 Sv"),
    ]
    for val, lbl in decades:
        tx = sx(val)
        svg.append(f'  <line x1="{tx:.2f}" y1="{y0}" x2="{tx:.2f}" y2="{y0 + ph}" stroke="{GRID}" stroke-width="1"/>')
        svg.append(f'  <line x1="{tx:.2f}" y1="{y0 + ph}" x2="{tx:.2f}" y2="{y0 + ph + 5}" stroke="{AXIS}" stroke-width="1"/>')
        svg.append(f'  <text x="{tx:.2f}" y="{y0 + ph + 20}" fill="{SECONDARY}" font-size="10.2" text-anchor="middle" class="mono">{lbl}</text>')

    # Reference lines for 1 mSv/yr public and 20 mSv/yr occupational
    for ref_val, ref_col, ref_lbl in [(1000.0, PRUSSIAN, "Public 1 mSv/yr"), (20000.0, TERRACOTTA, "Worker 20 mSv/yr")]:
        rx = sx(ref_val)
        svg.append(f'  <line x1="{rx:.2f}" y1="{y0}" x2="{rx:.2f}" y2="{y0 + ph}" stroke="{ref_col}" stroke-opacity="0.55" stroke-dasharray="4 3" stroke-width="1.2"/>')
        svg.append(f'  <text x="{rx:.2f}" y="{y0 - 7}" fill="{ref_col}" font-size="9.8" font-weight="700" text-anchor="middle" class="mono">{_esc(ref_lbl)}</text>')

    row_h = ph / len(items)
    for idx, (label, usv, val_txt, col) in enumerate(items):
        ry = y0 + idx * row_h + 7
        bh = row_h - 14
        bx1 = sx(usv)
        bw = max(6.0, bx1 - x0)
        svg.append(f'  <text x="{x0 - 12}" y="{ry + bh/2 + 4:.1f}" fill="{INK}" font-size="11.2" text-anchor="end">{_esc(label)}</text>')
        svg.append(f'  <rect x="{x0 + 1}" y="{ry:.1f}" width="{bw:.2f}" height="{bh:.1f}" rx="2" fill="{col}" fill-opacity="0.86"/>')
        svg.append(f'  <text x="{x0 + bw + 9:.1f}" y="{ry + bh/2 + 4:.1f}" fill="{col}" font-size="10.6" font-weight="700" class="mono">{_esc(val_txt)}</text>')

    svg.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="none" stroke="{AXIS}" stroke-width="1.1"/>')
    svg.append(f'  <text x="{x0 + pw/2:.1f}" y="{y0 + ph + 46}" fill="{INK}" font-size="12.2" font-weight="600" text-anchor="middle">Effective Dose E (Logarithmic Scale: μSv → mSv → Sv)</text>')

    svg.append("</svg>")
    out = OUT_DIR / "05-alara-dose-comparison.svg"
    out.write_text("\n".join(svg), encoding="utf-8")
    return out


def main() -> None:
    files = [
        generate_01_nist_mass_attenuation(),
        generate_02_buildup_vs_uncollided(),
        generate_03_cherenkov_cone_and_spectrum(),
        generate_04_composite_shield_profile(),
        generate_05_alara_dose_comparison(),
    ]
    print(f"Generated {len(files)} archival SVG figures in {OUT_DIR}:")
    for p in files:
        print(f"  - {p.name} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
