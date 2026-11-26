# Order Insights Assignment (Week 3)
![Dashboard](output/dashboard_screenshot.png)

Cleaning, exploring and visualising an e-commerce orders dataset with pandas, Seaborn/Matplotlib and Streamlit.

## Project structure

| File / folder | Purpose |
|---|---|
| `data/orders_raw.csv` | Original raw data (never modified) |
| `data/orders_clean.csv` | Cleaned data produced by `cleaning.py` |
| `explore_raw.py` | Q2-Q3: open the dataset and check data quality |
| `cleaning.py` | Q4-Q7: `clean_orders(df)` function, cleaned CSV and quality report |
| `analysis.py` | Q8: mean/median/std, groupby, value_counts, crosstab |
| `charts.py` | Q9: three charts saved as PNG |
| `app.py` | Q10: Streamlit dashboard |
| `output/` | Quality report, chart images, dashboard screenshot |

## How to run

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1          # Mac/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt

python explore_raw.py
python cleaning.py
python analysis.py
python charts.py
python -m streamlit run app.py
```

## Data quality issues found (Q3)

While checking the raw data, I noticed three main problems:

1. **Inconsistent text in region and category.** The same value was written in different ways, for example `south ` with an extra space and `home` in lowercase. This gave 8 unique values in each column instead of 4, which would split the groupby and crosstab results.
2. **Missing and invalid values.** `quantity` had 5 missing values, `delivery_days` had 7 and `status` had 3. Some columns also held text instead of real values: `order_date` contained `not_available` (9 rows) and `unit_price` contained `unknown` (4 rows), so unit_price was read as text instead of numbers.
3. **Duplicate rows and invalid order values.** There were 3 duplicate rows, and some orders had a negative `order_value`, which is not valid for a sale.

## Cleaning summary
- Rows before cleaning: 223
- Rows after cleaning: 195
- Rows removed: 28

Rows with a missing `delivery_days` were kept, as required.
