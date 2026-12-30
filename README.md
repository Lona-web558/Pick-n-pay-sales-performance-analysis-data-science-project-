# Pick-n-pay-sales-performance-analysis-data-science-project-

# Pick n Pay sales performance review, FY2025

A web dashboard comparing Pick n Pay Group’s published FY2025 results (53 weeks to 2 March 2025) with FY2024 (52 weeks). This is an independent portfolio project, not affiliated with Pick n Pay.

**Tools:** Python, pandas, SQL (SQLite), openpyxl, HTML, CSS and JavaScript.

## 1. Business problem
Did Pick n Pay’s performance improve in FY2025, what drove the change, and where is it still weak?

## 2. Dataset
Figures were transcribed by hand from screenshots of the Pick n Pay FY2025 annual financial statements (picknpayinvestor.co.za). They cover turnover, profit, costs, the balance sheet and cash flows, in R millions. Boxer gross profit is derived as Group less Pick n Pay.

## 3. Data cleaning
- Converted accounting text to numbers: removed spaces and turned bracketed values into negatives.
- Reshaped the data to one row per section, item and year.
- Checked for duplicates and reconciled segment and income statement totals.
- **Missing values:** the selected figures had none.
- **Outliers:** none were removed, because large movements in published results are real events to explain.

## 4. Exploratory data analysis
- Group turnover rose 5.6% as reported, or 3.2% on a 52-week basis.
- On a 52-week basis, Boxer grew 10.4% while the Pick n Pay segment declined 0.3%.
- Trading profit rose from R405m to R1 759m. Of the R1 354m improvement, R974m came from a smaller Pick n Pay loss and R380m from Boxer.
- Pick n Pay still made a trading loss of R549m.
- The credit loss allowance fell from R634m to R204m, while employee costs rose 5.7%.
- Gross debt fell from R11.4bn to R1.15bn. The report links the recapitalisation to a rights offer and the Boxer listing.
- Cash from operating activities fell from R2 481m to R2 142m.

Profit and cost comparisons are as reported, so FY2025 includes an extra week.

## 5. Modelling
No predictive model was used. Two years of annual figures are too few to train or test one. The analysis is descriptive: growth rates and margins calculated with SQL.

## 6. Evaluation
There is no model performance to measure. Data quality was checked through the total reconciliations in `pipeline.py`. These do not verify every balance sheet or cash flow figure.

## 7. Visualisation
`dashboard.html` shows KPI cards and comparison charts, with filters for segment and 52- or 53-week turnover.

| Group margin | FY2024 | FY2025 |
|---|---|---|
| Gross | 18.1% | 18.3% |
| Trading | 0.4% | 1.5% |

The report states an FY2025 gross margin of 18.4%; dividing the rounded R million figures gives 18.3%.

## 8. Recommendations
- **Fix the Pick n Pay segment first:** review loss-making stores and track like-for-like sales and trading margin.
- **Keep growing Boxer carefully:** check that new stores protect its 5.5% trading margin.
- **Watch cash and costs:** monitor operating cash flow, employee costs and franchise credit quality.

These are suggestions from high-level public figures and would need store-level data to confirm.

## Run it
```bash
pip install pandas openpyxl
python pipeline.py
```
This reads `raw_data.csv`, `queries.sql` and `template.html`, then writes `pnp.db`, `pnp_fy2025.xlsx` and `dashboard.html`. It overwrites the last two, so make design changes in `template.html`. Open `dashboard.html` in a browser.

## Modelling

A driver-based scenario model estimates FY2026 trading profit from sales growth, gross margin and expense growth. 

The model is under evaluation, it hasn't been tested against real world figures. 


