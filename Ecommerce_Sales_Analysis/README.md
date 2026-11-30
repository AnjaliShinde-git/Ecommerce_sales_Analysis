# E-Commerce Sales Data Analysis

## Project overview
This beginner-to-intermediate Data Analyst project uses a sample e-commerce orders dataset. It demonstrates data loading, data cleaning, validation, KPI calculation, exploratory analysis, charts, and business recommendations.

**Important:** The included dataset is synthetic sample data created for learning. It is not real company/customer data.

## Tools
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Visual Studio Code

## Folder structure
```text
Ecommerce_Sales_Analysis/
├── dataset/
│   └── sales_data.csv
├── src/
│   ├── __init__.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   └── visualization.py
├── output/
│   ├── charts/
│   └── reports/
├── main.py
└── requirements.txt
```

## How to run in VS Code
1. Extract the ZIP file.
2. Open the `Ecommerce_Sales_Analysis` folder in VS Code.
3. Open Terminal.
4. Install libraries:
   ```bash
   python -m pip install -r requirements.txt
   ```
5. Run:
   ```bash
   python main.py
   ```

## What the project does
1. Reads the CSV dataset.
2. Standardizes column names and text values.
3. Converts dates and numeric columns.
4. Removes duplicate order IDs.
5. Separates invalid rows into a rejected-records file.
6. Calculates sales as `quantity * price`.
7. Calculates revenue, order count, units sold, and average order value.
8. Creates monthly, product, and regional sales charts.
9. Writes business insights to a text report.

## Output files
After running `main.py`, check:
- `output/cleaned_sales_data.csv`
- `output/rejected_records.csv`
- `output/charts/monthly_sales.png`
- `output/charts/product_sales.png`
- `output/charts/region_sales.png`
- `output/reports/business_insights.txt`

## Interview explanation
"I completed an E-Commerce Sales Data Analysis project using Python and Pandas. I cleaned the dataset by handling duplicate orders, invalid dates, missing values, and invalid quantity or price values. Then I calculated sales KPIs and analyzed product, regional, and monthly revenue. I created charts and prepared business recommendations from the results."

## Learning note
The sample dataset is intentionally small and contains a few data-quality issues for practice. For a portfolio project, explain that it is a self-created practice dataset and do not describe it as confidential company data.
project updated.