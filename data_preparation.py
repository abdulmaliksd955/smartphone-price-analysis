"""Prepare launch-price data. Run this file from the project folder."""

import pandas as pd


REQUIRED_COLUMNS = [
    "Company Name", "Model Name", "RAM", "Mobile Weight",
    "Battery Capacity", "Screen Size", "Launched Price (USA)", "Launched Year"
]
# Heaviest phone in the data: 295 g (a foldable); lightest tablet: 300.5 g.
MAX_PHONE_WEIGHT = 300  # grams


def load_data(filename="data/smartphones dataset.xlsx"):
    """Read Excel; return None with a message if the file or columns are missing."""
    try:
        data = pd.read_excel(filename)
    except FileNotFoundError:
        print("Dataset not found:", filename)
        return None
    missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing:
        print("Missing required columns:", missing)
        return None
    return data


def inspect_data(data):
    """Display the size, column types, missing values, duplicates and brand labels."""
    print("Rows and columns:", data.shape)
    data.info()
    print("Missing values:\n", data.isna().sum())
    print("Duplicate rows:", data.duplicated().sum())
    brands = set(data["Company Name"].dropna())
    print("Brand labels (check spelling variants):", sorted(brands))


def clean_data(data, max_weight=MAX_PHONE_WEIGHT):
    """Clean a copy; retain optional missing values and drop unusable key records.

    Devices heavier than max_weight grams (tablets) are removed; pass
    max_weight=float("inf") to keep every device.
    """
    cleaned = data.copy()
    for column in cleaned.select_dtypes(include=["object", "string"]).columns:
        cleaned[column] = cleaned[column].astype("string").str.strip().replace("", pd.NA)
    cleaned["Company Name"] = cleaned["Company Name"].replace({"Poco": "POCO"})

    # Units after conversion: GB, grams, mAh, inches, USD and AED.
    # A dictionary connects each numerical column to its unit label.
    units = {"RAM": "GB", "Mobile Weight": "g",
             "Battery Capacity": "mAh", "Launched Price (USA)": "USD",
             "Launched Price (Dubai)": "AED"}
    # This source uses a decimal comma in one USA price, not a thousands comma.
    cleaned["Launched Price (USA)"] = cleaned["Launched Price (USA)"].replace(
        {"USD 396,22": "USD 396.22"})
    for column, unit in units.items():
        values = cleaned[column].astype("string").str.replace(unit, "", regex=False)
        values = values.str.replace(",", "", regex=False).str.strip()
        # "8GB / 12GB" becomes "8 / 12", then missing: the row does not
        # identify one RAM option, so choosing either would invent a value.
        cleaned[column] = pd.to_numeric(values, errors="coerce")
    # For foldable devices, use the first listed (main/internal) screen size.
    screen = cleaned["Screen Size"].astype("string").str.split(" inches").str[0]
    cleaned["Screen Size"] = pd.to_numeric(screen, errors="coerce")
    cleaned["Launched Year"] = pd.to_numeric(cleaned["Launched Year"], errors="coerce")

    numeric_columns = list(units) + ["Screen Size", "Launched Year"]
    for column in numeric_columns:
        invalid = (cleaned[column] <= 0) | cleaned[column].isin([float("inf"), -float("inf")])
        cleaned.loc[invalid, column] = float("nan")
    year = cleaned["Launched Year"]
    cleaned.loc[(year % 1 != 0) | (year > pd.Timestamp.today().year), "Launched Year"] = float("nan")
    print("Missing/invalid numerical values:\n", cleaned[numeric_columns].isna().sum())

    # Brand, model, RAM and USA price are essential to the planned comparisons.
    before = len(cleaned)
    cleaned = cleaned.dropna(subset=["Company Name", "Model Name", "RAM", "Launched Price (USA)"])
    print("Rows removed for missing/invalid key values:", before - len(cleaned))
    before_duplicates = len(cleaned)
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)
    print("Duplicate rows removed:", before_duplicates - len(cleaned))

    # The questions are about smartphones, so remove tablets (devices over 300 g).
    # A missing weight is not "over 300", so those rows are kept.
    tablets = cleaned["Mobile Weight"] > max_weight
    print("Tablets removed:", tablets.sum())
    print("Removed models:", sorted(set(cleaned.loc[tablets, "Model Name"])))
    cleaned = cleaned[~tablets].reset_index(drop=True)
    cleaned["price_per_gb_ram"] = cleaned["Launched Price (USA)"] / cleaned["RAM"]
    print("Rows before/after cleaning:", len(data), len(cleaned))
    print("Numerical ranges:\n", cleaned[numeric_columns].agg(["min", "max"]))
    if cleaned.empty:
        raise ValueError("No usable records remain after cleaning; CSV was not exported.")
    return cleaned


def save_data(data, filename="outputs/smartphones_cleaned.csv"):
    """Export a separate CSV without the DataFrame index; return its filename."""
    if data.empty:
        raise ValueError("Cannot export an empty dataset.")
    data.to_csv(filename, index=False)
    print("Cleaned data saved to:", filename)
    return filename


if __name__ == "__main__":
    data = load_data()
    if data is not None:
        inspect_data(data)
        cleaned_data = clean_data(data)
        save_data(cleaned_data)
