import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import (
    load_csv,
    drop_exact_duplicates,
    count_distinct,
    fmt
)

def standardise_state(state):
    state = state.strip().lower()
    synonyms = {
        "m.p.": "Madhya Pradesh",
        "u.p.": "Uttar Pradesh",
        "tamilnadu": "Tamil Nadu",
        "w. bengal": "West Bengal"
    }
    if state in synonyms:
        return synonyms[state]
    return state.title()

def main():
    os.makedirs("outputs", exist_ok=True)
    demographics = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")
    raw_demographic_rows = len(demographics)
    demographics = drop_exact_duplicates(demographics)
    demographic_rows_after_dedupe = len(demographics)
    duplicate_rows = raw_demographic_rows - demographic_rows_after_dedupe
    distinct_state_spellings_before = count_distinct(demographics["state"])
    impossible_literacy = int((demographics["literacy_pct"] > 100).sum())
    zero_population_2021 = int((demographics["population_2021"] == 0).sum())
    blank_internet = int(economy["internet_users_pct"].isna().sum())
    blank_smartphone = int(economy["smartphone_users_pct"].isna().sum())
    demographics["state"] = demographics["state"].map(standardise_state)
    distinct_state_after = count_distinct(demographics["state"])
    valid_literacy = demographics.loc[demographics["literacy_pct"] <= 100, "literacy_pct"]
    median_valid_literacy = valid_literacy.median()
    demographics.loc[demographics["literacy_pct"] > 100, "literacy_pct"] = median_valid_literacy
    mean_internet_observed = economy["internet_users_pct"].mean()
    mean_smartphone_observed = economy["smartphone_users_pct"].mean()
    economy["internet_users_pct"] = economy["internet_users_pct"].fillna(mean_internet_observed)
    economy["smartphone_users_pct"] = economy["smartphone_users_pct"].fillna(mean_smartphone_observed)
    economy_rows = len(economy)
    cleaned = pd.merge(demographics, economy, on="district_id", how="inner")
    inner_merge_rows = len(cleaned)
    economy_only_rows = economy_rows - inner_merge_rows
    cleaned = cleaned[cleaned["population_2021"] > 0].copy()
    rows_after_dropping_zero_population = len(cleaned)
    cleaned["growth_pct"] = ((cleaned["population_2021"] - cleaned["population_2011"]) / cleaned["population_2011"]) * 100
    tier1 = cleaned[cleaned["city_tier"] == "Tier-1"]
    tier2 = cleaned[cleaned["city_tier"] == "Tier-2"]
    tier3 = cleaned[cleaned["city_tier"] == "Tier-3"]
    districts_Tier_1 = len(tier1)
    districts_Tier_2 = len(tier2)
    districts_Tier_3 = len(tier3)
    tier2_mean_growth_pct = tier2["growth_pct"].mean()
    tier2_mean_literacy_pct = tier2["literacy_pct"].mean()
    tier2_mean_internet_pct = tier2["internet_users_pct"].mean()
    tier2_mean_income_inr = tier2["per_capita_income_inr"].mean()
    results = [
        ("raw_demographic_rows", raw_demographic_rows),
        ("duplicate_rows", duplicate_rows),
        ("demographic_rows_after_dedupe", demographic_rows_after_dedupe),
        ("distinct_state_spellings_before", distinct_state_spellings_before),
        ("distinct_state_after", distinct_state_after),
        ("impossible_literacy", impossible_literacy),
        ("zero_population_2021", zero_population_2021),
        ("median_valid_literacy", median_valid_literacy),
        ("blank_internet", blank_internet),
        ("blank_smartphone", blank_smartphone),
        ("mean_internet_observed", mean_internet_observed),
        ("mean_smartphone_observed", mean_smartphone_observed),
        ("economy_rows", economy_rows),
        ("inner_merge_rows", inner_merge_rows),
        ("economy_only_rows", economy_only_rows),
        ("rows_after_dropping_zero_population", rows_after_dropping_zero_population),
        ("districts_Tier_1", districts_Tier_1),
        ("districts_Tier_2", districts_Tier_2),
        ("districts_Tier_3", districts_Tier_3),
        ("tier2_mean_growth_pct", tier2_mean_growth_pct),
        ("tier2_mean_literacy_pct", tier2_mean_literacy_pct),
        ("tier2_mean_internet_pct", tier2_mean_internet_pct),
        ("tier2_mean_income_inr", tier2_mean_income_inr)
    ]
    with open("outputs/part_a_results.txt", "w") as file:
        for key, value in results:
            file.write(f"{key} = {fmt(value)}\n")
    print("Part A run via script completed successfully!")

if __name__ == "__main__":
    main()
