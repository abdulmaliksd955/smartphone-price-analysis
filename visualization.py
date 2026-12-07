"""Plotting functions (Matplotlib and Seaborn); each one saves its figure in outputs/figures/."""

import seaborn as sns
import matplotlib.pyplot as plt


def plot_price_difference_by_year(smart_phones):
    """Line chart of the average Dubai vs USA price difference (%) for each launch year."""
    price_difference = smart_phones["Price_Difference_Pct"]

    plt.figure()
    sns.lineplot(
        y=price_difference,
        x=smart_phones["Launched Year"],
        errorbar=None,
        marker="o"
    )
    plt.axhline(0, color="gray", linestyle="--", linewidth=1)  # 0% = same price in both markets
    plt.xlabel("Launch Year")
    plt.ylabel("Average Price Difference, Dubai vs USA (%)")
    plt.title("Dubai vs USA Smartphone Launch Prices")
    plt.savefig("outputs/figures/price_difference_by_year.png")
    plt.show()


def plot_usa_price_distribution(smart_phones):
    """Histogram of USA launch prices."""
    plt.figure()
    plt.hist(
        smart_phones["Launched Price (USA)"].dropna(),
        bins=20,
    )
    plt.title("Distribution of Smartphone Launch Prices in the USA")
    plt.xlabel("Launch Price (USD)")
    plt.ylabel("Number of Smartphones")
    plt.savefig("outputs/figures/usa_price_distribution.png")
    plt.show()


def plot_average_price_by_brand(by_brand):
    """Bar chart of the average USA launch price for each brand."""
    # by_brand: the "by_brand" table from PriceSummary (brands with at least 10 phones, sorted by mean price)
    plt.figure()
    sns.barplot(
        x=by_brand.index,
        y=by_brand["mean"]
    )
    plt.xticks(rotation=45)
    plt.xlabel("Brand")
    plt.ylabel("Average Launch Price (USD)")
    plt.title("Average Smartphone Launch Price by Brand")
    plt.savefig("outputs/figures/average_price_by_brand.png", bbox_inches="tight")
    plt.show()


def plot_ram_vs_price(smart_phones):
    """Scatter plot of RAM against USA launch price (one dot per phone)."""
    plt.figure()
    sns.scatterplot(
        data=smart_phones,
        x="RAM",
        y="Launched Price (USA)",
        alpha=0.4  # see-through dots, so places with many phones look darker
    )
    plt.xlabel("RAM (GB)")
    plt.ylabel("Launch Price (USD)")
    plt.title("Relationship Between RAM and Launch Price")
    plt.savefig("outputs/figures/ram_vs_price.png")
    plt.show()


def plot_correlation_matrix(corr_matrix, columns):
    """Heatmap of the correlation matrix, with each value written in its cell."""
    plt.figure()
    sns.heatmap(
        corr_matrix,
        annot=True,
        xticklabels=columns,
        yticklabels=columns,
        cbar_kws={"label": "Correlation coefficient (r)"}
    )
    plt.title("Correlation Between Smartphone Specifications and USA Launch Price")
    plt.savefig("outputs/figures/correlation_matrix.png", bbox_inches="tight")
    plt.show()


def plot_price_ranges_by_brand(brand_segments):
    """100% stacked bar chart of the Budget / Mid-Range / Flagship share within each brand."""
    # brand_segments: one row per brand, one column per price range (percent of the brand's phones)
    brand_segments.plot(
        kind="barh",
        stacked=True,
        color=["#84b9f3", "#257de0", "#0f4a96"],
        edgecolor="white",
        linewidth=2,
        figsize=(8, 4)
    )
    plt.xlabel("Share of the Brand's Phones (%)")
    plt.ylabel("Brand")
    plt.title("Price Ranges Within Each Brand")
    plt.legend(title="Price range", bbox_to_anchor=(1, 1), loc="upper left")
    plt.tight_layout()
    plt.savefig("outputs/figures/price_ranges_by_brand.png")
    plt.show()


def plot_median_price_by_ram(price_by_ram):
    """Bar chart of the median USA launch price for each RAM level."""
    # price_by_ram: the "by_ram" table from SpecificationComparison (index = RAM in GB)
    plt.figure()
    sns.barplot(
        x=[f"{ram:g}" for ram in price_by_ram.index],
        y=price_by_ram["median"]
    )
    plt.xlabel("RAM (GB)")
    plt.ylabel("Median Launch Price (USD)")
    plt.title("Median Smartphone Launch Price by RAM")
    plt.savefig("outputs/figures/median_price_by_ram.png")
    plt.show()


def plot_median_price_by_battery(price_by_battery):
    """Bar chart of the median USA launch price for each battery-capacity group."""
    # price_by_battery: the "by_battery" table from SpecificationComparison (index = battery group)
    plt.figure()
    sns.barplot(
        x=price_by_battery.index,
        y=price_by_battery["median"]
    )
    plt.xlabel("Battery Capacity (mAh)")
    plt.ylabel("Median Launch Price (USD)")
    plt.title("Median Smartphone Launch Price by Battery Capacity")
    plt.savefig("outputs/figures/median_price_by_battery.png")
    plt.show()


def plot_price_per_gb_by_brand(by_brand):
    """Bar chart of the median price per GB of RAM for each brand, highest first."""
    # by_brand: the "by_brand" table from PriceSummary; plot its price per GB column, highest first
    per_gb = by_brand["median_per_gb_ram"].sort_values(ascending=False)
    plt.figure()
    sns.barplot(
        x=per_gb.index,
        y=per_gb
    )
    plt.xticks(rotation=45)
    plt.xlabel("Brand")
    plt.ylabel("Median Price per GB of RAM (USD/GB)")
    plt.title("Median Price per GB of RAM by Brand")
    plt.savefig("outputs/figures/price_per_gb_by_brand.png", bbox_inches="tight")
    plt.show()
