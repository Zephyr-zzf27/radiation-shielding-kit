/* ==========================================================================
   radiation-shielding-kit · Interactive Numerical Physics & Monograph App
   Verified Physics: NIST XCOM, ANSI/ANS-6.4.3 Taylor/Broder/Kitazume,
   ICRP-74 AP Dosimetry, GB 18871-2002 Zones & Frank-Tamm Electrodynamics
   ========================================================================== */

(() => {
  "use strict";

  const DATA = window.PHYSICS_DATA;
  const NOTES = window.RADIATION_NOTES || [];

  // --------------------------------------------------------------------------
  // 1. Bilingual i18n Dictionary (Concise, Textbook-Grounded)
  // --------------------------------------------------------------------------
  const I18N = {
    en: {
      "nav.portfolio": "Homepage",
      "brand.sub": "Radiation Shielding, Cherenkov & Dosimetry",
      "tab.shield": "Shielding Solver",
      "tab.cherenkov": "Cherenkov & Frank–Tamm",
      "tab.reader": "Monograph Notes",
      "theme.light": "Light",
      "theme.dark": "Dark",
      "shield.presetsTitle": "Benchmark Presets",
      "preset.co60": "⁶⁰Co Radiography",
      "preset.cs137": "¹³⁷Cs Calibration",
      "preset.n16": "¹⁶N PWR 6.13 MeV",
      "preset.reactor": "50 cm Reactor Shield",
      "preset.cask": "PWR Spent-Fuel Cask",
      "shield.sourceTitle": "Source & Geometry",
      "shield.isotope": "Radionuclide / Photon Line",
      "shield.customEnergy": "Photon Energy E (MeV)",
      "shield.activity": "Source Activity A (GBq)",
      "shield.distance": "Receptor Distance r (m)",
      "shield.buildupMode": "Transport / Buildup Model",
      "shield.layersTitle": "Slab Stack (max 5)",
      "shield.addLayer": "+ Add Layer",
      "shield.totalThick": "Total Thickness",
      "shield.arealMass": "Areal Mass",
      "shield.canvasTitle": "Slab Cross-Section & Attenuation Profile",
      "leg.uncollided": "Incident / Uncollided γ",
      "leg.pe": "Photoelectric Stop",
      "leg.co": "Compton Scatter",
      "leg.pp": "Pair Production (>1.022 MeV)",
      "kpi.unshielded": "Unshielded Dose Rate",
      "kpi.unshieldedSub": "ICRP-74 AP · 1/r²",
      "kpi.shielded": "Shielded Broad-Beam Dose",
      "kpi.transmission": "Transmission I / I₀",
      "kpi.buildup": "Effective Buildup B_eff",
      "kpi.hvl": "Primary Layer HVL / TVL",
      "kpi.alara": "ALARA Stay Time (20 mSv)",
      "shield.mechTitle": "Photon Interaction Share",
      "mech.pe": "Photoelectric",
      "mech.co": "Compton",
      "mech.pp": "Pair",
      "shield.neutronTitle": "Fast & Thermal Neutron Shielding",
      "cher.mediumTitle": "Dielectric Medium",
      "cher.ek": "Electron Kinetic Energy E_k (MeV)",
      "cher.n": "Refractive Index n",
      "cher.pause": "Pause Wavelets",
      "cher.play": "Resume Wavelets",
      "cher.jumpThresh": "Step Across E_th",
      "cher.telemetryTitle": "Relativistic Kinematics",
      "cher.gamma": "Lorentz Factor γ",
      "cher.beta": "Particle Speed β = v/c",
      "cher.vp": "Phase Speed c/n",
      "cher.eth": "Threshold Energy E_th",
      "cher.angle": "Mach Cone Angle θ_c",
      "cher.yield": "Visible Yield (380–700 nm)",
      "cher.energyLoss": "Radiated Optical Energy",
      "cher.glowTitle": "Optical Band Weighting",
      "cher.glowCaption": "Short-Wavelength Blue Bias",
      "cher.glowOff": "Sub-Threshold (β ≤ 1/n)",
      "cher.coneCanvasTitle": "Huygens Wavefront & Cherenkov Mach Cone",
      "cher.specCanvasTitle": "Frank–Tamm Visible Spectrum: d²N/(dx dλ) ∝ 1/λ²",
      "reader.tocTitle": "7-Chapter Monograph",
      "reader.searchPlaceholder": "Search equations, isotopes, buildup, casks...",
      "reader.prev": "← Previous",
      "reader.next": "Next →",
      "footer.credit": "Zefeng Zhang (Zephyr-zzf27), Nuclear Engineering & Nuclear Technology, Harbin Engineering University",
      "iso.co60": "⁶⁰Co — Cobalt-60 (1.173 & 1.332 MeV)",
      "iso.cs137": "¹³⁷Cs — Cesium-137 (0.662 MeV)",
      "iso.i131": "¹³¹I — Iodine-131 (0.364 MeV)",
      "iso.ir192": "¹⁹²Ir — Iridium-192 (0.317 / 0.468 MeV)",
      "iso.n16": "¹⁶N — PWR Coolant Prompt γ (6.13 MeV)",
      "iso.custom": "Custom Monoenergetic γ (0.05 – 10.0 MeV)",
      "buildup.broder": "Broad-Beam · Broder Multi-Layer Taylor Buildup",
      "buildup.kitazume": "Broad-Beam · Kitazume High-Z Order Sensitive",
      "buildup.none": "Narrow-Beam · Uncollided Beer–Lambert Only",
      "diel.water": "Light Water (n=1.333)",
      "diel.heavy": "Heavy Water (n=1.328)",
      "diel.aerogel": "Silica Aerogel (n=1.050)",
      "diel.glass": "Flint Glass (n=1.620)",
    },
    zh: {
      "nav.portfolio": "学术主页",
      "brand.sub": "辐射屏蔽、切伦科夫效应与剂量学",
      "tab.shield": "多层屏蔽求解",
      "tab.cherenkov": "切伦科夫与 Frank–Tamm",
      "tab.reader": "七章辐射物理专著",
      "theme.light": "浅色",
      "theme.dark": "暗色",
      "shield.presetsTitle": "工程基准预设",
      "preset.co60": "⁶⁰Co 工业探伤",
      "preset.cs137": "¹³⁷Cs 刻度源",
      "preset.n16": "¹⁶N 压水堆 6.13 MeV",
      "preset.reactor": "50 cm 反应堆复合屏蔽",
      "preset.cask": "压水堆乏燃料干式容器",
      "shield.sourceTitle": "放射源与几何参数",
      "shield.isotope": "核素 / 光子谱线",
      "shield.customEnergy": "光子能量 E (MeV)",
      "shield.activity": "放射源活度 A (GBq)",
      "shield.distance": "源至受照点距离 r (m)",
      "shield.buildupMode": "输运与积累因子模型",
      "shield.layersTitle": "多层屏蔽堆叠（最多 5 层）",
      "shield.addLayer": "+ 添加屏蔽层",
      "shield.totalThick": "总厚度",
      "shield.arealMass": "面密度",
      "shield.canvasTitle": "多层屏蔽截面与深度衰减曲线",
      "leg.uncollided": "入射 / 未碰撞 γ",
      "leg.pe": "光电吸收",
      "leg.co": "康普顿散射",
      "leg.pp": "电子对效应 (>1.022 MeV)",
      "kpi.unshielded": "裸源有效剂量率",
      "kpi.unshieldedSub": "ICRP-74 AP · 平方反比",
      "kpi.shielded": "宽束屏蔽后剂量率",
      "kpi.transmission": "总透射系数 I / I₀",
      "kpi.buildup": "等效积累因子 B_eff",
      "kpi.hvl": "主屏蔽层半值层 HVL",
      "kpi.alara": "ALARA 停留时间 (20 mSv)",
      "shield.mechTitle": "光子作用机制占比",
      "mech.pe": "光电效应",
      "mech.co": "康普顿散射",
      "mech.pp": "电子对效应",
      "shield.neutronTitle": "快/热中子屏蔽评估",
      "cher.mediumTitle": "电介质参数",
      "cher.ek": "电子动能 E_k (MeV)",
      "cher.n": "介质折射率 n",
      "cher.pause": "暂停子波",
      "cher.play": "继续子波",
      "cher.jumpThresh": "跨越阈值 E_th",
      "cher.telemetryTitle": "相对论运动学参数",
      "cher.gamma": "洛伦兹因子 γ",
      "cher.beta": "粒子速度 β = v/c",
      "cher.vp": "介质相速度 c/n",
      "cher.eth": "切伦科夫阈值动能 E_th",
      "cher.angle": "马赫锥半角 θ_c",
      "cher.yield": "可见光产额 (380–700 nm)",
      "cher.energyLoss": "光学辐射能损",
      "cher.glowTitle": "可见光波段权重",
      "cher.glowCaption": "短波蓝紫端占优",
      "cher.glowOff": "低于阈值 (β ≤ 1/n)",
      "cher.coneCanvasTitle": "惠更斯波阵面与切伦科夫马赫锥",
      "cher.specCanvasTitle": "Frank–Tamm 可见光谱：d²N/(dx dλ) ∝ 1/λ²",
      "reader.tocTitle": "七章辐射物理专著",
      "reader.searchPlaceholder": "搜索公式、核素、积累因子、乏燃料容器...",
      "reader.prev": "← 上一章",
      "reader.next": "下一章 →",
      "footer.credit": "张泽峰 (Zephyr-zzf27)，哈尔滨工程大学核工程与核技术专业",
      "iso.co60": "⁶⁰Co — 钴-60 (1.173 & 1.332 MeV)",
      "iso.cs137": "¹³⁷Cs — 铯-137 (0.662 MeV)",
      "iso.i131": "¹³¹I — 碘-131 (0.364 MeV)",
      "iso.ir192": "¹⁹²Ir — 铱-192 (0.317 / 0.468 MeV)",
      "iso.n16": "¹⁶N — 压水堆冷却剂瞬发 γ (6.13 MeV)",
      "iso.custom": "自定义单能 γ (0.05 – 10.0 MeV)",
      "buildup.broder": "宽束 · Broder 多层 Taylor 积累因子",
      "buildup.kitazume": "宽束 · Kitazume 高 Z 顺序敏感模型",
      "buildup.none": "窄束 · 仅未碰撞比尔–朗伯衰减",
      "diel.water": "轻水 H₂O (n=1.333)",
      "diel.heavy": "重水 D₂O (n=1.328)",
      "diel.aerogel": "二氧化硅气凝胶 (n=1.050)",
      "diel.glass": "火石玻璃 (n=1.620)",
    },
  };

  // --------------------------------------------------------------------------
  // 2. Verified Numerical Physics Engine (Bit-synced with Python `shielding/`)
  // --------------------------------------------------------------------------
  const Physics = (() => {
    const PAIR_TH = DATA.constants.pair_threshold_mev;
    const ME_MEV = DATA.constants.electron_mass_mev;
    const ALPHA = DATA.constants.alpha_fine;
    const HC_EV_NM = DATA.constants.hc_ev_nm;

    function logLogInterp(xs, ys, x) {
      if (x <= xs[0]) return ys[0];
      if (x >= xs[xs.length - 1]) return ys[ys.length - 1];
      let lo = 0;
      let hi = xs.length - 1;
      while (hi - lo > 1) {
        const mid = (lo + hi) >> 1;
        if (xs[mid] <= x) lo = mid;
        else hi = mid;
      }
      const lx = Math.log10(x);
      const lx0 = Math.log10(xs[lo]);
      const lx1 = Math.log10(xs[hi]);
      const ly0 = Math.log10(ys[lo]);
      const ly1 = Math.log10(ys[hi]);
      const t = (lx - lx0) / Math.max(1e-12, lx1 - lx0);
      return Math.pow(10, ly0 + t * (ly1 - ly0));
    }

    function linLogXInterp(xs, ys, x) {
      if (x <= xs[0]) return ys[0];
      if (x >= xs[xs.length - 1]) return ys[ys.length - 1];
      let lo = 0;
      let hi = xs.length - 1;
      while (hi - lo > 1) {
        const mid = (lo + hi) >> 1;
        if (xs[mid] <= x) lo = mid;
        else hi = mid;
      }
      const t = (Math.log10(x) - Math.log10(xs[lo])) / Math.max(1e-12, Math.log10(xs[hi]) - Math.log10(xs[lo]));
      return ys[lo] + t * (ys[hi] - ys[lo]);
    }

    function massAttenuation(matKey, energyMev) {
      const m = DATA.materials[matKey];
      const e = Math.min(10.0, Math.max(0.05, energyMev));
      const es = m.energies_mev;
      const taus = m.tau_rho;
      const sigs = m.sigma_rho;
      const kaps = m.kappa_rho;

      let tau, sig;
      if (m.k_edge_mev !== null) {
        const splitIdx = es.findIndex((v) => v >= m.k_edge_mev);
        if (e < m.k_edge_mev) {
          tau = logLogInterp(es.slice(0, splitIdx), taus.slice(0, splitIdx), e);
          sig = logLogInterp(es.slice(0, splitIdx), sigs.slice(0, splitIdx), e);
        } else {
          tau = logLogInterp(es.slice(splitIdx), taus.slice(splitIdx), e);
          sig = logLogInterp(es.slice(splitIdx), sigs.slice(splitIdx), e);
        }
      } else {
        tau = logLogInterp(es, taus, e);
        sig = logLogInterp(es, sigs, e);
      }

      let kap = 0.0;
      if (e > PAIR_TH) {
        const posIdx = kaps.findIndex((v) => v > 0);
        const eMin = es[posIdx];
        if (e < eMin) {
          const frac = (e - PAIR_TH) / (eMin - PAIR_TH);
          kap = kaps[posIdx] * frac * frac * frac;
        } else {
          kap = logLogInterp(es.slice(posIdx), kaps.slice(posIdx), e);
        }
      }
      return { photoelectric: tau, compton: sig, pair: kap, total: tau + sig + kap };
    }

    function linearAttenuation(matKey, energyMev) {
      const m = DATA.materials[matKey];
      const comp = massAttenuation(matKey, energyMev);
      return {
        mu: comp.total * m.density_g_cm3,
        muRho: comp.total,
        fractions: {
          photoelectric: comp.photoelectric / comp.total,
          compton: comp.compton / comp.total,
          pair: comp.pair / comp.total,
        },
      };
    }

    function taylorBuildup(matKey, energyMev, mfp) {
      if (mfp <= 0) return 1.0;
      const eGrid = DATA.taylor.energies_mev;
      const rows = DATA.taylor.params[matKey];
      const e = Math.min(10.0, Math.max(0.05, energyMev));
      const a1 = linLogXInterp(eGrid, rows.map((r) => r[0]), e);
      const alpha1 = linLogXInterp(eGrid, rows.map((r) => r[1]), e);
      const alpha2 = linLogXInterp(eGrid, rows.map((r) => r[2]), e);
      const xEff = Math.min(mfp, 60.0);
      return Math.max(1.0, a1 * Math.exp(-alpha1 * xEff) + (1.0 - a1) * Math.exp(-alpha2 * xEff));
    }

    function multiLayerBuildup(layers, energyMev, method) {
      if (method === "none") return 1.0;
      const active = layers.filter((l) => l.thicknessCm > 0);
      if (active.length === 0) return 1.0;

      const cumMfp = [];
      const mats = [];
      let running = 0;
      for (const l of active) {
        running += linearAttenuation(l.material, energyMev).mu * l.thicknessCm;
        cumMfp.push(running);
        mats.push(l.material);
      }
      if (active.length === 1) return taylorBuildup(mats[0], energyMev, cumMfp[0]);

      if (method === "kitazume") {
        let bEff = taylorBuildup(mats[0], energyMev, cumMfp[0]);
        for (let k = 1; k < active.length; k++) {
          const xPrev = cumMfp[k - 1];
          const xCur = cumMfp[k];
          const dx = xCur - xPrev;
          const zPrev = DATA.materials[mats[k - 1]].z_eff;
          const zCur = DATA.materials[mats[k]].z_eff;
          const bCur = taylorBuildup(mats[k], energyMev, xCur);
          const bPrev = taylorBuildup(mats[k], energyMev, xPrev);
          if (zCur > zPrev) {
            const w = Math.exp(-0.25 * ((zCur - zPrev) / 82.0) * dx);
            bEff = bCur + (bEff - bPrev) * w;
          } else {
            bEff = bEff + (bCur - bPrev);
          }
        }
        return Math.max(1.0, bEff);
      }

      // Default Broder telescoping synthesis
      let bEff = taylorBuildup(mats[0], energyMev, cumMfp[0]);
      for (let k = 1; k < active.length; k++) {
        bEff += taylorBuildup(mats[k], energyMev, cumMfp[k]) - taylorBuildup(mats[k], energyMev, cumMfp[k - 1]);
      }
      return Math.max(1.0, bEff);
    }

    function attenuatePhotons(layers, energyMev, method) {
      let totalMfp = 0;
      let totalThick = 0;
      let totalAreal = 0;
      let wPe = 0, wCo = 0, wPp = 0;
      const details = [];

      for (const l of layers) {
        const mat = DATA.materials[l.material];
        const att = linearAttenuation(l.material, energyMev);
        const mfp = att.mu * l.thicknessCm;
        totalMfp += mfp;
        totalThick += l.thicknessCm;
        totalAreal += mat.density_g_cm3 * l.thicknessCm;
        wPe += mfp * att.fractions.photoelectric;
        wCo += mfp * att.fractions.compton;
        wPp += mfp * att.fractions.pair;
        details.push({
          material: l.material,
          thicknessCm: l.thicknessCm,
          mu: att.mu,
          mfp,
          hvlCm: Math.LN2 / att.mu,
          tvlCm: Math.LN10 / att.mu,
          fractions: att.fractions,
        });
      }

      const uncollided = Math.exp(-totalMfp);
      const buildup = multiLayerBuildup(layers, energyMev, method);
      const total = buildup * uncollided;
      const fractions =
        totalMfp > 0
          ? { photoelectric: wPe / totalMfp, compton: wCo / totalMfp, pair: wPp / totalMfp }
          : { photoelectric: 0, compton: 0, pair: 0 };

      return {
        totalMfp,
        totalThick,
        totalAreal,
        uncollided,
        buildup,
        total,
        fractions,
        details,
      };
    }

    function attenuateNeutrons(layers) {
      let remMfp = 0;
      let thMfp = 0;
      let hydroCm = 0;
      let bpeCm = 0;
      let outerHighZ = 0;
      let seenHydro = false;
      for (const l of layers) {
        if (l.thicknessCm <= 0) continue;
        const m = DATA.materials[l.material];
        remMfp += m.neutron_removal_cm1 * l.thicknessCm;
        thMfp += m.thermal_absorption_cm1 * l.thicknessCm;
        if (l.material === "water" || l.material === "borated_pe") {
          hydroCm += l.thicknessCm;
          seenHydro = true;
        }
        if (l.material === "borated_pe") bpeCm += l.thicknessCm;
        if (seenHydro && m.z_eff >= 26) outerHighZ += l.thicknessCm;
      }
      const fastTrans = Math.exp(-remMfp);
      const thermalTrans = Math.exp(-thMfp);
      let code = "balanced";
      if (hydroCm < 5.0) code = "no_hydro";
      else if (bpeCm < 2.0 && outerHighZ < 1.0) code = "capture_gamma";
      return { remMfp, fastTrans, thMfp, thermalTrans, hydroCm, bpeCm, code };
    }

    function icrp74(energyMev) {
      return logLogInterp(DATA.icrp74.energies_mev, DATA.icrp74.he_psv_cm2, Math.min(10, Math.max(0.05, energyMev)));
    }

    // Concise ICRP-103 / GB 18871-2002 dose-zone classifications
    function alaraStatus(doseUsvH) {
      if (doseUsvH <= 0.5) return { severity: "safe", en: "Public (≤ 0.5 μSv/h)", zh: "公众区 (≤ 0.5 μSv/h)" };
      if (doseUsvH <= 2.5) return { severity: "safe", en: "Uncontrolled (≤ 2.5 μSv/h)", zh: "非限制区 (≤ 2.5 μSv/h)" };
      if (doseUsvH <= 7.5) return { severity: "caution", en: "Supervised (≤ 7.5 μSv/h)", zh: "监督区 (≤ 7.5 μSv/h)" };
      if (doseUsvH <= 100) return { severity: "warning", en: "Controlled (≤ 100 μSv/h)", zh: "控制区 (≤ 100 μSv/h)" };
      if (doseUsvH <= 1000) return { severity: "danger", en: "Restricted (0.1–1 mSv/h)", zh: "限制区 (0.1–1 mSv/h)" };
      return { severity: "danger", en: "Remote Shielding (> 1 mSv/h)", zh: "远距屏蔽 (> 1 mSv/h)" };
    }

    function pointSourceDose({ isotopeKey, customEnergyMev, activityGbq, distanceM, layers, buildupMethod }) {
      const lines =
        isotopeKey === "custom"
          ? [[customEnergyMev, 1.0]]
          : DATA.isotopes[isotopeKey].gamma_lines;

      const activityBq = activityGbq * 1e9;
      const rCm = distanceM * 100.0;
      const geom = activityBq / (4 * Math.PI * rCm * rCm);
      const conv = 3.6e-3;

      let unshielded = 0;
      let shieldedUnc = 0;
      let shieldedBroad = 0;
      let wB = 0, wMfp = 0, wPe = 0, wCo = 0, wPp = 0;

      for (const [eMev, y] of lines) {
        const d0 = geom * y * icrp74(eMev) * conv;
        const att = attenuatePhotons(layers, eMev, buildupMethod);
        const du = d0 * att.uncollided;
        const db = d0 * att.total;
        unshielded += d0;
        shieldedUnc += du;
        shieldedBroad += db;
        wB += du * att.buildup;
        wMfp += d0 * att.totalMfp;
        wPe += d0 * att.fractions.photoelectric;
        wCo += d0 * att.fractions.compton;
        wPp += d0 * att.fractions.pair;
      }

      const primaryE = lines[0][0];
      const primaryAtt = attenuatePhotons(layers, primaryE, buildupMethod);
      const transmission = unshielded > 0 ? shieldedBroad / unshielded : 1.0;
      const effBuildup = shieldedUnc > 0 ? wB / shieldedUnc : 1.0;
      const effMfp = unshielded > 0 ? wMfp / unshielded : 0.0;
      const fractions =
        unshielded > 0
          ? { photoelectric: wPe / unshielded, compton: wCo / unshielded, pair: wPp / unshielded }
          : { photoelectric: 0, compton: 0, pair: 0 };

      const stayHours = shieldedBroad > 0 ? 20000.0 / shieldedBroad : Infinity;
      const safeDistM = shieldedBroad > 0 ? distanceM * Math.sqrt(shieldedBroad / 2.5) : 0;

      return {
        primaryE,
        lines,
        unshielded,
        shieldedUnc,
        shieldedBroad,
        transmission,
        effBuildup,
        effMfp,
        fractions,
        stayHours,
        safeDistM,
        status: alaraStatus(shieldedBroad),
        primaryAtt,
        neutrons: attenuateNeutrons(layers),
      };
    }

    // Cherenkov & Frank-Tamm
    function cherenkovMetrics(ekMev, n) {
      const gamma = 1.0 + ekMev / ME_MEV;
      const beta = Math.sqrt(Math.max(0, 1.0 - 1.0 / (gamma * gamma)));
      const eth = ME_MEV * (n / Math.sqrt(n * n - 1.0) - 1.0);
      const above = n * beta > 1.0;
      const sin2 = above ? Math.max(0, 1.0 - 1.0 / (n * n * beta * beta)) : 0.0;
      const thetaRad = above ? Math.acos(Math.min(1.0, 1.0 / (n * beta))) : 0.0;
      const thetaDeg = (thetaRad * 180) / Math.PI;
      const pre = 2 * Math.PI * ALPHA * sin2 * 1e7;
      const photonsPerCm = pre * (1 / 380 - 1 / 700);
      const energyEvPerCm = pre * 0.5 * HC_EV_NM * (1 / (380 * 380) - 1 / (700 * 700));
      return { gamma, beta, vpRatio: 1 / n, eth, above, sin2, thetaRad, thetaDeg, photonsPerCm, energyEvPerCm };
    }

    function frankTammAt(lamNm, ekMev, n) {
      const m = cherenkovMetrics(ekMev, n);
      const dn = (2 * Math.PI * ALPHA * m.sin2 * 1e7) / (lamNm * lamNm);
      const de = dn * (HC_EV_NM / lamNm);
      return { dn, de, above: m.above };
    }

    return {
      massAttenuation,
      linearAttenuation,
      attenuatePhotons,
      attenuateNeutrons,
      pointSourceDose,
      cherenkovMetrics,
      frankTammAt,
    };
  })();

  // --------------------------------------------------------------------------
  // 3. Archival Light-First & Matte Dark Canvas Palettes + Benchmark Presets
  // --------------------------------------------------------------------------
  const CANVAS_PALETTE = {
    light: {
      bg: "#FFFFFF",
      stripBg: "#FAF9F6",
      grid: "#ECE9E2",
      border: "#CBC6BA",
      axis: "#1F2937",
      ink: "#16181D",
      secondary: "#4B5563",
      muted: "#6B7280",
      prussian: "#123B5D",
      prussianSoft: "rgba(18, 59, 93, 0.10)",
      prussianMid: "rgba(18, 59, 93, 0.04)",
      prussianTrack: "rgba(18, 59, 93, 0.01)",
      terracotta: "#9A3412",
      terracottaSoft: "rgba(154, 52, 18, 0.14)",
      pine: "#1F6E5C",
      violet: "#5B4B8A",
      crimson: "#B91C1C",
      slate: "#64748B",
      specFillAlpha: 0.28,
      waveletBase: [18, 59, 93],
      waveletSub: [107, 114, 128],
      materials: {
        lead:       { fill: "#E7E5E0", border: "#475569", hatch: "rgba(71, 85, 105, 0.17)", accent: "#123B5D", badgeBg: "rgba(255, 255, 255, 0.92)", short: "Pb" },
        tungsten:   { fill: "#EDE8E0", border: "#78716C", hatch: "rgba(120, 113, 108, 0.18)", accent: "#9A3412", badgeBg: "rgba(255, 255, 255, 0.92)", short: "W" },
        steel:      { fill: "#E4E8EE", border: "#334155", hatch: "rgba(51, 65, 85, 0.15)", accent: "#334155", badgeBg: "rgba(255, 255, 255, 0.92)", short: "Fe" },
        concrete:   { fill: "#EFECE6", border: "#8B8579", hatch: "rgba(120, 113, 108, 0.15)", accent: "#6B655B", badgeBg: "rgba(255, 255, 255, 0.92)", short: "Conc" },
        water:      { fill: "#E6F0F6", border: "#123B5D", hatch: "rgba(18, 59, 93, 0.12)", accent: "#123B5D", badgeBg: "rgba(255, 255, 255, 0.92)", short: "H₂O" },
        borated_pe: { fill: "#E4F0EC", border: "#1F6E5C", hatch: "rgba(31, 110, 92, 0.14)", accent: "#1F6E5C", badgeBg: "rgba(255, 255, 255, 0.92)", short: "BPE" },
      },
    },
    dark: {
      bg: "#14171E",
      stripBg: "#171A21",
      grid: "#222732",
      border: "#373E4C",
      axis: "#4B5563",
      ink: "#ECEEF2",
      secondary: "#B4BCC8",
      muted: "#8892A2",
      prussian: "#7DA6D6",
      prussianSoft: "rgba(125, 166, 214, 0.18)",
      prussianMid: "rgba(125, 166, 214, 0.08)",
      prussianTrack: "rgba(125, 166, 214, 0.01)",
      terracotta: "#D98A54",
      terracottaSoft: "rgba(217, 138, 84, 0.18)",
      pine: "#5EA897",
      violet: "#A597CE",
      crimson: "#DF6B6B",
      slate: "#94A3B8",
      specFillAlpha: 0.36,
      waveletBase: [125, 166, 214],
      waveletSub: [136, 146, 162],
      materials: {
        lead:       { fill: "#232833", border: "#64748B", hatch: "rgba(148, 163, 184, 0.14)", accent: "#94A3B8", badgeBg: "rgba(20, 23, 30, 0.88)", short: "Pb" },
        tungsten:   { fill: "#292623", border: "#A18873", hatch: "rgba(217, 138, 84, 0.15)", accent: "#D98A54", badgeBg: "rgba(20, 23, 30, 0.88)", short: "W" },
        steel:      { fill: "#222936", border: "#7DA6D6", hatch: "rgba(125, 166, 214, 0.14)", accent: "#7DA6D6", badgeBg: "rgba(20, 23, 30, 0.88)", short: "Fe" },
        concrete:   { fill: "#282A2E", border: "#7B818C", hatch: "rgba(156, 163, 175, 0.14)", accent: "#9CA3AF", badgeBg: "rgba(20, 23, 30, 0.88)", short: "Conc" },
        water:      { fill: "#1A2635", border: "#6C98C6", hatch: "rgba(125, 166, 214, 0.14)", accent: "#7DA6D6", badgeBg: "rgba(20, 23, 30, 0.88)", short: "H₂O" },
        borated_pe: { fill: "#192925", border: "#5EA897", hatch: "rgba(94, 168, 151, 0.15)", accent: "#5EA897", badgeBg: "rgba(20, 23, 30, 0.88)", short: "BPE" },
      },
    },
  };

  function getPalette() {
    return state.theme === "dark" ? CANVAS_PALETTE.dark : CANVAS_PALETTE.light;
  }

  function getMatStyle(matKey) {
    const pal = getPalette();
    return pal.materials[matKey] || pal.materials.lead;
  }

  const SHIELD_PRESETS = {
    co60_industrial: {
      isotopeKey: "co60",
      customEnergyMev: 1.25,
      activityLog: 1.5, // ~31.6 GBq
      distanceM: 1.5,
      buildupMethod: "broder",
      layers: [
        { material: "steel", thicknessCm: 3.0 },
        { material: "lead", thicknessCm: 5.5 },
      ],
    },
    cs137_cal: {
      isotopeKey: "cs137",
      customEnergyMev: 0.662,
      activityLog: 1.0, // 10 GBq
      distanceM: 1.0,
      buildupMethod: "broder",
      layers: [{ material: "lead", thicknessCm: 4.0 }],
    },
    n16_pwr: {
      isotopeKey: "n16",
      customEnergyMev: 6.13,
      activityLog: 2.0, // 100 GBq
      distanceM: 2.0,
      buildupMethod: "broder",
      layers: [
        { material: "water", thicknessCm: 20.0 },
        { material: "steel", thicknessCm: 8.0 },
        { material: "lead", thicknessCm: 10.0 },
      ],
    },
    reactor_composite: {
      isotopeKey: "co60",
      customEnergyMev: 1.25,
      activityLog: 3.0, // 1000 GBq
      distanceM: 2.0,
      buildupMethod: "broder",
      layers: [
        { material: "water", thicknessCm: 20.0 },
        { material: "steel", thicknessCm: 10.0 },
        { material: "lead", thicknessCm: 5.0 },
        { material: "borated_pe", thicknessCm: 15.0 },
      ],
    },
    // Matches Chapter 07 Section 2.1: 30.0 cm composite PWR spent-fuel dry cask (173.9 g/cm^2)
    spent_fuel_cask: {
      isotopeKey: "co60",
      customEnergyMev: 1.25,
      activityLog: 3.0, // 1 TBq Co-60 structural activation governing early cooling
      distanceM: 2.0,   // IAEA SSR-6 / 10 CFR 72 2 m compliance plane
      buildupMethod: "broder",
      layers: [
        { material: "steel", thicknessCm: 4.0 },
        { material: "lead", thicknessCm: 10.0 },
        { material: "borated_pe", thicknessCm: 14.0 },
        { material: "steel", thicknessCm: 2.0 },
      ],
    },
  };

  const _rskUrlLang = new URLSearchParams(window.location.search).get("lang");
  const state = {
    lang: (_rskUrlLang === "zh" || _rskUrlLang === "en") ? _rskUrlLang : (localStorage.getItem("rsk_lang") === "zh" ? "zh" : "en"),
    theme: localStorage.getItem("rsk_theme_v2") === "dark" ? "dark" : "light",
    activeTab: "shield",
    // Tab 1
    isotopeKey: "co60",
    customEnergyMev: 1.25,
    activityLog: 1.5,
    distanceM: 1.5,
    buildupMethod: "broder",
    layers: [
      { material: "steel", thicknessCm: 3.0 },
      { material: "lead", thicknessCm: 5.5 },
    ],
    shieldResult: null,
    // Tab 2
    ekMev: 1.50,
    refractiveIndex: 1.333,
    cherRunning: true,
    hoverLamNm: null,
    // Tab 3
    activeChapterIdx: 0,
    searchQuery: "",
  };

  // --------------------------------------------------------------------------
  // 4. Formatting Helpers
  // --------------------------------------------------------------------------
  function fmtDose(usvH) {
    if (!isFinite(usvH)) return "∞";
    if (usvH >= 1e6) return `${(usvH / 1e6).toFixed(2)} Sv/h`;
    if (usvH >= 1e3) return `${(usvH / 1e3).toFixed(2)} mSv/h`;
    if (usvH >= 10) return `${usvH.toFixed(1)} μSv/h`;
    if (usvH >= 0.01) return `${usvH.toFixed(3)} μSv/h`;
    return `${usvH.toExponential(2)} μSv/h`;
  }

  function fmtSci(val) {
    if (val === 0) return "0";
    if (val >= 0.01 && val <= 999) return val.toFixed(4);
    return val.toExponential(2);
  }

  function fmtHours(h) {
    if (!isFinite(h)) return "∞";
    if (h >= 87600) return ">10 yr";
    if (h >= 2000) return `${(h / 2000).toFixed(1)} work-yr`;
    if (h >= 24) return `${(h / 24).toFixed(1)} d`;
    if (h >= 1) return `${h.toFixed(1)} h`;
    return `${(h * 60).toFixed(1)} min`;
  }

  function t(key) {
    return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
  }

  function wavelengthToRgb(nm) {
    let r = 0, g = 0, b = 0;
    if (nm >= 380 && nm < 440) {
      r = -(nm - 440) / 60;
      g = 0;
      b = 1;
    } else if (nm >= 440 && nm < 490) {
      r = 0;
      g = (nm - 440) / 50;
      b = 1;
    } else if (nm >= 490 && nm < 510) {
      r = 0;
      g = 1;
      b = -(nm - 510) / 20;
    } else if (nm >= 510 && nm < 580) {
      r = (nm - 510) / 70;
      g = 1;
      b = 0;
    } else if (nm >= 580 && nm < 645) {
      r = 1;
      g = -(nm - 645) / 65;
      b = 0;
    } else if (nm >= 645 && nm <= 700) {
      r = 1;
      g = 0;
      b = 0;
    }
    let factor = 1.0;
    if (nm < 420) factor = 0.45 + 0.55 * ((nm - 380) / 40);
    else if (nm > 660) factor = 0.55 + 0.45 * ((700 - nm) / 40);
    return [
      Math.round(255 * Math.pow(r * factor, 0.85)),
      Math.round(255 * Math.pow(g * factor, 0.85)),
      Math.round(255 * Math.pow(b * factor, 0.85)),
    ];
  }

  function setupCanvasDpi(canvas) {
    const rect = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
    const w = Math.max(10, Math.round(rect.width));
    const h = Math.max(10, Math.round(rect.height));
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
    }
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w, h };
  }

  // --------------------------------------------------------------------------
  // 5. Theme & Bilingual Application
  // --------------------------------------------------------------------------
  function applyThemeAndLang() {
    document.documentElement.setAttribute("data-theme", state.theme);
    document.documentElement.setAttribute("data-lang", state.lang);
    localStorage.setItem("rsk_theme_v2", state.theme);
    localStorage.setItem("rsk_lang", state.lang);

    document.getElementById("langLabel").textContent = state.lang === "en" ? "中文" : "EN";
    document.getElementById("themeIcon").textContent = state.theme === "dark" ? "☀" : "☾";
    document.getElementById("themeLabel").textContent =
      state.theme === "dark" ? t("theme.light") : t("theme.dark");

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const k = el.getAttribute("data-i18n");
      if (I18N[state.lang][k]) el.textContent = I18N[state.lang][k];
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
      const k = el.getAttribute("data-i18n-placeholder");
      if (I18N[state.lang][k]) el.setAttribute("placeholder", I18N[state.lang][k]);
    });

    // Preserve pause/resume button label across language switches
    document.getElementById("cherPlayBtn").textContent = state.cherRunning ? t("cher.pause") : t("cher.play");
    if (state.hoverLamNm === null) {
      document.getElementById("specHoverReadout").textContent =
        state.lang === "zh" ? "悬停光谱查看 →" : "Hover wavelength →";
    }

    renderLayerList();
    updateShieldPhysics();
    updateCherenkovUI();
    renderChapterList();
    if (state.activeTab === "shield") {
      drawShieldCanvas();
    } else if (state.activeTab === "cherenkov") {
      drawCherenkovConeCanvas(0);
    }
  }

  // --------------------------------------------------------------------------
  // 6. Tab 1: Multi-Layer Radiation Shielding Solver & Live Canvas
  // --------------------------------------------------------------------------
  const shieldParticles = [];
  const shieldFlashes = [];

  function resetShieldParticles() {
    shieldParticles.length = 0;
    shieldFlashes.length = 0;
  }

  function renderLayerList() {
    const container = document.getElementById("layerList");
    container.innerHTML = "";

    const matKeys = Object.keys(DATA.materials);
    state.layers.forEach((layer, idx) => {
      const style = getMatStyle(layer.material);
      const row = document.createElement("div");
      row.className = "layer-row";
      row.style.borderLeftColor = style.accent;

      const optionsHtml = matKeys
        .map((k) => {
          const m = DATA.materials[k];
          const label = state.lang === "zh" ? `${m.name_zh} (ρ=${m.density_g_cm3})` : `${m.name} (ρ=${m.density_g_cm3})`;
          return `<option value="${k}" ${k === layer.material ? "selected" : ""}>${label}</option>`;
        })
        .join("");

      row.innerHTML = `
        <div class="layer-top">
          <span class="layer-idx">L${idx + 1}</span>
          <select class="layer-mat-select" data-idx="${idx}">${optionsHtml}</select>
          <div class="layer-actions">
            <button class="mini-btn up" data-idx="${idx}" title="Move toward source">↑</button>
            <button class="mini-btn dn" data-idx="${idx}" title="Move toward detector">↓</button>
            <button class="mini-btn del" data-idx="${idx}" title="Remove layer">×</button>
          </div>
        </div>
        <div class="layer-bottom">
          <input type="range" class="layer-range" data-idx="${idx}" min="0" max="40" step="0.5" value="${layer.thicknessCm}" />
          <span class="layer-cm">${layer.thicknessCm.toFixed(1)} cm</span>
        </div>
      `;
      container.appendChild(row);
    });

    container.querySelectorAll(".layer-mat-select").forEach((sel) => {
      sel.addEventListener("change", (e) => {
        const i = Number(e.target.dataset.idx);
        state.layers[i].material = e.target.value;
        clearPresetActive();
        resetShieldParticles();
        renderLayerList();
        updateShieldPhysics();
      });
    });

    container.querySelectorAll(".layer-range").forEach((rng) => {
      rng.addEventListener("input", (e) => {
        const i = Number(e.target.dataset.idx);
        const val = parseFloat(e.target.value);
        state.layers[i].thicknessCm = val;
        e.target.parentElement.querySelector(".layer-cm").textContent = `${val.toFixed(1)} cm`;
        clearPresetActive();
        updateShieldPhysics();
      });
    });

    container.querySelectorAll(".mini-btn.up").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        const i = Number(e.currentTarget.dataset.idx);
        if (i > 0) {
          [state.layers[i - 1], state.layers[i]] = [state.layers[i], state.layers[i - 1]];
          clearPresetActive();
          resetShieldParticles();
          renderLayerList();
          updateShieldPhysics();
        }
      });
    });

    container.querySelectorAll(".mini-btn.dn").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        const i = Number(e.currentTarget.dataset.idx);
        if (i < state.layers.length - 1) {
          [state.layers[i + 1], state.layers[i]] = [state.layers[i], state.layers[i + 1]];
          clearPresetActive();
          resetShieldParticles();
          renderLayerList();
          updateShieldPhysics();
        }
      });
    });

    container.querySelectorAll(".mini-btn.del").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        const i = Number(e.currentTarget.dataset.idx);
        state.layers.splice(i, 1);
        clearPresetActive();
        resetShieldParticles();
        renderLayerList();
        updateShieldPhysics();
      });
    });

    const addBtn = document.getElementById("addLayerBtn");
    addBtn.disabled = state.layers.length >= 5;
  }

  function clearPresetActive() {
    document.querySelectorAll("#shieldPresets .preset-chip").forEach((c) => c.classList.remove("active"));
  }

  function updateShieldPhysics() {
    const activityGbq = Math.pow(10, state.activityLog);
    document.getElementById("activityVal").textContent =
      activityGbq >= 100 ? `${activityGbq.toFixed(0)} GBq` : `${activityGbq.toFixed(2)} GBq`;
    document.getElementById("distanceVal").textContent = `${state.distanceM.toFixed(2)} m`;
    document.getElementById("customEnergyVal").textContent = `${state.customEnergyMev.toFixed(2)} MeV`;

    const customWrap = document.getElementById("customEnergyWrap");
    customWrap.classList.toggle("hidden", state.isotopeKey !== "custom");

    if (state.isotopeKey === "custom") {
      document.getElementById("sourceLineTag").textContent = `${state.customEnergyMev.toFixed(2)} MeV γ`;
    } else {
      const iso = DATA.isotopes[state.isotopeKey];
      const topLines = iso.gamma_lines.slice(0, 2).map((l) => `${l[0].toFixed(2)}`).join(" / ");
      document.getElementById("sourceLineTag").textContent = `${topLines} MeV`;
    }

    const res = Physics.pointSourceDose({
      isotopeKey: state.isotopeKey,
      customEnergyMev: state.customEnergyMev,
      activityGbq,
      distanceM: state.distanceM,
      layers: state.layers,
      buildupMethod: state.buildupMethod,
    });
    state.shieldResult = res;

    document.getElementById("totalThickVal").textContent = `${res.primaryAtt.totalThick.toFixed(1)} cm`;
    document.getElementById("arealMassVal").textContent = `${res.primaryAtt.totalAreal.toFixed(0)} g/cm²`;

    // KPIs
    document.getElementById("kpiUnshielded").textContent = fmtDose(res.unshielded);
    document.getElementById("kpiShielded").textContent = fmtDose(res.shieldedBroad);
    document.getElementById("kpiShieldedSub").textContent =
      (state.lang === "zh" ? "未碰撞窄束: " : "Uncollided: ") + fmtDose(res.shieldedUnc);

    document.getElementById("kpiTransmission").textContent = fmtSci(res.transmission);
    const attF = res.transmission > 0 ? 1 / res.transmission : Infinity;
    document.getElementById("kpiAttenFactor").textContent =
      (state.lang === "zh" ? "衰减倍数: " : "Attenuation: ") + (attF > 1e5 ? attF.toExponential(1) : attF.toFixed(1)) + "×";

    document.getElementById("kpiBuildup").textContent = `×${res.effBuildup.toFixed(2)}`;
    document.getElementById("kpiMfp").textContent =
      (state.lang === "zh" ? "总光学厚度: " : "Optical depth: ") + `${res.effMfp.toFixed(2)} mfp`;

    if (res.primaryAtt.details.length > 0) {
      const mainLayer = [...res.primaryAtt.details].sort((a, b) => b.mfp - a.mfp)[0];
      const short = getMatStyle(mainLayer.material).short;
      document.getElementById("kpiHvl").textContent = `${mainLayer.hvlCm.toFixed(2)} cm (${short})`;
      document.getElementById("kpiTvl").textContent = `TVL (${short} @ ${res.primaryE.toFixed(2)} MeV): ${mainLayer.tvlCm.toFixed(2)} cm`;
    } else {
      document.getElementById("kpiHvl").textContent = "—";
      document.getElementById("kpiTvl").textContent = state.lang === "zh" ? "未添加屏蔽层" : "No shield slabs";
    }

    document.getElementById("kpiStayTime").textContent = fmtHours(res.stayHours);
    document.getElementById("kpiSafeDist").textContent =
      (state.lang === "zh" ? "r (2.5 μSv/h): " : "r (2.5 μSv/h): ") + `${res.safeDistM.toFixed(2)} m`;

    // Technical Zone Classification Tag (matches .zone-tag.zone-* in styles.css)
    const badge = document.getElementById("alaraBadge");
    badge.className = `zone-tag zone-${res.status.severity}`;
    badge.textContent = state.lang === "zh" ? res.status.zh : res.status.en;

    // Mechanism bar
    const pePct = res.fractions.photoelectric * 100;
    const coPct = res.fractions.compton * 100;
    const ppPct = res.fractions.pair * 100;
    document.getElementById("barPe").style.width = `${pePct.toFixed(1)}%`;
    document.getElementById("barCo").style.width = `${coPct.toFixed(1)}%`;
    document.getElementById("barPp").style.width = `${ppPct.toFixed(1)}%`;
    document.getElementById("pctPe").textContent = `${pePct.toFixed(1)}%`;
    document.getElementById("pctCo").textContent = `${coPct.toFixed(1)}%`;
    document.getElementById("pctPp").textContent = `${ppPct.toFixed(1)}%`;

    // Neutron assessment
    const nRes = res.neutrons;
    document.getElementById("neutronTransBadge").textContent = `T_fast: ${fmtSci(nRes.fastTrans)} · T_th: ${fmtSci(nRes.thermalTrans)}`;
    const advMap = {
      no_hydro: {
        en: "Hydrogenous layer < 5 cm: high-Z slabs attenuate γ efficiently, but fast neutrons lose < 2% energy per elastic Pb collision.",
        zh: "含氢慢化层不足 (< 5 cm)：高 Z 金属善挡 γ，但快中子在铅核弹性散射中单次仅损失 < 2% 能量。",
      },
      capture_gamma: {
        en: "Fast-neutron moderation present; add Borated PE (¹⁰B: 0.478 MeV) or outer steel/Pb to attenuate 2.22 MeV H(n,γ)D capture photons.",
        zh: "具备快中子慢化能力；建议加入含硼聚乙烯 (¹⁰B 仅放出 0.478 MeV 软 γ) 或外层钢/铅吸收 2.22 MeV 氢俘获光子。",
      },
      balanced: {
        en: "Composite γ + n stack: hydrogenous fast-neutron moderation, ¹⁰B thermal capture, and high-Z primary/capture-γ attenuation.",
        zh: "均衡 γ + 中子复合结构：含氢层快中子慢化、¹⁰B 热中子俘获与高 Z 金属原初/次级 γ 屏蔽协同工作。",
      },
    };
    document.getElementById("neutronAdvisory").textContent = advMap[nRes.code][state.lang];
  }

  function spawnShieldPhoton(geom) {
    const res = state.shieldResult;
    if (!res) return;
    const y0 = geom.beamTop + Math.random() * geom.beamH;
    const activeSlabs = geom.slabs;
    let outcome = "transmitted";
    let eventX = geom.detectorX;
    let eventKind = "none";
    let scatterVy = 0;

    // Sample physically weighted interaction across slabs using exact exp(-mfp) & τ/σ/κ fractions
    for (const slab of activeSlabs) {
      const pSurvive = Math.exp(-slab.mfp);
      if (Math.random() > pSurvive) {
        const u = Math.random();
        const fracInSlab = -Math.log(1 - u * (1 - pSurvive)) / Math.max(1e-6, slab.mfp);
        eventX = slab.x0 + Math.min(0.96, Math.max(0.04, fracInSlab)) * slab.w;
        const r = Math.random();
        if (r < slab.fractions.photoelectric) {
          outcome = "absorbed";
          eventKind = "pe";
        } else if (r < slab.fractions.photoelectric + slab.fractions.compton) {
          outcome = "scattered";
          eventKind = "co";
          scatterVy = (Math.random() > 0.5 ? 1 : -1) * (0.28 + Math.random() * 0.62);
        } else {
          outcome = "pair";
          eventKind = "pp";
        }
        break;
      }
    }

    shieldParticles.push({
      x: geom.sourceX + 16,
      y: y0,
      vx: 3.6 + Math.random() * 1.3,
      vy: 0,
      outcome,
      eventX,
      eventKind,
      scatterVy,
      triggered: false,
      trail: [],
    });
  }

  function drawShieldCanvas() {
    const canvas = document.getElementById("shieldCanvas");
    if (!canvas || state.activeTab !== "shield") return;
    const { ctx, w, h } = setupCanvasDpi(canvas);
    const res = state.shieldResult;
    if (!res) return;

    const pal = getPalette();

    // Archival canvas paper background + faint reticle grid
    ctx.fillStyle = pal.bg;
    ctx.fillRect(0, 0, w, h);

    ctx.strokeStyle = pal.grid;
    ctx.lineWidth = 1;
    for (let gx = 40; gx < w; gx += 40) {
      ctx.beginPath();
      ctx.moveTo(gx, 0);
      ctx.lineTo(gx, h);
      ctx.stroke();
    }
    for (let gy = 36; gy < h; gy += 36) {
      ctx.beginPath();
      ctx.moveTo(0, gy);
      ctx.lineTo(w, gy);
      ctx.stroke();
    }

    const sourceX = 68;
    const detectorX = w - 66;
    const chamberTop = 28;
    const chamberBottom = h - 78;
    const beamTop = chamberTop + 26;
    const beamH = chamberBottom - beamTop - 16;
    const slabAreaLeft = sourceX + 74;
    const slabAreaRight = detectorX - 72;
    const slabAreaW = Math.max(80, slabAreaRight - slabAreaLeft);

    // Visual slab rectangles proportional to thickness
    const activeDetails = res.primaryAtt.details.filter((d) => d.thicknessCm > 0);
    const totalCm = Math.max(1, activeDetails.reduce((s, d) => s + d.thicknessCm, 0));
    const maxDisplayW = Math.min(slabAreaW, Math.max(140, slabAreaW * Math.min(1, totalCm / 32)));
    const startSlabX = slabAreaLeft + (slabAreaW - maxDisplayW) * 0.5;

    const slabs = [];
    let curX = startSlabX;
    for (const d of activeDetails) {
      const sw = Math.max(24, (d.thicknessCm / totalCm) * maxDisplayW);
      slabs.push({ ...d, x0: curX, w: sw });
      curX += sw;
    }

    // Draw slabs with crisp engineering cross-section hatching
    for (const s of slabs) {
      const st = getMatStyle(s.material);
      const slabY = chamberTop + 10;
      const slabH = chamberBottom - chamberTop - 16;

      ctx.save();
      ctx.fillStyle = st.fill;
      ctx.fillRect(s.x0, slabY, s.w, slabH);

      // Diagonal architectural hatch
      ctx.beginPath();
      ctx.rect(s.x0, slabY, s.w, slabH);
      ctx.clip();
      ctx.strokeStyle = st.hatch;
      ctx.lineWidth = 1;
      for (let d = -200; d < s.w + 220; d += 11) {
        ctx.beginPath();
        ctx.moveTo(s.x0 + d, slabY);
        ctx.lineTo(s.x0 + d - 120, chamberBottom);
        ctx.stroke();
      }
      ctx.restore();

      // Slab border & top material accent bar
      ctx.strokeStyle = st.border;
      ctx.lineWidth = 1.4;
      ctx.strokeRect(s.x0, slabY, s.w, slabH);
      ctx.fillStyle = st.accent;
      ctx.fillRect(s.x0, slabY, s.w, 3);

      // Material label above slab
      const cx = s.x0 + s.w / 2;
      ctx.fillStyle = pal.ink;
      ctx.font = "700 10.6px 'JetBrains Mono', Consolas, monospace";
      ctx.textAlign = "center";
      ctx.fillText(`${st.short} ${s.thicknessCm.toFixed(1)}cm`, cx, chamberTop + 4);

      // Optical mfp pill inside bottom of slab
      if (s.w >= 42) {
        ctx.fillStyle = st.badgeBg;
        ctx.strokeStyle = pal.border;
        ctx.lineWidth = 0.8;
        ctx.fillRect(cx - 26, chamberBottom - 26, 52, 16);
        ctx.strokeRect(cx - 26, chamberBottom - 26, 52, 16);
        ctx.fillStyle = st.accent;
        ctx.font = "600 9.4px 'JetBrains Mono', Consolas, monospace";
        ctx.fillText(`${s.mfp.toFixed(1)} mfp`, cx, chamberBottom - 14.5);
      }
    }

    // Spawn & advance Monte-Carlo photon trajectories
    const geom = { sourceX, detectorX, beamTop, beamH, slabs };
    if (shieldParticles.length === 0) {
      for (let k = 0; k < 24; k++) {
        spawnShieldPhoton(geom);
        const p = shieldParticles[shieldParticles.length - 1];
        if (p) {
          const steps = Math.floor(Math.random() * 58);
          for (let s = 0; s < steps; s++) {
            p.trail.push([p.x, p.y]);
            if (p.trail.length > 10) p.trail.shift();
            p.x += p.vx;
            p.y += p.vy;
            if (!p.triggered && p.outcome !== "transmitted" && p.x >= p.eventX) {
              p.triggered = true;
              if (p.eventKind === "co") {
                p.vy = p.scatterVy * p.vx;
                p.vx *= 0.82;
              } else {
                p.x = p.eventX;
                break;
              }
            }
          }
        }
      }
    }
    if (shieldParticles.length < 32 && Math.random() < 0.48) {
      spawnShieldPhoton(geom);
    }

    for (let i = shieldParticles.length - 1; i >= 0; i--) {
      const p = shieldParticles[i];
      p.trail.push([p.x, p.y]);
      if (p.trail.length > 10) p.trail.shift();

      p.x += p.vx;
      p.y += p.vy;

      if (!p.triggered && p.outcome !== "transmitted" && p.x >= p.eventX) {
        p.triggered = true;
        if (p.eventKind === "pe") {
          shieldFlashes.push({ x: p.x, y: p.y, r: 2, kind: "pe", life: 1.0 });
          shieldParticles.splice(i, 1);
          continue;
        } else if (p.eventKind === "co") {
          shieldFlashes.push({ x: p.x, y: p.y, r: 2, kind: "co", life: 1.0 });
          p.vy = p.scatterVy * p.vx;
          p.vx *= 0.82;
        } else if (p.eventKind === "pp") {
          shieldFlashes.push({ x: p.x, y: p.y, r: 3, kind: "pp", life: 1.0 });
          shieldParticles.splice(i, 1);
          continue;
        }
      }

      // Draw crisp trajectory matching legend swatches (Terracotta incident, Prussian Compton)
      const col = p.triggered && p.eventKind === "co" ? pal.prussian : pal.terracotta;
      ctx.strokeStyle = col;
      ctx.lineWidth = p.triggered ? 1.45 : 1.75;
      ctx.globalAlpha = p.triggered ? 0.78 : 0.88;
      ctx.beginPath();
      for (let k = 0; k < p.trail.length; k++) {
        if (k === 0) ctx.moveTo(p.trail[k][0], p.trail[k][1]);
        else ctx.lineTo(p.trail[k][0], p.trail[k][1]);
      }
      ctx.lineTo(p.x, p.y);
      ctx.stroke();

      ctx.fillStyle = col;
      ctx.beginPath();
      ctx.arc(p.x, p.y, 1.85, 0, Math.PI * 2);
      ctx.fill();
      ctx.globalAlpha = 1;

      if (p.x >= detectorX - 14 || p.y < chamberTop + 10 || p.y > chamberBottom - 6) {
        shieldParticles.splice(i, 1);
      }
    }

    // Draw interaction event markers (Violet = PE, Prussian = Compton, Pine = Pair V-fork)
    for (let i = shieldFlashes.length - 1; i >= 0; i--) {
      const f = shieldFlashes[i];
      f.r += 0.8;
      f.life -= 0.055;
      if (f.life <= 0) {
        shieldFlashes.splice(i, 1);
        continue;
      }
      const fCol = f.kind === "pe" ? pal.violet : f.kind === "co" ? pal.prussian : pal.pine;
      ctx.save();
      ctx.strokeStyle = fCol;
      ctx.globalAlpha = f.life;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
      ctx.stroke();
      if (f.kind === "pp") {
        ctx.beginPath();
        ctx.moveTo(f.x, f.y);
        ctx.lineTo(f.x + f.r * 1.15, f.y - f.r * 0.72);
        ctx.moveTo(f.x, f.y);
        ctx.lineTo(f.x + f.r * 1.15, f.y + f.r * 0.72);
        ctx.stroke();
      }
      ctx.restore();
    }

    // Draw Point Source Schematic (left) — clean technical symbol, zero neon halo
    const srcCy = (chamberTop + chamberBottom) / 2;
    ctx.fillStyle = pal.terracottaSoft;
    ctx.beginPath();
    ctx.arc(sourceX, srcCy, 16, 0, Math.PI * 2);
    ctx.fill();

    ctx.strokeStyle = pal.terracotta;
    ctx.lineWidth = 1.2;
    ctx.beginPath();
    ctx.arc(sourceX, srcCy, 16, 0, Math.PI * 2);
    ctx.stroke();

    // Precision crosshair ticks
    ctx.beginPath();
    ctx.moveTo(sourceX - 21, srcCy);
    ctx.lineTo(sourceX - 11, srcCy);
    ctx.moveTo(sourceX + 11, srcCy);
    ctx.lineTo(sourceX + 21, srcCy);
    ctx.moveTo(sourceX, srcCy - 21);
    ctx.lineTo(sourceX, srcCy - 11);
    ctx.moveTo(sourceX, srcCy + 11);
    ctx.lineTo(sourceX, srcCy + 21);
    ctx.stroke();

    ctx.fillStyle = pal.terracotta;
    ctx.beginPath();
    ctx.arc(sourceX, srcCy, 6.5, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = pal.bg;
    ctx.beginPath();
    ctx.arc(sourceX, srcCy, 2.2, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = pal.ink;
    ctx.font = "700 10.8px 'JetBrains Mono', Consolas, monospace";
    ctx.textAlign = "center";
    const srcName = state.isotopeKey === "custom" ? `${state.customEnergyMev.toFixed(1)} MeV` : DATA.isotopes[state.isotopeKey].symbol;
    ctx.fillText(srcName, sourceX, srcCy + 34);
    ctx.fillStyle = pal.muted;
    ctx.font = "600 9.5px 'JetBrains Mono', Consolas, monospace";
    ctx.fillText(`r = ${state.distanceM.toFixed(1)} m`, sourceX, srcCy + 47);

    // Draw ICRP-74 Dose Receptor Probe (right) — crisp schematic ion chamber
    const sevColor =
      res.status.severity === "safe"
        ? pal.pine
        : res.status.severity === "caution"
          ? pal.prussian
          : res.status.severity === "warning"
            ? pal.terracotta
            : pal.crimson;

    ctx.fillStyle = pal.stripBg;
    ctx.strokeStyle = sevColor;
    ctx.lineWidth = 1.7;
    ctx.beginPath();
    if (typeof ctx.roundRect === "function") {
      ctx.roundRect(detectorX - 16, srcCy - 40, 34, 80, 5);
    } else {
      ctx.rect(detectorX - 16, srcCy - 40, 34, 80);
    }
    ctx.fill();
    ctx.stroke();

    // Matte detector entrance window
    ctx.fillStyle = sevColor;
    ctx.globalAlpha = 0.24;
    ctx.fillRect(detectorX - 12, srcCy - 32, 7, 64);
    ctx.globalAlpha = 1;
    ctx.strokeStyle = sevColor;
    ctx.lineWidth = 1;
    ctx.strokeRect(detectorX - 12, srcCy - 32, 7, 64);

    ctx.fillStyle = pal.secondary;
    ctx.font = "700 10px 'JetBrains Mono', Consolas, monospace";
    ctx.textAlign = "center";
    ctx.fillText("ICRP-74", detectorX + 1, srcCy - 47);
    ctx.fillStyle = sevColor;
    ctx.fillText(fmtDose(res.shieldedBroad), detectorX - 2, srcCy + 55);

    // Bottom Strip: Log10 Depth-Transmission Profile across the slab stack
    const stripY = h - 62;
    const stripH = 48;
    const stripX = 54;
    const stripW = w - 108;
    ctx.fillStyle = pal.stripBg;
    ctx.strokeStyle = pal.border;
    ctx.lineWidth = 1;
    ctx.fillRect(stripX, stripY, stripW, stripH);
    ctx.strokeRect(stripX, stripY, stripW, stripH);

    // Mid-decade reference line (10^-3)
    const midStripY = stripY + stripH * 0.5;
    ctx.strokeStyle = pal.grid;
    ctx.beginPath();
    ctx.moveTo(stripX, midStripY);
    ctx.lineTo(stripX + stripW, midStripY);
    ctx.stroke();

    // Compute profile across 45 steps
    const steps = 45;
    const minLog = -6;
    const ptsBroad = [];
    const ptsUnc = [];
    const ptsN = [];
    const activeL = state.layers.filter((l) => l.thicknessCm > 0);
    const totD = activeL.reduce((s, l) => s + l.thicknessCm, 0);

    for (let sIdx = 0; sIdx <= steps; sIdx++) {
      const targetD = (sIdx / steps) * totD;
      const partial = [];
      let rem = targetD;
      for (const l of activeL) {
        if (rem <= 0) break;
        const take = Math.min(l.thicknessCm, rem);
        partial.push({ material: l.material, thicknessCm: take });
        rem -= take;
      }
      const a = Physics.attenuatePhotons(partial, res.primaryE, state.buildupMethod);
      const n = Physics.attenuateNeutrons(partial);
      const px = stripX + (sIdx / steps) * stripW;
      const mapY = (val) => {
        const lg = Math.max(minLog, Math.min(0, Math.log10(Math.max(1e-12, val))));
        return stripY + 6 + (1 - (lg - minLog) / (0 - minLog)) * (stripH - 12);
      };
      ptsBroad.push([px, mapY(a.total)]);
      ptsUnc.push([px, mapY(a.uncollided)]);
      ptsN.push([px, mapY(n.fastTrans)]);
    }

    const drawMiniLine = (pts, col, width, dash) => {
      ctx.save();
      ctx.strokeStyle = col;
      ctx.lineWidth = width;
      if (dash) ctx.setLineDash(dash);
      ctx.beginPath();
      pts.forEach((pt, idx) => (idx === 0 ? ctx.moveTo(pt[0], pt[1]) : ctx.lineTo(pt[0], pt[1])));
      ctx.stroke();
      ctx.restore();
    };

    drawMiniLine(ptsUnc, pal.slate, 1.4, [4, 3]);
    drawMiniLine(ptsN, pal.pine, 1.7, null);
    drawMiniLine(ptsBroad, pal.terracotta, 1.9, null);

    ctx.fillStyle = pal.muted;
    ctx.font = "600 9.4px 'JetBrains Mono', Consolas, monospace";
    ctx.textAlign = "right";
    ctx.fillText("10⁰", stripX - 6, stripY + 11);
    ctx.fillText("10⁻⁶", stripX - 6, stripY + stripH - 3);

    ctx.fillStyle = pal.terracotta;
    ctx.fillText("γ Broad", stripX + stripW - 110, stripY + 13);
    ctx.fillStyle = pal.pine;
    ctx.fillText("Fast n", stripX + stripW - 56, stripY + 13);
    ctx.fillStyle = pal.slate;
    ctx.fillText("e⁻μx", stripX + stripW - 6, stripY + 13);
  }

  // --------------------------------------------------------------------------
  // 7. Tab 2: Cherenkov Radiation & Frank-Tamm Lab Canvases
  // --------------------------------------------------------------------------
  let cherPhase = 0;

  function updateCherenkovUI() {
    const m = Physics.cherenkovMetrics(state.ekMev, state.refractiveIndex);
    document.getElementById("ekVal").textContent = `${state.ekMev.toFixed(2)} MeV`;
    document.getElementById("nVal").textContent = state.refractiveIndex.toFixed(3);
    document.getElementById("ethMarkerLabel").textContent = `E_th = ${m.eth.toFixed(3)} MeV`;

    document.getElementById("cherGamma").textContent = m.gamma.toFixed(4);
    document.getElementById("cherBeta").textContent = `${m.beta.toFixed(4)} c`;
    document.getElementById("cherVp").textContent = `${m.vpRatio.toFixed(4)} c`;
    document.getElementById("cherEth").textContent = `${m.eth.toFixed(4)} MeV`;
    document.getElementById("cherAngle").textContent = m.above ? `${m.thetaDeg.toFixed(2)}°` : "0.00° (None)";
    document.getElementById("cherYield").textContent = `${m.photonsPerCm.toFixed(1)} ph/cm`;
    document.getElementById("cherEnergy").textContent = `${m.energyEvPerCm.toFixed(1)} eV/cm`;

    const badge = document.getElementById("cherStatusBadge");
    if (m.above) {
      badge.className = "zone-tag zone-safe";
      badge.textContent = state.lang === "zh" ? "v > c/n · 满足阈值" : "v > c/n · Active";
      document.getElementById("coneFormulaTag").textContent = `θ_c = arccos(1/(nβ)) = ${m.thetaDeg.toFixed(1)}°`;
    } else {
      badge.className = "zone-tag zone-warning";
      badge.textContent = state.lang === "zh" ? "v ≤ c/n · 低于阈值" : "v ≤ c/n · Sub-Threshold";
      document.getElementById("coneFormulaTag").textContent = `β = ${m.beta.toFixed(3)} ≤ 1/n = ${m.vpRatio.toFixed(3)}`;
    }

    // Matte archival optical band swatch (zero neon glow)
    const core = document.getElementById("poolSwatchCore");
    const titleEl = document.getElementById("poolSwatchTitle");
    const descEl = document.getElementById("poolSwatchDesc");
    const intensity = Math.min(1.0, m.photonsPerCm / 260);
    core.style.boxShadow = "none";
    if (m.above) {
      const r = Math.round(18 + 20 * intensity);
      const g = Math.round(59 + 46 * intensity);
      const b = Math.round(93 + 82 * intensity);
      core.style.background = `rgb(${r}, ${g}, ${b})`;
      titleEl.textContent = t("cher.glowCaption");
      descEl.textContent =
        state.lang === "zh"
          ? "400 / 700 nm: 光子数 3.06× · 辐射能流 5.36×"
          : "400 / 700 nm: 3.06× count · 5.36× power";
    } else {
      core.style.background = state.theme === "dark" ? "#262B35" : "#E2DFD7";
      titleEl.textContent = t("cher.glowOff");
      descEl.textContent =
        state.lang === "zh"
          ? `0 ph/cm (E_k ≤ ${m.eth.toFixed(3)} MeV)`
          : `0 ph/cm (E_k ≤ ${m.eth.toFixed(3)} MeV)`;
    }

    drawFrankTammSpectrum();
  }

  function drawCherenkovConeCanvas(dtSec) {
    const canvas = document.getElementById("cherenkovConeCanvas");
    if (!canvas || state.activeTab !== "cherenkov") return;
    const { ctx, w, h } = setupCanvasDpi(canvas);
    const m = Physics.cherenkovMetrics(state.ekMev, state.refractiveIndex);
    const pal = getPalette();

    if (state.cherRunning) {
      cherPhase = (cherPhase + dtSec * 0.24) % 1.0;
    }

    // Crisp archival paper (or matte slate dark) background
    ctx.fillStyle = pal.bg;
    ctx.fillRect(0, 0, w, h);

    // Subtle measurement reticle
    ctx.strokeStyle = pal.grid;
    ctx.lineWidth = 1;
    for (let x = 48; x < w; x += 48) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, h);
      ctx.stroke();
    }
    for (let y = 40; y < h; y += 40) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }

    const cy = h * 0.50;
    const startX = 72;
    const endX = w - 60;
    const span = endX - startX;
    const ex = startX + (0.18 + 0.78 * cherPhase) * span;
    const ratio = 1.0 / (state.refractiveIndex * Math.max(0.05, m.beta)); // (c/n) / v

    // Superluminal Cherenkov cone translucent wedge fill (Prussian Blue tint)
    if (m.above) {
      const alpha = Math.asin(Math.min(0.9999, ratio));
      const backLen = ex - startX + 40;
      const dy = backLen * Math.tan(alpha);

      const coneGrad = ctx.createLinearGradient(ex, cy, ex - backLen, cy);
      coneGrad.addColorStop(0, pal.prussianSoft);
      coneGrad.addColorStop(0.55, pal.prussianMid);
      coneGrad.addColorStop(1, pal.prussianTrack);
      ctx.fillStyle = coneGrad;
      ctx.beginPath();
      ctx.moveTo(ex, cy);
      ctx.lineTo(ex - backLen, cy - dy);
      ctx.lineTo(ex - backLen, cy + dy);
      ctx.closePath();
      ctx.fill();
    }

    // Huygens spherical wavelets emitted along electron track
    const nWavelets = 11;
    const spacing = Math.min(48, (span * 0.75) / nWavelets);
    const [wr, wg, wb] = m.above ? pal.waveletBase : pal.waveletSub;
    for (let i = 1; i <= nWavelets; i++) {
      const emitX = ex - i * spacing;
      if (emitX < startX - 40) continue;
      const dx = ex - emitX;
      const r = dx * ratio;
      const fade = Math.max(0.12, 1 - i / (nWavelets + 1));

      ctx.strokeStyle = `rgba(${wr}, ${wg}, ${wb}, ${(0.18 + 0.44 * fade).toFixed(2)})`;
      ctx.lineWidth = 1.25;
      ctx.beginPath();
      ctx.arc(emitX, cy, r, 0, Math.PI * 2);
      ctx.stroke();

      ctx.fillStyle = `rgba(${wr}, ${wg}, ${wb}, 0.55)`;
      ctx.beginPath();
      ctx.arc(emitX, cy, 2.0, 0, Math.PI * 2);
      ctx.fill();
    }

    // Coherent tangent Mach shockwave lines + wave normal vector k
    if (m.above) {
      const alpha = Math.asin(Math.min(0.9999, ratio));
      const backLen = ex - startX + 40;
      const dy = backLen * Math.tan(alpha);

      ctx.strokeStyle = pal.prussian;
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      ctx.moveTo(ex, cy);
      ctx.lineTo(ex - backLen, cy - dy);
      ctx.moveTo(ex, cy);
      ctx.lineTo(ex - backLen, cy + dy);
      ctx.stroke();

      // Wave normal vector k at angle theta_c from forward velocity vector
      const kx0 = ex - Math.min(138, (ex - startX) * 0.55);
      const kLen = 82;
      const kx1 = kx0 + kLen * Math.cos(m.thetaRad);
      const ky1 = cy - kLen * Math.sin(m.thetaRad);

      ctx.strokeStyle = pal.ink;
      ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.moveTo(kx0, cy);
      ctx.lineTo(kx1, ky1);
      ctx.stroke();

      // Crisp geometric arrowhead on k
      const headLen = 8;
      const ang = -m.thetaRad;
      ctx.fillStyle = pal.ink;
      ctx.beginPath();
      ctx.moveTo(kx1, ky1);
      ctx.lineTo(kx1 - headLen * Math.cos(ang - 0.35), ky1 - headLen * Math.sin(ang - 0.35));
      ctx.lineTo(kx1 - headLen * Math.cos(ang + 0.35), ky1 - headLen * Math.sin(ang + 0.35));
      ctx.closePath();
      ctx.fill();

      // Angle arc theta_c
      ctx.strokeStyle = pal.terracotta;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      ctx.arc(kx0, cy, 34, -m.thetaRad, 0);
      ctx.stroke();

      ctx.fillStyle = pal.terracotta;
      ctx.font = "700 11px 'JetBrains Mono', Consolas, monospace";
      ctx.textAlign = "left";
      ctx.fillText(`θc = ${m.thetaDeg.toFixed(1)}°`, kx0 + 40, cy - 10);
      ctx.fillStyle = pal.ink;
      ctx.fillText("k (Cherenkov γ)", kx1 + 7, ky1 + 4);
    } else {
      ctx.fillStyle = pal.terracotta;
      ctx.font = "700 11.8px 'JetBrains Mono', Consolas, monospace";
      ctx.textAlign = "center";
      const msg =
        state.lang === "zh"
          ? `低于切伦科夫阈值 (E_k < ${m.eth.toFixed(3)} MeV) — 球面子波超前于电子，无相干马赫锥`
          : `Sub-Threshold (E_k < ${m.eth.toFixed(3)} MeV) — Spherical wavelets outrun e⁻; no coherent Mach cone`;
      ctx.fillText(msg, w / 2, 28);
    }

    // Electron trajectory axis & crisp particle marker
    ctx.save();
    ctx.strokeStyle = pal.terracotta;
    ctx.setLineDash([5, 4]);
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(startX - 24, cy);
    ctx.lineTo(ex, cy);
    ctx.stroke();
    ctx.restore();

    ctx.fillStyle = pal.terracottaSoft;
    ctx.beginPath();
    ctx.arc(ex, cy, 11, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = pal.terracotta;
    ctx.strokeStyle = pal.bg;
    ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.arc(ex, cy, 4.8, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

    // Bottom technical telemetry strip inside canvas
    ctx.fillStyle = pal.stripBg;
    ctx.fillRect(0, h - 28, w, 28);
    ctx.strokeStyle = pal.border;
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(0, h - 28);
    ctx.lineTo(w, h - 28);
    ctx.stroke();

    ctx.fillStyle = pal.secondary;
    ctx.font = "600 10.6px 'JetBrains Mono', Consolas, monospace";
    ctx.textAlign = "left";
    ctx.fillText(`e⁻: E_k = ${state.ekMev.toFixed(2)} MeV · β = ${m.beta.toFixed(4)} · c/n = ${m.vpRatio.toFixed(4)}`, 14, h - 10);
    ctx.textAlign = "right";
    ctx.fillStyle = m.above ? pal.prussian : pal.terracotta;
    ctx.fillText(m.above ? `Yield: ${m.photonsPerCm.toFixed(1)} visible ph/cm` : "Yield: 0.0 ph/cm", w - 14, h - 10);
  }

  function drawFrankTammSpectrum() {
    const canvas = document.getElementById("frankTammCanvas");
    if (!canvas) return;
    const { ctx, w, h } = setupCanvasDpi(canvas);
    const m = Physics.cherenkovMetrics(state.ekMev, state.refractiveIndex);
    const pal = getPalette();

    ctx.fillStyle = pal.bg;
    ctx.fillRect(0, 0, w, h);

    const padL = 56, padR = 24, padT = 20, padB = 42;
    const pw = Math.max(60, w - padL - padR);
    const ph = Math.max(60, h - padT - padB);
    const lMin = 380, lMax = 700;

    // Reference max at 380 nm for beta -> 1 in current medium so curve scales smoothly with E_k
    const maxSin2 = Math.max(0.08, 1 - 1 / (state.refractiveIndex * state.refractiveIndex));
    const yMax = ((2 * Math.PI * DATA.constants.alpha_fine * maxSin2 * 1e7) / (380 * 380)) * 1.15;

    const sx = (lam) => padL + ((lam - lMin) / (lMax - lMin)) * pw;
    const sy = (val) => padT + (1 - val / yMax) * ph;

    // Plot interior subtle tint
    ctx.fillStyle = pal.stripBg;
    ctx.fillRect(padL, padT, pw, ph);

    // Grid & ticks
    ctx.strokeStyle = pal.grid;
    ctx.lineWidth = 1;
    for (let lam = 400; lam <= 700; lam += 50) {
      const gx = sx(lam);
      ctx.beginPath();
      ctx.moveTo(gx, padT);
      ctx.lineTo(gx, padT + ph);
      ctx.stroke();
      ctx.fillStyle = pal.muted;
      ctx.font = "600 10px 'JetBrains Mono', Consolas, monospace";
      ctx.textAlign = "center";
      ctx.fillText(`${lam} nm`, gx, padT + ph + 26);
    }

    for (let i = 0; i <= 4; i++) {
      const yv = (yMax * i) / 4;
      const gy = sy(yv);
      ctx.beginPath();
      ctx.moveTo(padL, gy);
      ctx.lineTo(padL + pw, gy);
      ctx.stroke();
      ctx.fillStyle = pal.muted;
      ctx.font = "600 9.8px 'JetBrains Mono', Consolas, monospace";
      ctx.textAlign = "right";
      ctx.fillText(yv.toFixed(2), padL - 8, gy + 3.5);
    }

    // Physical visible wavelength strip below x-axis
    const rainbowGrad = ctx.createLinearGradient(padL, 0, padL + pw, 0);
    for (let lam = lMin; lam <= lMax; lam += 16) {
      const [r, g, b] = wavelengthToRgb(lam);
      rainbowGrad.addColorStop((lam - lMin) / (lMax - lMin), `rgb(${r},${g},${b})`);
    }
    ctx.fillStyle = rainbowGrad;
    ctx.fillRect(padL, padT + ph + 3, pw, 6);

    // Frank-Tamm curves
    if (m.above) {
      const fillGrad = ctx.createLinearGradient(padL, 0, padL + pw, 0);
      for (let lam = lMin; lam <= lMax; lam += 16) {
        const [r, g, b] = wavelengthToRgb(lam);
        fillGrad.addColorStop((lam - lMin) / (lMax - lMin), `rgba(${r},${g},${b},${pal.specFillAlpha})`);
      }

      ctx.beginPath();
      ctx.moveTo(sx(lMin), padT + ph);
      for (let lam = lMin; lam <= lMax; lam += 2) {
        const ft = Physics.frankTammAt(lam, state.ekMev, state.refractiveIndex);
        ctx.lineTo(sx(lam), sy(ft.dn));
      }
      ctx.lineTo(sx(lMax), padT + ph);
      ctx.closePath();
      ctx.fillStyle = fillGrad;
      ctx.fill();

      // Solid photon count curve (~ 1/lambda^2) in Prussian Blue
      ctx.strokeStyle = pal.prussian;
      ctx.lineWidth = 2.2;
      ctx.beginPath();
      for (let lam = lMin; lam <= lMax; lam += 2) {
        const ft = Physics.frankTammAt(lam, state.ekMev, state.refractiveIndex);
        if (lam === lMin) ctx.moveTo(sx(lam), sy(ft.dn));
        else ctx.lineTo(sx(lam), sy(ft.dn));
      }
      ctx.stroke();

      // Dashed scaled spectral energy density (~ 1/lambda^3, normalized at 500 nm) in Terracotta
      const ref500 = Physics.frankTammAt(500, state.ekMev, state.refractiveIndex);
      const scaleE = ref500.de > 0 ? ref500.dn / ref500.de : 0;
      ctx.save();
      ctx.strokeStyle = pal.terracotta;
      ctx.lineWidth = 1.75;
      ctx.setLineDash([5, 4]);
      ctx.beginPath();
      for (let lam = lMin; lam <= lMax; lam += 2) {
        const ft = Physics.frankTammAt(lam, state.ekMev, state.refractiveIndex);
        const yPlot = Math.min(yMax, ft.de * scaleE);
        if (lam === lMin) ctx.moveTo(sx(lam), sy(yPlot));
        else ctx.lineTo(sx(lam), sy(yPlot));
      }
      ctx.stroke();
      ctx.restore();
    } else {
      ctx.fillStyle = pal.muted;
      ctx.font = "600 11.5px 'JetBrains Mono', Consolas, monospace";
      ctx.textAlign = "center";
      ctx.fillText("d²N / (dx dλ) = 0  (Sub-Threshold)", padL + pw / 2, padT + ph / 2);
    }

    // Crisp plot border (Physical Review style)
    ctx.strokeStyle = pal.axis;
    ctx.lineWidth = 1.1;
    ctx.strokeRect(padL, padT, pw, ph);

    // Legend inside top-right
    const legX = padL + pw - 208;
    const legY = padT + 8;
    ctx.fillStyle = pal.bg;
    ctx.strokeStyle = pal.border;
    ctx.lineWidth = 1;
    ctx.fillRect(legX, legY, 198, 44);
    ctx.strokeRect(legX, legY, 198, 44);

    ctx.strokeStyle = pal.prussian;
    ctx.lineWidth = 2.1;
    ctx.beginPath();
    ctx.moveTo(legX + 12, legY + 14);
    ctx.lineTo(legX + 36, legY + 14);
    ctx.stroke();
    ctx.fillStyle = pal.ink;
    ctx.font = "600 10.2px 'JetBrains Mono', Consolas, monospace";
    ctx.textAlign = "left";
    ctx.fillText("Photon Count (∝ 1/λ²)", legX + 43, legY + 18);

    ctx.save();
    ctx.strokeStyle = pal.terracotta;
    ctx.lineWidth = 1.7;
    ctx.setLineDash([4, 3]);
    ctx.beginPath();
    ctx.moveTo(legX + 12, legY + 32);
    ctx.lineTo(legX + 36, legY + 32);
    ctx.stroke();
    ctx.restore();
    ctx.fillStyle = pal.terracotta;
    ctx.fillText("Energy Density (∝ 1/λ³)", legX + 43, legY + 36);

    // Interactive Hover Reticle
    if (state.hoverLamNm !== null && state.hoverLamNm >= lMin && state.hoverLamNm <= lMax) {
      const lam = state.hoverLamNm;
      const hx = sx(lam);
      const ft = Physics.frankTammAt(lam, state.ekMev, state.refractiveIndex);
      const [r, g, b] = wavelengthToRgb(lam);

      ctx.strokeStyle = pal.secondary;
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      ctx.moveTo(hx, padT);
      ctx.lineTo(hx, padT + ph);
      ctx.stroke();

      if (m.above) {
        ctx.fillStyle = `rgb(${r},${g},${b})`;
        ctx.beginPath();
        ctx.arc(hx, sy(ft.dn), 4.5, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = pal.ink;
        ctx.lineWidth = 1.3;
        ctx.stroke();
      }
      const ev = DATA.constants.hc_ev_nm / lam;
      document.getElementById("specHoverReadout").textContent =
        `λ=${lam.toFixed(0)} nm (${ev.toFixed(2)} eV) · ${ft.dn.toFixed(3)} ph/(cm·nm)`;
    }

    // Y-axis label
    ctx.save();
    ctx.translate(15, padT + ph / 2);
    ctx.rotate(-Math.PI / 2);
    ctx.fillStyle = pal.secondary;
    ctx.font = "600 10.2px 'JetBrains Mono', Consolas, monospace";
    ctx.textAlign = "center";
    ctx.fillText("ph / (cm · nm)", 0, 0);
    ctx.restore();
  }

  // --------------------------------------------------------------------------
  // 8. Tab 3: 7-Chapter Illustrated Monograph & KaTeX Reader
  // --------------------------------------------------------------------------
  function renderChapterList() {
    const ul = document.getElementById("chapterList");
    ul.innerHTML = "";
    const q = state.searchQuery.trim().toLowerCase();

    NOTES.forEach((ch, idx) => {
      const hay = `${ch.title_en} ${ch.title_zh} ${ch.tag_en} ${ch.tag_zh} ${ch.markdown}`.toLowerCase();
      if (q && !hay.includes(q)) return;

      const li = document.createElement("li");
      li.className = `chapter-item ${idx === state.activeChapterIdx ? "active" : ""}`;
      li.innerHTML = `
        <div class="ch-head">
          <span class="ch-num">CH.${ch.num}</span>
          <span class="ch-tag">${state.lang === "zh" ? ch.tag_zh : ch.tag_en}</span>
        </div>
        <div class="ch-title">${state.lang === "zh" ? ch.title_zh : ch.title_en}</div>
      `;
      li.addEventListener("click", () => {
        state.activeChapterIdx = idx;
        renderChapterList();
        renderActiveChapter();
      });
      ul.appendChild(li);
    });
  }

  function renderMathSafeMarkdown(mdText) {
    // Protect display math ($$...$$) and inline math ($...$) before marked.parse()
    // so underscores & asterisks inside LaTeX never turn into <em> tags
    const tokens = [];
    const protect = (match) => {
      const idx = tokens.length;
      tokens.push(match);
      return `@@MATH_TOKEN_${idx}@@`;
    };

    const codeTokens = [];
    let safe = mdText.replace(/```[\s\S]*?```/g, (m) => {
      const idx = codeTokens.length;
      codeTokens.push(m);
      return `@@CODE_TOKEN_${idx}@@`;
    });

    safe = safe.replace(/\$\$[\s\S]*?\$\$/g, protect);
    safe = safe.replace(/\$(?!\s)(?:\\.|[^$\n\\])+?(?<!\s)\$/g, protect);

    safe = safe.replace(/@@CODE_TOKEN_(\d+)@@/g, (_, i) => codeTokens[Number(i)]);
    let html = window.marked ? window.marked.parse(safe, { gfm: true, breaks: false }) : safe;
    html = html.replace(/@@MATH_TOKEN_(\d+)@@/g, (_, i) => tokens[Number(i)]);
    return html;
  }

  function renderActiveChapter() {
    const ch = NOTES[state.activeChapterIdx];
    if (!ch) return;
    const body = document.getElementById("markdownBody");
    const mdSource = state.lang === "zh" && ch.markdownZh ? ch.markdownZh : (ch.markdownEn || ch.markdown);
    body.innerHTML = renderMathSafeMarkdown(mdSource);

    if (typeof window.renderMathInElement === "function") {
      window.renderMathInElement(body, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false },
        ],
        throwOnError: false,
      });
    }

    document.getElementById("readerMetaBadge").textContent =
      state.lang === "zh" ? `第 ${ch.num} 章 · ${ch.tag_zh}` : `CHAPTER ${ch.num} · ${ch.tag_en}`;
    document.getElementById("prevChapterBtn").disabled = state.activeChapterIdx === 0;
    document.getElementById("nextChapterBtn").disabled = state.activeChapterIdx >= NOTES.length - 1;
  }

  // --------------------------------------------------------------------------
  // 9. Event Wiring & Animation Loop
  // --------------------------------------------------------------------------
  function applyShieldPreset(presetKey) {
    const p = SHIELD_PRESETS[presetKey];
    if (!p) return;
    state.isotopeKey = p.isotopeKey;
    state.customEnergyMev = p.customEnergyMev;
    state.activityLog = p.activityLog;
    state.distanceM = p.distanceM;
    state.buildupMethod = p.buildupMethod;
    state.layers = p.layers.map((l) => ({ ...l }));

    document.getElementById("isotopeSelect").value = state.isotopeKey;
    document.getElementById("customEnergySlider").value = state.customEnergyMev;
    document.getElementById("activitySlider").value = state.activityLog;
    document.getElementById("distanceSlider").value = state.distanceM;
    document.getElementById("buildupMethod").value = state.buildupMethod;

    document.querySelectorAll("#shieldPresets .preset-chip").forEach((c) => {
      c.classList.toggle("active", c.dataset.preset === presetKey);
    });

    resetShieldParticles();
    renderLayerList();
    updateShieldPhysics();
  }

  function bindEvents() {
    // Tabs
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.dataset.tab;
        state.activeTab = target;
        document.querySelectorAll(".tab-btn").forEach((b) => {
          b.classList.toggle("active", b.dataset.tab === target);
          b.setAttribute("aria-selected", String(b.dataset.tab === target));
        });
        document.querySelectorAll(".tab-panel").forEach((p) => {
          p.classList.toggle("active", p.id === `panel-${target}`);
        });
        if (target === "cherenkov") {
          requestAnimationFrame(() => {
            drawCherenkovConeCanvas(0);
            drawFrankTammSpectrum();
          });
        } else if (target === "shield") {
          requestAnimationFrame(() => drawShieldCanvas());
        }
      });
    });

    // Lang & Theme toggles
    document.getElementById("langToggle").addEventListener("click", () => {
      state.lang = state.lang === "en" ? "zh" : "en";
      applyThemeAndLang();
      renderActiveChapter();
    });

    document.getElementById("themeToggle").addEventListener("click", () => {
      state.theme = state.theme === "dark" ? "light" : "dark";
      applyThemeAndLang();
    });

    // Tab 1 controls
    document.querySelectorAll("#shieldPresets .preset-chip").forEach((chip) => {
      chip.addEventListener("click", () => applyShieldPreset(chip.dataset.preset));
    });

    document.getElementById("isotopeSelect").addEventListener("change", (e) => {
      state.isotopeKey = e.target.value;
      clearPresetActive();
      resetShieldParticles();
      updateShieldPhysics();
    });

    document.getElementById("customEnergySlider").addEventListener("input", (e) => {
      state.customEnergyMev = parseFloat(e.target.value);
      updateShieldPhysics();
    });

    document.getElementById("activitySlider").addEventListener("input", (e) => {
      state.activityLog = parseFloat(e.target.value);
      clearPresetActive();
      updateShieldPhysics();
    });

    document.getElementById("distanceSlider").addEventListener("input", (e) => {
      state.distanceM = parseFloat(e.target.value);
      clearPresetActive();
      updateShieldPhysics();
    });

    document.getElementById("buildupMethod").addEventListener("change", (e) => {
      state.buildupMethod = e.target.value;
      updateShieldPhysics();
    });

    document.getElementById("addLayerBtn").addEventListener("click", () => {
      if (state.layers.length >= 5) return;
      const defaults = ["lead", "borated_pe", "concrete", "steel", "water"];
      const nextMat = defaults[state.layers.length % defaults.length];
      state.layers.push({ material: nextMat, thicknessCm: 5.0 });
      clearPresetActive();
      resetShieldParticles();
      renderLayerList();
      updateShieldPhysics();
    });

    // Tab 2 controls
    document.querySelectorAll("#dielectricPresets .preset-chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        const d = DATA.dielectrics[chip.dataset.dielectric];
        if (!d) return;
        state.refractiveIndex = d.refractive_index;
        document.getElementById("nSlider").value = state.refractiveIndex;
        document.querySelectorAll("#dielectricPresets .preset-chip").forEach((c) => {
          c.classList.toggle("active", c === chip);
        });
        updateCherenkovUI();
      });
    });

    document.getElementById("ekSlider").addEventListener("input", (e) => {
      state.ekMev = parseFloat(e.target.value);
      updateCherenkovUI();
    });

    document.getElementById("nSlider").addEventListener("input", (e) => {
      state.refractiveIndex = parseFloat(e.target.value);
      document.querySelectorAll("#dielectricPresets .preset-chip").forEach((c) => c.classList.remove("active"));
      updateCherenkovUI();
    });

    document.getElementById("cherPlayBtn").addEventListener("click", (e) => {
      state.cherRunning = !state.cherRunning;
      e.currentTarget.textContent = state.cherRunning ? t("cher.pause") : t("cher.play");
    });

    document.getElementById("cherThresholdBtn").addEventListener("click", () => {
      const m = Physics.cherenkovMetrics(state.ekMev, state.refractiveIndex);
      const target = state.ekMev > m.eth + 0.05 ? Math.max(0.05, m.eth - 0.06) : Math.min(5.0, m.eth + 0.14);
      state.ekMev = Number(target.toFixed(2));
      document.getElementById("ekSlider").value = state.ekMev;
      updateCherenkovUI();
    });

    const specCanvas = document.getElementById("frankTammCanvas");
    specCanvas.addEventListener("mousemove", (e) => {
      const rect = specCanvas.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const padL = 56, padR = 24;
      const pw = Math.max(60, rect.width - padL - padR);
      const frac = (x - padL) / pw;
      if (frac >= 0 && frac <= 1) {
        state.hoverLamNm = 380 + frac * 320;
        drawFrankTammSpectrum();
      }
    });
    specCanvas.addEventListener("mouseleave", () => {
      state.hoverLamNm = null;
      document.getElementById("specHoverReadout").textContent =
        state.lang === "zh" ? "悬停光谱查看 →" : "Hover wavelength →";
      drawFrankTammSpectrum();
    });

    // Tab 3 controls
    document.getElementById("noteSearch").addEventListener("input", (e) => {
      state.searchQuery = e.target.value;
      renderChapterList();
    });

    document.getElementById("prevChapterBtn").addEventListener("click", () => {
      if (state.activeChapterIdx > 0) {
        state.activeChapterIdx--;
        renderChapterList();
        renderActiveChapter();
      }
    });

    document.getElementById("nextChapterBtn").addEventListener("click", () => {
      if (state.activeChapterIdx < NOTES.length - 1) {
        state.activeChapterIdx++;
        renderChapterList();
        renderActiveChapter();
      }
    });

    window.addEventListener("resize", () => {
      if (state.activeTab === "cherenkov") {
        drawCherenkovConeCanvas(0);
        drawFrankTammSpectrum();
      } else if (state.activeTab === "shield") {
        drawShieldCanvas();
      }
    });
  }

  let lastTs = performance.now();
  function animate(now) {
    const dt = Math.min(0.05, (now - lastTs) / 1000);
    lastTs = now;
    if (state.activeTab === "shield") {
      drawShieldCanvas();
    } else if (state.activeTab === "cherenkov") {
      drawCherenkovConeCanvas(dt);
    }
    requestAnimationFrame(animate);
  }

  function init() {
    bindEvents();
    applyShieldPreset("co60_industrial");
    applyThemeAndLang();
    renderActiveChapter();
    requestAnimationFrame(animate);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
