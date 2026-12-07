# Dataset Source and License

## Source

- Dataset: Mobiles Dataset (2025)
- Platform: Kaggle
- Publisher: abdulmalik1518
- Source URL: https://www.kaggle.com/datasets/abdulmalik1518/mobiles-dataset-2025
- Access date: 16/11/2026

## License

- License: Apache License 2.0
- License URL: https://www.apache.org/licenses/LICENSE-2.0

The license allows the data to be shared, so a local copy is included in this project for reproducibility.

## Files

| File | Description |
|---|---|
| `smartphones dataset.xlsx` | Local copy of the original data: 930 rows and 15 columns. |
| `../outputs/smartphones_cleaned.csv` | Cleaned data used in the analysis: 812 rows and 16 columns. Created by `analysis.ipynb`. |

One row is one phone model or storage version at launch (for example *iPhone 16 128GB*), with its brand, specifications (weight, RAM, cameras, processor, battery capacity, screen size), launch prices in Pakistan, India, China, the USA and Dubai, and launch year.

## Dataset Modifications

The original data is not changed; `clean_data()` in `data_preparation.py` cleans a copy:

- Extra spaces were removed from text, and the brand label "Poco" was merged into "POCO".
- Unit text was removed and the values converted to numbers: RAM (GB), weight (g), battery capacity (mAh), USA price (USD), Dubai price (AED), screen size (inches; for foldable phones the first, main screen) and launch year. One USA price written with a decimal comma ("USD 396,22") was corrected.
- Zero, negative or infinite values and impossible years were set to missing (never to 0).
- 2 rows were removed because their RAM lists two options ("8GB / 12GB"), so they have no single RAM value.
- 15 duplicate rows were removed.
- 101 tablets (devices over 300 g) were removed, because the analysis is about smartphones.
- The derived attribute `price_per_gb_ram` (USA launch price ÷ RAM in GB) was added.

After cleaning, the dataset contains **812 records and 16 columns**. It is used for academic purposes in the CSC216 course project.
