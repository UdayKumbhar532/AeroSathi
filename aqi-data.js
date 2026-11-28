/**
 * AeroSathi Atmospheric & Epidemiological Algorithms
 * Standards: CPCB, US-EPA, WHO, Berkeley Earth
 */
'use strict';

const AeroScience = {
  // Convert PM2.5 (ug/m3) to US-EPA / CPCB AQI
  pm25ToAqi(pm) {
    if (pm <= 30) return Math.round((pm / 30) * 50);
    if (pm <= 60) return Math.round(50 + ((pm - 30) / 30) * 50);
    if (pm <= 90) return Math.round(100 + ((pm - 60) / 30) * 100);
    if (pm <= 120) return Math.round(200 + ((pm - 90) / 30) * 100);
    if (pm <= 250) return Math.round(300 + ((pm - 120) / 130) * 100);
    return Math.min(500, Math.round(400 + ((pm - 250) / 150) * 100));
  },

  // Color mapping based on AQI category
  getAqiColor(aqi) {
    if (aqi <= 50) return { bg: '#10b981', label: 'Good', border: '#059669' };
    if (aqi <= 100) return { bg: '#84cc16', label: 'Satisfactory', border: '#65a30d' };
    if (aqi <= 200) return { bg: '#f59e0b', label: 'Moderate', border: '#d97706' };
    if (aqi <= 300) return { bg: '#f97316', label: 'Poor', border: '#ea580c' };
    if (aqi <= 400) return { bg: '#e11d48', label: 'Severe', border: '#be123c' };
    return { bg: '#881337', label: 'Hazardous', border: '#4c0519' };
  },

  // Berkeley Earth Cigarette Inhalation Equivalent:
  // 1 cigarette ≈ 22 ug/m3 continuous exposure for 24 hours
  // Assuming 15 m3 average adult breathing volume: 22 * 15 = 330 ug inhaled
  calculateCigarettes(microgramsInhaled) {
    return (microgramsInhaled / 330.0).toFixed(1);
  },

  // Corsi-Rosenthal Clean Air Delivery Rate (CADR in CFM)
  calculateCadr(roomM3, fanCfm, numFilters, filterEff) {
    const areaFactor = Math.min(1.0, 0.4 + (numFilters * 0.15));
    const effectiveCfm = fanCfm * 0.65 * areaFactor;
    const cadrCfm = Math.round(effectiveCfm * filterEff);
    const cadrM3h = Math.round(cadrCfm * 1.699);
    const ach = Number((cadrM3h / roomM3).toFixed(1));
    return { cadrCfm, cadrM3h, ach };
  }
};

window.AeroScience = AeroScience;
