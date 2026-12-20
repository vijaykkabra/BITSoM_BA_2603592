import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, fmt

def main():
    os.makedirs("outputs", exist_ok=True)

    # Load cleaned/merged data or raw data cleaned inline
    demo = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")

    # Deduplicate demographics
    demo = demo.drop_duplicates(keep="first")

    # State normalisation
    synonyms = {
        "m.p.": "Madhya Pradesh",
        "u.p.": "Uttar Pradesh",
        "tamilnadu": "Tamil Nadu",
        "w. bengal": "West Bengal"
    }
    def standardise(s):
        s = s.strip().lower()
        return synonyms.get(s, s.title())

    demo["state"] = demo["state"].map(standardise)

    # Clean literacy outliers
    med_lit = demo.loc[demo["literacy_pct"] <= 100, "literacy_pct"].median()
    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = med_lit

    # Merge
    df = pd.merge(demo, econ, on="district_id", how="inner")

    # Impute missing values with overall means
    df["internet_users_pct"] = df["internet_users_pct"].fillna(df["internet_users_pct"].mean())
    df["smartphone_users_pct"] = df["smartphone_users_pct"].fillna(df["smartphone_users_pct"].mean())

    # Remove zero population
    df = df[df["population_2021"] > 0]

    # Group by state to produce state_table
    state_table = df.groupby("state").agg(
        district_count=("district_id", "count"),
        total_population_2011=("population_2011", "sum"),
        total_population_2021=("population_2021", "sum"),
        mean_literacy_pct=("literacy_pct", "mean"),
        mean_per_capita_income_inr=("per_capita_income_inr", "mean"),
        mean_smartphone_pct=("smartphone_users_pct", "mean")
    ).reset_index()

    state_table.to_csv("outputs/part_b_state_table.csv", index=False)

    # Calculate Pearson correlations at district level
    corr_income_internet = df["per_capita_income_inr"].corr(df["internet_users_pct"])
    corr_income_smartphone = df["per_capita_income_inr"].corr(df["smartphone_users_pct"])
    corr_literacy_internet = df["literacy_pct"].corr(df["internet_users_pct"])

    corr_df = pd.DataFrame({
        "metric_pair": [
            "per_capita_income_vs_internet_users",
            "per_capita_income_vs_smartphone_users",
            "literacy_rate_vs_internet_users"
        ],
        "pearson_correlation": [
            corr_income_internet,
            corr_income_smartphone,
            corr_literacy_internet
        ]
    })

    corr_df.to_csv("outputs/part_b_correlation.csv", index=False)
    print("Part B calculations completed and saved successfully!")

if __name__ == "__main__":
    main()
