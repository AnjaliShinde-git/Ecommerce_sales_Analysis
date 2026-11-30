from src.data_cleaning import clean_data
from src.analysis import create_summary
from src.visualization import create_charts
import pandas as pd
from pathlib import Path

DATA_PATH = Path("dataset/sales_data.csv")
OUTPUT_PATH = Path("output/reports")

def main():
    print("E-COMMERCE SALES DATA ANALYSIS")
    print("-" * 40)

    df = pd.read_csv(DATA_PATH)
    print(f"Original dataset shape: {df.shape}")

    clean_df, rejected_df = clean_data(df)
    clean_df.to_csv("output/cleaned_sales_data.csv", index=False)
    rejected_df.to_csv("output/rejected_records.csv", index=False)

    summary = create_summary(clean_df)
    OUTPUT_PATH.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH / "business_insights.txt", "w", encoding="utf-8") as file:
        file.write(summary)

    create_charts(clean_df)

    print(f"Cleaned dataset shape: {clean_df.shape}")
    print(f"Rejected records: {len(rejected_df)}")
    print("\\n" + summary)
    print("\\nProject completed. Check the output folder.")

if __name__ == "__main__":
    main()
