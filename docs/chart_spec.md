# Visualization Specifications (`chart_spec.md`)

This document details the standardized layout, color palette, and parameter configurations for all final visualization charts in the District Launch Prioritization & Stability Analysis report.

---

## 🎨 Core Design Guidelines & Color Palette
To align with professional reporting standards, use the following uniform styling parameters:

*   **Font Family:** Clean sans-serif (e.g., Arial, Helvetica, or standard Seaborn `DejaVu Sans`).
*   **Overall Theme:** Minimalist whitegrid (`sns.set_theme(style="whitegrid")`).
*   **Palette (Primary Categorical - States):**
    *   `Kerala`: Deep Steel Blue (`#2c3e50` / Seaborn `muted` variant)
    *   `Tamil Nadu`: Muted Teal (`#16a085`)
    *   `West Bengal`: Soft Olive Green (`#27ae60`)
    *   `Odisha`: Warm Emerald (`#2ecc71`)
    *   `Punjab`: Muted Purple (`#8e44ad`)
*   **KPI Component Palette (Stacked Contributions):**
    *   `Growth Contribution (40%)`: Bright Amber (`#f39c12`)
    *   `Literacy Contribution (30%)`: Forest Green (`#27ae60`)
    *   `Internet Contribution (30%)`: Sky Blue (`#2980b9`)

---

## 📊 1. Top 10 Attractiveness Scores (Definitive Shortlist Chart)

*   **Goal:** Compare overall Attractiveness Scores across the final 10 prioritized markets while highlighting state distribution.
*   **Chart Type:** Horizontal Bar Chart (ensures district names are easily readable on the Y-axis without overlap).
*   **Configurations:**
    ```python
    import matplotlib.pyplot as plt
    import seaborn as sns

    # Optimal Layout Specs
    fig, ax = plt.subplots(figsize=(10, 6))
    # Input: sorted top 10 DataFrame (ascending order for top-down descending rendering)
    sns.barplot(
        x='weighted_score',
        y='district',
        hue='state',
        data=top10_sorted,
        dodge=False,
        palette='viridis'
    )
    plt.title('Top 10 Unique Tier-2 Districts by Weighted Launch Score', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Weighted Launch Score', fontsize=12)
    plt.ylabel('District', fontsize=12)
    plt.legend(title='State', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    ```

---

## 🥞 2. Stacked Component Contributions Chart

*   **Goal:** Demystify exactly *why* each district scored high, showing the raw underlying weighted contribution of population growth, literacy, and internet penetration.
*   **Chart Type:** Horizontal Stacked Bar Chart.
*   **Configurations:**
    ```python
    fig, ax = plt.subplots(figsize=(12, 8))
    districts = plot_df['district'] + " (" + plot_df['state'] + ")"

    # Plot components stacked
    ax.barh(districts, plot_df['weighted_growth_contrib'], label='Weighted Growth (40%)', color='#f39c12')
    ax.barh(districts, plot_df['weighted_literacy_contrib'], left=plot_df['weighted_growth_contrib'], label='Weighted Literacy (30%)', color='#27ae60')
    ax.barh(districts, plot_df['weighted_internet_contrib'], left=plot_df['weighted_growth_contrib'] + plot_df['weighted_literacy_contrib'], label='Weighted Internet (30%)', color='#2980b9')

    # Precise value annotations on the right edge
    for idx, row in plot_df.reset_index().iterrows():
        ax.text(row['weighted_score'] + 0.03, idx, f"{row['weighted_score']:.4f}", va='center', ha='left', fontweight='bold')
    ```

---

## 🏛️ 3. Cross-Tier Segment Evaluation

*   **Goal:** Validate that Tier-2 markets offer competitive scores relative to Tier-1 and Tier-3.
*   **Chart Type:** Side-by-side subplot consisting of a Boxplot and a Kernel Density Estimate (KDE) plot.
*   **Configurations:**
    ```python
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    # Subplot 0: Boxplot
    sns.boxplot(ax=axes[0], x='city_tier', y='weighted_score', hue='city_tier', data=compare_all, palette='Set2')
    # Subplot 1: KDE Density
    sns.kdeplot(ax=axes[1], x='weighted_score', hue='city_tier', data=compare_all, fill=True, palette='Set2', alpha=0.4)
    ```
