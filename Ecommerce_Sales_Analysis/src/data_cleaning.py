import pandas as pd

def clean_data(df):
    """Clean the sales data and separate invalid records."""
    data = df.copy()

    # Standardize column names and text values.
    data.columns = [column.strip().lower() for column in data.columns]
    text_columns = ["product", "category", "region", "sales_channel"]
    for column in text_columns:
        data[column] = data[column].astype("string").str.strip().str.title()

    # Convert date and numeric columns.
    data["order_date"] = pd.to_datetime(data["order_date"], errors="coerce")
    data["quantity"] = pd.to_numeric(data["quantity"], errors="coerce")
    data["price"] = pd.to_numeric(data["price"], errors="coerce")

    # Remove duplicate order IDs, keeping the first record.
    data = data.drop_duplicates(subset=["order_id"], keep="first")

    # Mark rows that fail basic validation.
    invalid = (
        data["order_date"].isna()
        | data["quantity"].isna()
        | data["price"].isna()
        | (data["quantity"] <= 0)
        | (data["price"] <= 0)
        | data["region"].isin(["Unknown", "<NA>"])
    )

    rejected = data[invalid].copy()
    rejected["rejection_reason"] = "Invalid date, missing value, non-positive quantity/price, or unknown region"

    clean = data[~invalid].copy()
    clean["sales"] = clean["quantity"] * clean["price"]
    clean["month"] = clean["order_date"].dt.to_period("M").astype(str)

    return clean, rejected
