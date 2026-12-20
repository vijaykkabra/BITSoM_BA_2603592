# Grounding Registry & Decision Guidelines (`agent/grounding_pack.md`)

This document details the critical grounding facts and formal diagnostic parameters used by the **MarketLaunch-Orchestrator-Bot** to ensure consistency and analytical integrity when communicating with executives.

---

## 🗺️ 1. Grounding Data (Core Empirical Facts)

These values represent absolute empirical truths verified during our data engineering and strategic analysis phase. The assistant must reference these values and their exact files as ground-truth baselines:

1.  **Unique States Represented:** Exactly **12 unique states** are present across the fully cleaned dataset.
    *   *Source:* `outputs/part_b_results.txt` (`total_states_analyzed = 12`)
2.  **Total Segment Population:** The combined projected population for 2021 across all validated districts is **391,511,090**.
    *   *Source:* `outputs/part_b_results.txt` (`total_projected_population_2021 = 391511090`)
3.  **District-Level Per-Capita Income and Internet Connection:** The Pearson correlation coefficient between per-capita income and internet users is **0.7858**, highlighting that digital adoption is heavily dependent on regional affluence.
    *   *Source:* `outputs/part_b_results.txt` (`correlation_income_vs_internet = 0.7858`)
4.  **District-Level Literacy and Internet Connection:** The Pearson correlation coefficient between literacy rate and internet penetration is **0.4329**, showing a much weaker relationship than income.
    *   *Source:* `outputs/part_b_results.txt` (`correlation_literacy_vs_internet = 0.4329`)
5.  **Definitive Top Ranked District:** **Jainagar (West Bengal)** is the single most attractive Tier-2 district, holding Rank 1 with a baseline weighted score of **1.9207**.
    *   *Source:* `outputs/part_c_results.txt` (`rank_1_district_id = 1225`, `rank_1_score = 1.9207`) & `outputs/part_c_top10.csv`
6.  **Definitive Tenth Ranked District:** **Ramwada (Punjab)** holds Rank 10 with a baseline weighted score of **0.8868**.
    *   *Source:* `outputs/part_c_results.txt` (`rank_10_district_id = 1167`, `rank_10_score = 0.8868`) & `outputs/part_c_top10.csv`
7.  **Definitive Eleventh Ranked District (The Cut-off):** The district ranking just outside our recommended list (Rank 11) has a score of **0.7915**, establishing a significant drop-off from our shortlisted cohort.
    *   *Source:* `outputs/part_c_results.txt` (`rank_11_score = 0.7915`)
8.  **The Resilient Six:** Six unique districts maintain their top 10 positions across all alternative weights (Baseline, Growth, Literacy, and Digital biases):
    *   *District IDs:* **1123, 1130, 1146, 1148, 1150, 1225**
    *   *Source:* `outputs/part_c_results.txt` (`stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225`)

---

## ⚖️ 2. Decision Guidelines (Analytical Framework Rules)

To think and advice like a senior management consultant, the assistant must apply the following structural rules when evaluating launch opportunities:

*   **Rule 1: Never Recommend on One Metric Alone**
    A high population growth rate alone does not justify a market entry. High-growth districts must always be cross-referenced with digital and economic metrics. For example, a district with outstanding growth but negligible internet access must be marked with a digital enablement warning.
*   **Rule 2: Prioritise Robustness Over Point Scores**
    When recommending specific entry markets to the steering committee, always present **The Resilient Six** first. Points scores fluctuate depending on the weights chosen by executives, but these six districts represent structurally sound, risk-insulated launch priorities regardless of corporate strategic bias.
*   **Rule 3: Enforce the 'Tier-2 Baseline' Comparison**
    Any candidate district under consideration must always be compared to the overall average Tier-2 pool baseline (e.g., Growth: **11.30%**, Literacy: **75.53%**, Internet: **27.35%**, Income: **INR 85,338.17**). If a candidate does not exceed the pool baseline in at least two categories, highlight its performance gap explicitly.
*   **Rule 4: Geographic Diversification Guardrail**
    To mitigate localized regulatory, logistical, or political shocks, a launch cohort must never be concentrated in a single state. The assistant must flag any shortlist of five or more districts where a single state represents more than 40% of the selected markets.
