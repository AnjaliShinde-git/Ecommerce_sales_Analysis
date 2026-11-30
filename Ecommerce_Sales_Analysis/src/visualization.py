import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

CHART_DIR = Path("output/charts")

def create_charts(df):
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Monthly revenue
    monthly = df.groupby("month")["sales"].sum().sort_index()
    plt.figure(figsize=(9, 5))
    monthly.plot(kind="bar")
    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue (Rs.)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "monthly_sales.png")
    plt.close()

    # 2. Revenue by product
    products = df.groupby("product")["sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    products.plot(kind="bar")
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "product_sales.png")
    plt.close()

    # 3. Revenue by region
    regions = df.groupby("region")["sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(7, 5))
    regions.plot(kind="bar")
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue (Rs.)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "region_sales.png")
    plt.close()
