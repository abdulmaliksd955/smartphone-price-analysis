import os
import seaborn as sns
import matplotlib.pyplot as plt


def plot_price_difference_by_year(smart_phones):
    price_difference = smart_phones["Price_Difference_Pct"]

    plt.figure()
    sns.lineplot(
        y=price_difference,
        x=smart_phones["Launched Year"],
        errorbar=None,
        marker="o"
    )
    plt.xlabel("Launch Year")
    plt.ylabel("Price Difference (%)")
    plt.title("Dubai vs USA Smartphone Launch Prices")
    plt.savefig("outputs/figures/price_difference_by_year.png")
    plt.show()


def plot_usa_price_distribution(smart_phones):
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


def plot_average_price_by_brand(smart_phones, by_brand):
    filtered_phones = smart_phones[
        smart_phones["Company Name"].isin(by_brand.index)
    ]

    plt.figure()
    sns.barplot(
        data=filtered_phones,
        x="Company Name",
        y="Launched Price (USA)",
        order=by_brand.index,
        errorbar=None
    )
    plt.xticks(rotation=45)
    plt.ylabel("Average Launch Price (USD)")
    plt.title("Average Smartphone Launch Price by Brand")
    plt.tight_layout()
    plt.savefig("outputs/figures/average_price_by_brand.png")
    plt.show()


def plot_ram_vs_price(smart_phones):
    plt.figure()
    sns.scatterplot(
        data=smart_phones,
        x="RAM",
        y="Launched Price (USA)"
    )
    plt.xlabel("RAM (GB)")
    plt.ylabel("Launch Price (USD)")
    plt.title("Relationship Between RAM and Launch Price")
    plt.savefig("outputs/figures/ram_vs_price.png")
    plt.show()


def plot_correlation_matrix(corr_matrix, columns):
    plt.figure()
    sns.heatmap(
        corr_matrix,
        annot=True,
        xticklabels=columns,
        yticklabels=columns
    )
    plt.title("Correlation Between Smartphone Specifications and USA Launch Price")
    plt.savefig("outputs/figures/correlation_matrix.png")
    plt.show()


def plot_price_ranges_by_brand(brand_segments):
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
def plot_price_per_gb_by_brand(smart_phones, by_brand):
    filtered_phones = smart_phones[
        smart_phones["Company Name"].isin(by_brand.index)
    ]

    plt.figure()
    sns.barplot(
        data=filtered_phones,
        x="Company Name",
        y="price_per_gb_ram",
        order=by_brand.index,
        errorbar=None
    )
    plt.xticks(rotation=45)
    plt.ylabel("Average Price per GB of RAM (USD/GB)")
    plt.title("Average Price per GB of RAM by Brand")
    plt.tight_layout()
    plt.savefig("outputs/figures/price_per_gb_by_brand.png")
    plt.show()

def plot_figures(smart_phones, corr_matrix, columns):
    os.makedirs("outputs/figures", exist_ok=True)

    plot_price_difference_by_year(smart_phones)
    plot_usa_price_distribution(smart_phones)
    plot_average_price_by_brand(smart_phones)
    plot_ram_vs_price(smart_phones)
    plot_correlation_matrix(corr_matrix, columns)