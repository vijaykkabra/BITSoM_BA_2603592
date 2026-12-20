# Census Project: District Launch Attractiveness Analysis

This project processes raw demographic and digital economy dataset files to identify and rank the top 10 unique Tier-2 districts best suited for a business expansion/launch strategy.

## 🛠️ Execution and Run Order

To replicate the pipeline and reproduce the analysis, execute the cells or scripts in the following order:

1. **Data Generation:**
   Run `generate_data.py` to create the raw inputs inside the `data/` directory:
   ```bash
   python3 generate_data.py
   ```
2. **Pipeline Phase A (Cleaning & Merging):**
   Execute the primary data cleaning, normalization, state-name standardization, and merging procedures to output key metrics:
   ```bash
   # Implements Phase A and creates outputs/part_a_results.txt
   python3 code/part_a.py
   ```
3. **Pipeline Phase C (Scoring, Stability Analysis & Export):**
   Run the final ranking algorithms to generate the prioritized launch list:
   ```bash
   # Implements Phase C, outputs/part_c_results.txt, and outputs/part_c_top10.csv
   python3 code/part_c.py
   ```

---

## 🔑 Fingerprint Verification Metrics

For verification, the initial raw datasets must match the following parameters:
- **demographics_raw.csv rows:** 248
- **digital_economy_raw.csv rows:** 246
- **Sum of population_2011:** 375,457,282
- **Sum of per_capita_income_inr:** 20,888,529

---

## 🤖 AI Assistance Note
*Note: This data pipeline, statistical validation, regression scaffolding, and visualization set were fully code-generated and documented with the assistance of a large language model AI orchestrator in Google Colab.*