import numpy as np
import pandas as pd

columns = [
    "RAM",
    "Mobile Weight",
    "Battery Capacity",
    "Screen Size",
    "Launched Price (USA)"
]


def prepare_prices(smart_phones):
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
    prices = smart_phones[[
        "Launched Price (Dubai)",
        "Launched Price (USA)"
    ]].to_numpy(dtype=float, na_value=np.nan)


    return prices


def calculate_price_difference(prices):
    # Convert the AED price to USD with 1 USD = 3.6725 AED
    uae_prices = prices[:, 0] / 3.6725 # vector calculations 1
    usa_prices = prices[:, 1]

    # 
    usa_prices = np.where(usa_prices <= 0, np.nan, usa_prices)

    price_difference = ((uae_prices - usa_prices) / usa_prices) * 100 # vector calculations 2 vector calculations 2

    return price_difference


def calculate_correlation_matrix(smart_phones):
    arr = smart_phones[columns].dropna().to_numpy(dtype=float)

    if arr.shape[0] < 2:
        raise ValueError("Not enough rows for correlation")

    if np.any(np.std(arr, axis=0) == 0):
        raise ValueError("Constant column detected")


    corr_matrix = np.corrcoef(arr, rowvar=False)

    return corr_matrix
