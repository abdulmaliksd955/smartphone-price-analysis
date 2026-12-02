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


def plot_average_price_by_brand(smart_phones):
    plt.figure()
    sns.barplot(
        data=smart_phones,
        x='Company Name',
        y='Launched Price (USA)',
        errorbar=None
    )
    plt.xticks(rotation=45)
    plt.ylabel("Average Launch Price (USD)")
    plt.title("Average Smartphone Launch Price by Brand")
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

def plot_figures(smart_phones, corr_matrix, columns):
    os.makedirs("outputs/figures", exist_ok=True)

    plot_price_difference_by_year(smart_phones)
    plot_usa_price_distribution(smart_phones)
    plot_average_price_by_brand(smart_phones)
    plot_ram_vs_price(smart_phones)
    plot_correlation_matrix(corr_matrix, columns)