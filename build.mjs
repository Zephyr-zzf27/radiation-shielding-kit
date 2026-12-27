#!/usr/bin/env node
/**
 * Build script for radiation-shielding-kit interactive GitHub Pages Web App (`docs/`).
 *
 * 1. Exports verified NIST XCOM, Taylor buildup, ICRP-74, Isotope, and Dielectric
 *    tables directly from the Python `shielding` package so JS and Python stay 100% synced.
 * 2. Bundles all 7 illustrated Markdown monographs from `notes/` into `docs/data.js`,
 *    rewriting relative figure paths cleanly for `docs/`.
 * 3. Copies offline vendor bundles (KaTeX + fonts + Marked) from `site-tools` into `docs/vendor/`.
 * 4. Copies publication-grade vector SVG figures from `assets/figures/` into `docs/assets/figures/`.
 * 5. Creates `docs/.nojekyll`.
 */

import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = __dirname;
const DOCS_DIR = path.join(REPO_ROOT, "docs");
const NOTES_DIR = path.join(REPO_ROOT, "notes");
const NOTES_ZH_DIR = path.join(REPO_ROOT, "notes-zh");
const FIGURES_SRC = path.join(REPO_ROOT, "assets", "figures");
const FIGURES_DST = path.join(DOCS_DIR, "assets", "figures");
const VENDOR_DST = path.join(DOCS_DIR, "vendor");
const SITE_TOOLS_NODE_MODULES = path.resolve(
  "C:\\Users\\21562\\.gemini\\antigravity\\scratch\\site-tools\\node_modules"
);

function ensureDir(dirPath) {
  fs.mkdirSync(dirPath, { recursive: true });
}

function copyRecursive(src, dst) {
  ensureDir(dst);
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, entry.name);
    const d = path.join(dst, entry.name);
    if (entry.isDirectory()) {
      copyRecursive(s, d);
    } else {
      fs.copyFileSync(s, d);
    }
  }
}

function exportPhysicsFromPython() {
  const pyCode = `
import json
from shielding.nist_xcom import MATERIALS, PAIR_THRESHOLD_MEV
from shielding.attenuation import _TAYLOR_ENERGIES, _TAYLOR_PARAMS
from shielding.cherenkov import DIELECTRICS, ELECTRON_MASS_MEV, ALPHA_FINE, HC_EV_NM
from shielding.dosimetry import ISOTOPES, _ICRP74_E_MEV, _ICRP74_HE_PSV_CM2

payload = {
    "constants": {
        "pair_threshold_mev": PAIR_THRESHOLD_MEV,
        "electron_mass_mev": ELECTRON_MASS_MEV,
        "alpha_fine": ALPHA_FINE,
        "hc_ev_nm": HC_EV_NM,
    },
    "materials": {
        k: {
            "key": m.key,
            "name": m.name,
            "name_zh": m.name_zh,
            "formula": m.formula,
            "z_eff": m.z_eff,
            "density_g_cm3": m.density_g_cm3,
            "k_edge_mev": m.k_edge_mev,
            "neutron_removal_cm1": m.neutron_removal_cm1,
            "thermal_absorption_cm1": m.thermal_absorption_cm1,
            "energies_mev": list(m.energies_mev),
            "tau_rho": list(m.tau_rho),
            "sigma_rho": list(m.sigma_rho),
            "kappa_rho": list(m.kappa_rho),
        }
        for k, m in MATERIALS.items()
    },
    "taylor": {
        "energies_mev": _TAYLOR_ENERGIES.tolist(),
        "params": {k: [list(row) for row in v] for k, v in _TAYLOR_PARAMS.items()},
    },
    "dielectrics": {
        k: {
            "key": d.key,
            "name": d.name,
            "name_zh": d.name_zh,
            "refractive_index": d.refractive_index,
            "density_g_cm3": d.density_g_cm3,
        }
        for k, d in DIELECTRICS.items()
    },
    "isotopes": {
        k: {
            "key": iso.key,
            "symbol": iso.symbol,
            "name": iso.name,
            "name_zh": iso.name_zh,
            "half_life_seconds": iso.half_life_seconds,
            "half_life_label": iso.half_life_label,
            "gamma_lines": [list(pair) for pair in iso.gamma_lines],
            "application": iso.application,
        }
        for k, iso in ISOTOPES.items()
    },
    "icrp74": {
        "energies_mev": _ICRP74_E_MEV.tolist(),
        "he_psv_cm2": _ICRP74_HE_PSV_CM2.tolist(),
    },
}
print(json.dumps(payload))
`;
  const raw = execFileSync("py", ["-3.10", "-c", pyCode], {
    cwd: REPO_ROOT,
    encoding: "utf-8",
    maxBuffer: 10 * 1024 * 1024,
  });
  return JSON.parse(raw);
}

const CHAPTER_META = {
  "01-photon-matter-interactions.md": {
    num: "01",
    title_en: "Photon–Matter Interactions & NIST XCOM",
    title_zh: "光子与物质相互作用及 NIST XCOM 截面",
    tag_en: "XCOM Cross-Sections",
    tag_zh: "光子截面",
  },
  "02-attenuation-hvl-and-buildup.md": {
    num: "02",
    title_en: "Attenuation, HVL/TVL & Taylor Buildup",
    title_zh: "宽/窄束衰减、半值层与积累因子",
    tag_en: "Broad-Beam Transport",
    tag_zh: "积累因子",
  },
  "03-neutron-shielding-and-hydrogenous-layers.md": {
    num: "03",
    title_en: "Neutron Shielding & Hydrogenous Layers",
    title_zh: "中子慢化屏蔽与含硼多层复合结构",
    tag_en: "Neutron Removal",
    tag_zh: "中子屏蔽",
  },
  "04-cherenkov-radiation-and-frank-tamm.md": {
    num: "04",
    title_en: "Cherenkov Radiation & Frank–Tamm Spectrum",
    title_zh: "切伦科夫辐射与 Frank–Tamm 光谱",
    tag_en: "Electrodynamics",
    tag_zh: "切伦科夫效应",
  },
  "05-dosimetry-and-alara-protection.md": {
    num: "05",
    title_en: "Dosimetry, ICRP-74 & ALARA Protection",
    title_zh: "辐射剂量学、ICRP-74 与 ALARA 防护",
    tag_en: "ALARA & GB 18871",
    tag_zh: "剂量与防护",
  },
  "06-radiation-detection-principles.md": {
    num: "06",
    title_en: "Radiation Detection & Gamma Spectroscopy",
    title_zh: "核辐射探测原理与 γ 能谱特征",
    tag_en: "Knoll Instrumentation",
    tag_zh: "核探测技术",
  },
  "07-reactor-biological-shielding-and-spent-fuel.md": {
    num: "07",
    title_en: "PWR Primary Biological Shielding & Spent-Fuel Casks",
    title_zh: "压水堆主生物屏蔽与乏燃料干式贮存容器",
    tag_en: "Reactor & Cask Design",
    tag_zh: "工程屏蔽设计",
  },
};

function buildNotesBundle() {
  const files = fs
    .readdirSync(NOTES_DIR)
    .filter((f) => f.endsWith(".md"))
    .sort();

  return files.map((filename) => {
    const enPath = path.join(NOTES_DIR, filename);
    const zhPath = path.join(NOTES_ZH_DIR, filename);
    if (!fs.existsSync(zhPath)) {
      throw new Error(`Missing Chinese monograph translation: ${zhPath}`);
    }
    const rawEn = fs.readFileSync(enPath, "utf-8");
    const rawZh = fs.readFileSync(zhPath, "utf-8");
    const markdownEn = rawEn.replace(/\.\.\/assets\/figures\//g, "assets/figures/");
    const markdownZh = rawZh.replace(/\.\.\/assets\/figures\//g, "assets/figures/");
    const meta = CHAPTER_META[filename] || {
      num: filename.slice(0, 2),
      title_en: filename.replace(/\.md$/, ""),
      title_zh: filename.replace(/\.md$/, ""),
      tag_en: "Monograph",
      tag_zh: "专题",
    };
    return {
      id: filename.replace(/\.md$/, ""),
      filename,
      ...meta,
      titleEn: meta.title_en,
      titleZh: meta.title_zh,
      tagEn: meta.tag_en,
      tagZh: meta.tag_zh,
      markdown: markdownEn,
      markdownEn,
      markdownZh,
    };
  });
}

function copyVendors() {
  const katexSrc = path.join(SITE_TOOLS_NODE_MODULES, "katex", "dist");
  const katexDst = path.join(VENDOR_DST, "katex");
  ensureDir(katexDst);
  fs.copyFileSync(path.join(katexSrc, "katex.min.js"), path.join(katexDst, "katex.min.js"));
  fs.copyFileSync(path.join(katexSrc, "katex.min.css"), path.join(katexDst, "katex.min.css"));
  fs.copyFileSync(
    path.join(katexSrc, "contrib", "auto-render.min.js"),
    path.join(katexDst, "auto-render.min.js")
  );
  copyRecursive(path.join(katexSrc, "fonts"), path.join(katexDst, "fonts"));

  const markedDst = path.join(VENDOR_DST, "marked");
  ensureDir(markedDst);
  fs.copyFileSync(
    path.join(SITE_TOOLS_NODE_MODULES, "marked", "lib", "marked.umd.js"),
    path.join(markedDst, "marked.umd.js")
  );
}

function main() {
  ensureDir(DOCS_DIR);
  const physics = exportPhysicsFromPython();
  const notes = buildNotesBundle();

  const dataJs = `/* Auto-generated by build.mjs — synchronized with Python shielding package, notes/ & notes-zh/ */
window.PHYSICS_DATA = ${JSON.stringify(physics, null, 2)};
window.RADIATION_NOTES = ${JSON.stringify(notes, null, 2)};
`;
  fs.writeFileSync(path.join(DOCS_DIR, "data.js"), dataJs, "utf-8");

  copyVendors();
  copyRecursive(FIGURES_SRC, FIGURES_DST);
  fs.writeFileSync(path.join(DOCS_DIR, ".nojekyll"), "", "utf-8");

  const figCount = fs.readdirSync(FIGURES_DST).filter((f) => f.endsWith(".svg")).length;
  console.log(
    `Build complete: docs/data.js (${notes.length} bilingual EN/ZH monographs + synced NIST XCOM/Taylor/ICRP-74), ` +
      `${figCount} SVG figures, offline KaTeX + Marked copied to docs/vendor/.`
  );
}

main();
