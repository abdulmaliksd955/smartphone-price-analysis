# Smartphone Price and Specifications Analysis

CSC216 — Programming with Python course project.

## Project Idea
Analyze how smartphone specifications and brands are associated with **USA launch prices (USD)**, focusing on the relationship between RAM and price and average price differences across brands. The analysis describes associations, not causation or current retail prices.

- **Main question:** How are smartphone specifications associated with USA launch prices?
- **Supporting question 1:** How does RAM capacity relate to launch price?
- **Supporting question 2:** How do average launch prices differ across brands?
- **Audience:** smartphone buyers who compare phones on price and specifications.

Dataset: [Mobiles Dataset (2025)](https://www.kaggle.com/datasets/abdulmalik1518/mobiles-dataset-2025) (Apache License 2.0). See [data/source_and_license.md](data/source_and_license.md).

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

## Installation and Running

Tested with **Python 3.14.6** and the package versions in `requirements.txt`: numpy 2.5.4, pandas 3.1.2, matplotlib 3.11.2, seaborn 0.13.2, openpyxl 3.1.5 (reads the raw Excel file) and ipykernel 7.4.0 (runs the notebook).

1. Install the packages from the project folder:
   ```
   pip install -r requirements.txt
   ```
   On Windows, use `py -m pip install -r requirements.txt` if `pip` is not found.
2. Open `analysis.ipynb` in Jupyter or VS Code.
3. Select **Restart Kernel**, then **Run All Cells**.

The notebook uses relative paths, so it must be run from the project folder. It reads the raw data, cleans it, and writes `outputs/smartphones_cleaned.csv`, `outputs/summary_results.csv` and the nine figures in `outputs/figures/`. Close these files in Excel before running, because Windows does not allow a file to be overwritten while Excel has it open.

## Workflow

1. **Load, check and clean** (`data_preparation.py`): read the raw file, check the required columns, report missing values and duplicates, clean the data and save it.
2. **NumPy calculations** (`numerical_analysis.py`): build a 2D array of Dubai and USA prices, two vectorized calculations, and a correlation matrix.
3. **Analysis tasks** (`analysis_tasks.py`): `PriceSummary` and `SpecificationComparison` run in one polymorphic loop; `save_summary()` saves their tables.
4. **Figures** (`visualization.py`): nine figures saved to `outputs/figures/`.
5. **Findings** at the end of `analysis.ipynb`: three findings, two recommendations, limitations and a next step.

Cleaning keeps **812 of the 930 raw rows**: 2 rows with two RAM options, 15 duplicate rows and 101 tablets (devices over 300 g) are removed. Details are in the notebook and in `data/source_and_license.md`.

## Project Structure

```text
smartphone-price-analysis/
│
├── data/
│   ├── smartphones dataset.xlsx     # raw data (local copy)
│   └── source_and_license.md
│
├── outputs/
│   ├── smartphones_cleaned.csv      # cleaned data (812 phones), created by the notebook
│   ├── summary_results.csv          # all summary tables, created by the notebook
│   └── figures/
│       ├── usa_price_distribution.png
│       ├── price_difference_by_year.png
│       ├── correlation_matrix.png
│       ├── average_price_by_brand.png
│       ├── price_ranges_by_brand.png
│       ├── ram_vs_price.png
│       ├── median_price_by_ram.png
│       ├── median_price_by_battery.png
│       └── price_per_gb_by_brand.png
│
├── analysis.ipynb
├── analysis_tasks.py
├── data_preparation.py
├── numerical_analysis.py
├── visualization.py
├── requirements.txt
├── report/
│   └── report.html                  # editable source of the report PDF
├── CSC216_Smartphone_Project_Report.pdf
├── contribution_and_ai_log.md
└── README.md
```

## File Description

| File or Folder | Description |
|---|---|
| `data/` | The raw dataset and its source and license information. |
| `outputs/smartphones_cleaned.csv` | The cleaned dataset used in the analysis (812 phones, 16 columns). |
| `outputs/summary_results.csv` | All four summary tables (by brand, by price range, by RAM, by battery) in one file, with a `table` column naming each one. |
| `outputs/figures/` | The nine figures created by the notebook. |
| `analysis.ipynb` | Main notebook: runs the whole analysis from the raw data to the findings and explains each step. |
| `analysis_tasks.py` | The OOP classes (`AnalysisTask`, `PriceSummary`, `SpecificationComparison`) and `save_summary()`. |
| `data_preparation.py` | Loading, inspecting, cleaning and saving the dataset. |
| `numerical_analysis.py` | NumPy array, vectorized calculations and the correlation matrix. |
| `visualization.py` | Plotting functions using Matplotlib and Seaborn. |
| `requirements.txt` | Package versions used. |
| `CSC216_Smartphone_Project_Report.pdf` | Final project report (5 pages). |
| `report/report.html` | Editable source of the report. To rebuild the PDF, open it in Edge or Chrome, print to PDF on Letter paper and untick "Headers and footers". |
| `contribution_and_ai_log.md` | Each member's contribution and the AI-use log. |
| `README.md` | Project overview, installation, structure, responsibilities and findings. |

## Status
Analysis complete: the notebook runs from the raw data to the findings.

## Key Findings

1. **More RAM goes with a higher launch price:** the median price rises from $149 at 3 GB to $999 at 16 GB, and RAM has a correlation of 0.47 with price. Prices still vary widely at the same RAM.
2. **Brand is linked to price beyond RAM:** among brands with at least 10 phones, Huawei ($1,122) and Apple ($1,043) have the highest average launch prices and Nokia ($174) the lowest. Even among phones with 8 GB of RAM, Apple's median price is $1,299 against $260 for Realme. Apple charges about $183 per GB of RAM, against $30 for Realme.
3. **A bigger battery does not mean a higher price:** phones under 4000 mAh have the highest median price ($799), and battery capacity has a weak negative correlation with price (−0.18).

Recommendations, limitations and the next step are at the end of the notebook.

## Visualizations

### Figure 1: USA Launch Price Distribution

![Price Distribution](outputs/figures/usa_price_distribution.png)

The distribution is right-skewed: 84% of phones launched below $1,000 and only 22 above $1,500. A few very expensive phones pull the mean ($594) above the median ($449), so the summary tables report the median as well.

### Figure 2: Dubai vs USA Launch Prices

![Price Difference by Year](outputs/figures/price_difference_by_year.png)

Positive values mean the Dubai price (converted at 3.6725 AED per USD) is higher than the USA price. Dubai prices were higher from 2017, peaking at about 6% in 2020, and fell to almost 0% in 2025. The years before 2017 have only 5 phones. Because the gap stays small, USA prices are a reasonable guide for buyers in the UAE too.

### Figure 3: Correlation Matrix

![Correlation Matrix](outputs/figures/correlation_matrix.png)

Weight has the strongest correlation with launch price (0.53), followed by RAM (0.47) and screen size (0.35); battery capacity is weakly negative (−0.18). The weight result comes mostly from 35 foldable phones, which are heavier and much more expensive; without them RAM is the strongest (0.45).

### Figure 4: Average Launch Price by Brand

![Average Price by Brand](outputs/figures/average_price_by_brand.png)

Brands with at least 10 phones, sorted by average launch price. Only Huawei ($1,122) and Apple ($1,043) average more than $1,000, while Realme ($283), Infinix ($238) and Nokia ($174) average less than $300. Sony (9 phones) is not shown.

### Figure 5: Price Ranges Within Each Brand

![Price Ranges by Brand](outputs/figures/price_ranges_by_brand.png)

For four example brands (Apple, Samsung, Xiaomi and Infinix), each bar splits the brand's phones into Budget (under $300), Mid-Range ($300 to $699) and Flagship ($700 and over). 96% of Apple's phones are Flagship, while 75% of Infinix's are Budget and none are Flagship; Samsung sells in all three ranges.

### Figure 6: Relationship Between RAM and Launch Price

![RAM vs Price](outputs/figures/ram_vs_price.png)

Phones with more RAM tend to have higher launch prices, but prices vary a lot among phones with the same RAM, so RAM alone does not explain the price.

### Figure 7: Median Launch Price by RAM

![Median Price by RAM](outputs/figures/median_price_by_ram.png)

The median launch price rises steadily from $149 at 3 GB to $999 at 16 GB. RAM levels with fewer than 10 phones (1, 2 and 10 GB) are left out.

### Figure 8: Median Launch Price by Battery Capacity

![Median Price by Battery](outputs/figures/median_price_by_battery.png)

Phones under 4000 mAh have the highest median launch price ($799) and phones with 5000–5999 mAh the lowest ($300), so a bigger battery is not a sign of a more expensive phone. The 6000+ group has only 41 phones.

### Figure 9: Price per GB of RAM by Brand

![Price per GB by Brand](outputs/figures/price_per_gb_by_brand.png)

Apple has by far the highest median price per GB of RAM ($183), about twice Samsung ($96) and Huawei ($89). Realme ($30) and Infinix ($35) give buyers the most RAM for their launch price.
