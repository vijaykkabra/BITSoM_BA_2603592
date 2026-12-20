# Data Dictionary

## 1. Demographics Dataset (`data/demographics_raw.csv`)
This dataset contains demographic profiles for various districts.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| **district_id** | Integer | Unique identifier for each district |
| **state** | String | Name of the state (with spelling variants/dirty entries in raw format) |
| **district** | String | Name of the district |
| **city_tier** | String | Classification of development (e.g., Tier-1, Tier-2, Tier-3) |
| **population_2011** | Integer | Registered population of the district in 2011 |
| **population_2021** | Integer | Registered population of the district in 2021 (some missing/zero values in raw) |
| **literacy_pct** | Float | District literacy rate as a percentage |
| **urban_pct** | Float | Percentage of district population residing in urban areas |

---

## 2. Digital Economy Dataset (`data/digital_economy_raw.csv`)
This dataset contains financial and technological indicators for districts.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| **district_id** | Integer | Unique identifier for each district (corresponds to demographics) |
| **per_capita_income_inr** | Integer | Average annual per capita income in INR |
| **internet_users_pct** | Float | Percentage of the population using internet services |
| **smartphone_users_pct** | Float | Percentage of the population using smartphones |
