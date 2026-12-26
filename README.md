# SWYNEX Task 02 — Analyze Sales and Margins

## Project context
This is a simulated retail profitability exercise using fictional practice data. It is not a real client engagement.

## Deliverables
- `output/analysis-workbook.xlsx` — workbook with monthly/region/category detail, overall summary, category and region-category summaries, validation and clean data.
- `output/monthly-kpis.csv`, `output/category-kpis.csv`, `output/region-category-kpis.csv` — KPI exports.
- `output/cleaned-analysis-data.csv` — Task 01 accepted rows with calculated KPI fields.
- `evidence/validation-template-completed.csv` and `evidence/validation-results.txt` — three validation cases.
- `evidence/run-summary.json` — key totals and findings.
- `src/analyze_sales.py` — reproducible analysis script.

## Tools
Python 3, pandas, NumPy, openpyxl, Excel.

## Method
1. Use `input/task01-clean-transactions.csv`, the accepted clean output from Task 01 (483 rows).
2. Parse dates and derive a YYYY-MM month field.
3. For `returned=0`, calculate net sales = quantity × unit_price and cost = quantity × unit_cost.
4. Gross profit = net sales − cost. Returned rows remain in the transaction-count denominator for return rate but contribute zero net sales and cost.
5. Calculate gross margin = gross profit / net sales; report N/A when net sales is zero.
6. Group by month, category, and region/category. The workbook also includes monthly × region × category detail.

## Assumptions and limitations
- Task 01 accepted cleaned data is used, not a fresh cleaning of the raw file.
- Returned transactions (`returned=1`) are excluded from net sales and cost, as required by the KPI reference sheet and learning guide.
- Return rate = returned valid transactions / all accepted valid transactions.
- Amounts are shown in the source data's numeric units; no currency symbol is assumed because the source does not define one.
- This is synthetic practice data; results are not real-world business performance.
- Validation cases T02 and T03 are controlled negative tests; they do not alter the supplied dataset.

## Reproduce
From this folder:
```bash
pip install -r requirements.txt
python src/analyze_sales.py
```
The script expects `input/task01-clean-transactions.csv` and writes CSV analysis outputs to `output/`.
