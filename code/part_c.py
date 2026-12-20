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

def build_tier2():
    demographics = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")
    demographics = drop_exact_duplicates(demographics)
    demographics["state"] = demographics["state"].map(standardise_state)
    valid_literacy = demographics.loc[demographics["literacy_pct"] <= 100, "literacy_pct"]
    median_literacy = valid_literacy.median()
    demographics.loc[demographics["literacy_pct"] > 100, "literacy_pct"] = median_literacy
    mean_internet = economy["internet_users_pct"].mean()
    mean_smartphone = economy["smartphone_users_pct"].mean()
    economy["internet_users_pct"] = economy["internet_users_pct"].fillna(mean_internet)
    economy["smartphone_users_pct"] = economy["smartphone_users_pct"].fillna(mean_smartphone)
    cleaned = pd.merge(demographics, economy, on="district_id", how="inner")
    cleaned = cleaned[cleaned["population_2021"] > 0].copy()
    cleaned["growth_pct"] = ((cleaned["population_2021"] - cleaned["population_2011"]) / cleaned["population_2011"]) * 100
    tier2 = cleaned[cleaned["city_tier"] == "Tier-2"].copy()
    return tier2

def main():
    os.makedirs("outputs", exist_ok=True)
    tier2 = build_tier2()
    tier2["z_growth"] = (tier2["growth_pct"] - tier2["growth_pct"].mean()) / tier2["growth_pct"].std()
    tier2["z_literacy"] = (tier2["literacy_pct"] - tier2["literacy_pct"].mean()) / tier2["literacy_pct"].std()
    tier2["z_internet"] = (tier2["internet_users_pct"] - tier2["internet_users_pct"].mean()) / tier2["internet_users_pct"].std()
    tier2["score"] = 0.40 * tier2["z_growth"] + 0.30 * tier2["z_literacy"] + 0.30 * tier2["z_internet"]
    base_ranked = tier2.sort_values(by="score", ascending=False).copy()
    top10 = base_ranked.head(10).copy()
    top10_export = top10[["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]].copy()
    top10_export.to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")
    base_ids = set(top10["district_id"])
    alternative_weights = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50)
    }
    alternative_top10_ids = {}
    overlap_results = {}
    for name, weights in alternative_weights.items():
        w_growth, w_literacy, w_internet = weights
        tier2["alternative_score"] = w_growth * tier2["z_growth"] + w_literacy * tier2["z_literacy"] + w_internet * tier2["z_internet"]
        alternative_ranked = tier2.sort_values(by="alternative_score", ascending=False)
        alternative_top10 = alternative_ranked.head(10)
        alternative_ids = set(alternative_top10["district_id"])
        alternative_top10_ids[name] = alternative_ids
        overlap_results[name] = len(base_ids.intersection(alternative_ids))
    stable_ids = base_ids & alternative_top10_ids["growth"] & alternative_top10_ids["literacy"] & alternative_top10_ids["digital"]
    stable_ids_sorted = sorted(stable_ids)
    if stable_ids_sorted:
        stable_in_all_four_ids = "; ".join(str(int(did)) for did in stable_ids_sorted)
    else:
        stable_in_all_four_ids = "none"
    stable_in_all_four_count = len(stable_ids_sorted)
    results = [
        ("rank_1_district_id", int(base_ranked.iloc[0]["district_id"])),
        ("rank_1_score", base_ranked.iloc[0]["score"]),
        ("rank_2_district_id", int(base_ranked.iloc[1]["district_id"])),
        ("rank_2_score", base_ranked.iloc[1]["score"]),
        ("rank_3_district_id", int(base_ranked.iloc[2]["district_id"])),
        ("rank_3_score", base_ranked.iloc[2]["score"]),
        ("rank_10_district_id", int(base_ranked.iloc[9]["district_id"])),
        ("rank_10_score", base_ranked.iloc[9]["score"]),
        ("rank_11_score", base_ranked.iloc[10]["score"]),
        ("overlap_with_base_growth", overlap_results["growth"]),
        ("overlap_with_base_literacy", overlap_results["literacy"]),
        ("overlap_with_base_digital", overlap_results["digital"]),
        ("stable_in_all_four_count", stable_in_all_four_count),
        ("stable_in_all_four_ids", stable_in_all_four_ids),
        ("top10_states_distinct", count_distinct(top10["state"]))
    ]
    with open("outputs/part_c_results.txt", "w") as file:
        for key, value in results:
            file.write(f"{key} = {fmt(value)}\n")
    print("Part C run via script completed successfully!")

if __name__ == "__main__":
    main()
