# KPI Tree: District Launch Attractiveness Framework

This document outlines the hierarchical metric structure (KPI Tree) used to evaluate and prioritize Tier-2 districts for business launch readiness. This framework ensures that our high-level strategic goals align directly with operational data metrics.

---

## 🌲 KPI Tree Schematic

```text
[Level 0: Strategic North Star]
   └── Launch Attractiveness Index Score (Weighted Composite Score)

        ├── [Level 1: Core Performance Pillars]
        │    ├── 1. Population Growth Pillar (Weight: 40%)
        │    │    └── [Level 2: Data Metric] z_growth (Standardised 2011-2021 Growth %)
        │    │
        │    ├── 2. Educational Development Pillar (Weight: 30%)
        │    │    └── [Level 2: Data Metric] z_literacy (Standardised Corrected Literacy %)
        │    │
        │    └── 3. Digital Infrastructure Pillar (Weight: 30%)
        │         └── [Level 2: Data Metric] z_internet (Standardised Imputed Internet Users %)
        │
        └── [Level 1: Operational Guardrails & Data Quality]
             ├── 1. Regional Filter: city_tier == "Tier-2"
             ├── 2. Vitality Filter: population_2021 > 0
             ├── 3. Data Loss Threshold: Districts Lost during Join <= 12
             └── 4. Imputation Threshold: Imputed Internet values <= 10%
```

---

## 📋 Metric Specifications

### 1. Level 0: The North Star Metric
*   **Name:** Weighted Launch Attractiveness Score
*   **Definition:** A standardised, weighted linear index score calculated at the district level for Tier-2 markets.
*   **Formula:** 
    $$\text{Score} = 0.40 \times z_{\text{growth}} + 0.30 \times z_{\text{literacy}} + 0.30 \times z_{\text{internet}}$$
*   **Target Performance (Shortlist Mean):** `1.2806` (Z-Score Scale)

### 2. Level 1: Performance Components
*   **Population Growth Component ($z_{\text{growth}}$):** Measures 10-year demographic expansion (sample mean = `11.3003%`, std = `5.3239%` within Tier-2). Represents consumer base growth rate.
*   **Literacy Component ($z_{\text{literacy}}$):** Evaluates educational attainment levels (sample mean = `75.5271%`, std = `7.3928%`). Represents socio-economic maturity.
*   **Digital Adoption Component ($z_{\text{internet}}$):** Tracks digital enablement (sample mean = `27.3482%`, std = `11.3775%`). Represents tech-product addressability.

### 3. Operational Guardrails
*   **Tier-2 Mean Per-Capita Income:** Target baseline $\geq$ INR `85,000`. Actual baseline achieved is **INR `85,338.17`**.
*   **Imputed Internet Share:** Maximum tolerance $\le 10\%$. Actual imputation rate is **`5.69%`**.
*   **Join Data Loss:** Strict maximum tolerance $\le 12$ districts. Actual lost districts during demographic-digital join is **`10`**.
