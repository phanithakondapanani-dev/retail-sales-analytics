# Retail Sales & Business Performance

Compare revenue and profit across months, regions, and product categories.

## Findings

Superstore recorded **$2,297,200.86 in sales** and **$286,397.02 in profit** across 5,009 orders and 9,994 order lines. The overall profit margin was 12.47%.

- **West led regional sales** at $725,457.82 and earned a 14.94% margin.
- **Central had the lowest regional margin** at 7.92% on $501,239.89 in sales. Review the region's product and discount mix to understand the gap.
- **Technology led category profit** at $145,454.95. Furniture generated $18,451.27 in profit on $741,999.80 in sales.

## Dashboard preview

![Retail dashboard showing sales and profit KPIs, monthly revenue, category profit, and regional revenue](docs/images/dashboard.png)

## Dataset and attribution

The analysis uses Tableau's fictitious **Superstore Sales** sample. Download the workbook from [Tableau Public sample data](https://public.tableau.com/app/resources/sample-data?qt-overview_resources=1). Results were validated on this [copy of the Superstore workbook](https://github.com/jillwurz/Tableau/blob/master/Sample%20-%20Superstore.xls). Other workbook editions may produce different totals.

## Run the dashboard

Download the Superstore workbook. The script reads its **Orders** tab. An exported Orders CSV also works. Keep the original filename.

Open a terminal in this project folder. With Python 3.10 or newer, use the block for your computer. Replace the quoted example with the actual file path.

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py "/path/to/Sample - Superstore.xls"
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe run.py "C:\path\to\Sample - Superstore.xls"
```

Open `output/dashboard.html` in your browser. For future runs, use just the last command. The `output/` folder also contains the cleaned data, summary tables, and SQL results.

## Validation

The pipeline ran end to end on the sample above. Headline metrics and SQL exports were checked against calculations from the source file, and all three dashboard charts were rendered in Chrome.

## Project files

- `run.py` loads the data, calculates metrics, runs the SQLite queries, and builds the interactive Plotly dashboard.
- `sql/analysis.sql` contains the analysis queries.
- [Power BI instructions](powerbi.md) and [interview practice](interview.md) are optional.
- [Dataset details](data/README.md) list the required columns. Keep raw data and row-level exports local.

The starter implementation was AI-assisted. Review the analysis and explain the checks in your own words when presenting it.
