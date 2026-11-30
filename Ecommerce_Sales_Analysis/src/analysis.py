import pandas as pd

def create_summary(df):
    """Create key sales metrics and plain-language business insights."""
    total_sales = df["sales"].sum()
    total_orders = df["order_id"].nunique()
    total_units = df["quantity"].sum()
    average_order_value = total_sales / total_orders if total_orders else 0

    product_sales = df.groupby("product")["sales"].sum().sort_values(ascending=False)
    region_sales = df.groupby("region")["sales"].sum().sort_values(ascending=False)
    monthly_sales = df.groupby("month")["sales"].sum().sort_values(ascending=False)

    top_product = product_sales.index[0] if not product_sales.empty else "N/A"
    top_region = region_sales.index[0] if not region_sales.empty else "N/A"
    best_month = monthly_sales.index[0] if not monthly_sales.empty else "N/A"

    lines = [
        "E-COMMERCE SALES BUSINESS SUMMARY",
        "=" * 38,
        f"Total revenue: Rs. {total_sales:,.2f}",
        f"Total valid orders: {total_orders}",
        f"Total units sold: {total_units:,.0f}",
        f"Average order value: Rs. {average_order_value:,.2f}",
        "",
        f"Top product by revenue: {top_product}",
        f"Top region by revenue: {top_region}",
        f"Highest revenue month: {best_month}",
        "",
        "BUSINESS RECOMMENDATIONS",
        "- Keep sufficient stock of products that generate the highest revenue.",
        "- Compare regional performance and plan local promotions for lower-performing regions.",
        "- Review monthly sales trends before planning inventory and campaigns.",
        "- Continue checking data quality so business reports are reliable."
    ]
    return "\\n".join(lines)
