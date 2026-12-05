# Smartphone Price and Specifications Analysis

CSC216 — Programming with Python course project.

## Project Idea
Analyze how smartphone specifications and brands are associated with **USA launch prices (USD)**, focusing on the relationship between RAM and price and average price differences across brands. The analysis describes associations, not causation or current retail prices.

Dataset: [Mobiles Dataset (2025)](https://www.kaggle.com/datasets/abdulmalik1518/mobiles-dataset-2025).

## Team Responsibilities

### 1. عبدالملك — Data Preparation
- Implement `load_data()` with missing-file and missing-column handling, `clean_data()`, a derived attribute, and CSV exports using Pandas.
- Use a set to identify spelling variants and a list of required columns.
- Write the dataset and cleaning sections of the report.

### 2. عبدالله — OOP & Analysis
- Implement `AnalysisTask`, `PriceSummary`, and `SpecificationComparison`, with overridden `run(data)` methods, grouped summaries, and a common polymorphic loop.
- Use a list of analysis tasks and a dictionary of results.
- Write the program-design and design-revision sections of the report.

### 3. ابراهيم — NumPy & Charts
- Build the 2D NumPy array, implement two vectorized calculations and a correlation matrix, and create at least four purposeful figures using Matplotlib and Seaborn.
- Use the correlation matrix in the heatmap and write the results and figures sections of the report.

**Shared by all three:** Agree on findings, recommendations, and limitations; maintain the README, contribution log, and AI-use log; run the complete notebook and verify results together. Every member must understand the full workflow and be able to explain a finding in the individual demonstration.
## Project Structure

```text
smartphone-price-analysis/
│
├── data/
│   ├── smartphones_cleaned.csv
│   └── source_and_license.md
│
├── outputs/
│   └── figures/
│       ├── price_difference_by_year.png
│       ├── usa_price_distribution.png
│       ├── average_price_by_brand.png
│       ├── ram_vs_price.png
│       └── correlation_matrix.png
│
├── analysis.ipynb
├── analysis_tasks.py
├── data_preparation.py
├── numerical_analysis.py
├── visualization.py
├── CSC216_Smartphone_Project_Report.pdf
├──  contribution_and_ai_log.md
└── README.md
```

## File Description

| File or Folder | Description |
|---|---|
| `data/` | Contains the cleaned dataset, source and license information. |
| `outputs/figures/` | Contains the five generated figures. |
| `analysis.ipynb` | Main notebook that runs the analysis and explains the results. |
| `analysis_tasks.py` | Contains the OOP classes and grouped analysis methods. |
| `data_preparation.py` | Handles loading, inspecting, cleaning and exporting the dataset. |
| `numerical_analysis.py` | Contains NumPy array operations, vectorized calculations and the correlation matrix. |
| `visualization.py` | Contains the plotting functions using Matplotlib and Seaborn. |
| `CSC216_Smartphone_Project_Report.pdf` | Final project report. |
| `README.md` | Project overview, structure, responsibilities and findings. |
## Status
Proposal stage. Instructor approval and dataset-quality validation are required before full implementation.

## Visualizations

### Figure 1: UAE vs USA Launch Prices

![Price Difference by Year](outputs/figures/price_difference_by_year.png)

UAE launch prices were lower than USA prices before 2017.
The difference peaked at around 5% in 2020–2021 before
gradually declining to nearly 0% in 2025.

### Figure 2: USA Launch Price Distribution

![Price Distribution](outputs/figures/usa_price_distribution.png)

The price distribution is right-skewed, with most smartphones
priced below $1,000. Only a small number of smartphones have
launch prices above $1,500.

### Figure 3: Average Launch Price by Brand

![Average Price by Brand](outputs/figures/average_price_by_brand.png)

Sony, Huawei, and Apple have the highest average launch prices,
exceeding $1,000. Nokia, Infinix, and Realme have the lowest
average prices, below $300.

### Figure 4: Relationship Between RAM and Launch Price

![RAM vs Price](outputs/figures/ram_vs_price.png)

Smartphones with higher RAM generally have higher launch prices.
However, prices vary significantly among smartphones with the
same RAM capacity, suggesting that RAM alone does not explain
price differences.

### Figure 5: Correlation Matrix

![Correlation Matrix](outputs/figures/correlation_matrix.png)

RAM has the strongest correlation with launch price (0.47).
Mobile weight is strongly correlated with screen size (0.98)
and battery capacity (0.85), indicating that smartphones with
larger screens and batteries tend to be heavier. Larger screens
are also associated with higher battery capacity (0.88),
possibly due to greater power requirements.
