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

1. **Inconsistent text:** region and category had extra spaces and mixed capitalisation (e.g. `south `, `home`), so the same value appeared as several different ones.
2. **Missing and invalid values:** `quantity` (5), `delivery_days` (7) and `status` (3) had missing values. `order_date` contained `not_available` and `unit_price` contained `unknown`, so those columns were read as text.
3. **Duplicates and invalid amounts:** 3 duplicate rows, and several orders had a negative `order_value`.

## Cleaning summary

- Rows before cleaning: 223
- Rows after cleaning: 195
- Rows removed: 28

Rows with a missing `delivery_days` were kept, as required.
