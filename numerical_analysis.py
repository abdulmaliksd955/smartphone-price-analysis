"""NumPy calculations: a 2D price array, two vectorized calculations and a correlation matrix."""

import numpy as np
import pandas as pd

# Columns used in the correlation matrix (four specifications and the USA price)
columns = [
    "RAM",
    "Mobile Weight",
    "Battery Capacity",
    "Screen Size",
    "Launched Price (USA)"
]


def prepare_prices(smart_phones):
    """Make sure the Dubai and USA price columns are numbers; return the DataFrame.

    clean_data() already converts both columns, so this only changes a column
    that is still text (for example "AED 2,799").
    """
    if not pd.api.types.is_numeric_dtype(smart_phones["Launched Price (Dubai)"]):
        smart_phones["Launched Price (Dubai)"] = pd.to_numeric(
            smart_phones["Launched Price (Dubai)"]
            .str.replace("AED", "")
            .str.replace(",", "")
            .str.strip(), errors="coerce"
        )

    if not pd.api.types.is_numeric_dtype(smart_phones["Launched Price (USA)"]):
        smart_phones["Launched Price (USA)"] = pd.to_numeric(
            smart_phones["Launched Price (USA)"]
            .str.replace("USD", "")
            .str.replace(",", "")
            .str.strip(), errors="coerce"
        )
    return smart_phones


def get_2d_array(smart_phones):
    """Return a 2D array: one row per phone, columns = Dubai price (AED) and USA price (USD)."""
    prices = smart_phones[[
        "Launched Price (Dubai)",
        "Launched Price (USA)"
    ]].to_numpy(dtype=float, na_value=np.nan)

    return prices


def calculate_price_difference(prices):
    """Return each phone's Dubai price difference from its USA price, in percent."""
    # Vectorized calculation 1: convert every AED price to USD (1 USD = 3.6725 AED)
    uae_prices = prices[:, 0] / 3.6725
    usa_prices = prices[:, 1]

    # A USA price of 0 or less would mean dividing by zero, so treat it as missing
    usa_prices = np.where(usa_prices <= 0, np.nan, usa_prices)

    # Vectorized calculation 2: percentage difference for every phone at once
    price_difference = ((uae_prices - usa_prices) / usa_prices) * 100

    return price_difference


def calculate_correlation_matrix(smart_phones):
    """Return the 5 x 5 correlation matrix of the columns listed above."""
    arr = smart_phones[columns].dropna().to_numpy(dtype=float)

    if arr.shape[0] < 2:
        raise ValueError("Not enough rows for correlation")

    if np.any(np.std(arr, axis=0) == 0):
        raise ValueError("Constant column detected")

    corr_matrix = np.corrcoef(arr, rowvar=False)

    return corr_matrix
