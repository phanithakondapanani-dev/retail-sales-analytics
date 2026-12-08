# Retail Sales & Business Performance

Compare revenue and profit across months, regions, and product categories.

## Run the dashboard

Download the dataset from [Tableau Public sample data](https://public.tableau.com/app/resources/sample-data?qt-overview_resources=1). Download **Superstore Sales**. Use the Excel workbook directly (the script reads the **Orders** tab). An Orders CSV also works. Keep the original filename.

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

## Validated sample results

9,994 order lines, 5,009 distinct orders, $2,297,200.86 in sales, and $286,397.02 in profit (12.47% margin). Workbook versions can differ.

## Project files

- `run.py` loads the data, calculates metrics, runs the SQLite queries, and builds the interactive Plotly dashboard.
- `sql/analysis.sql` contains the analysis queries.
- [Power BI instructions](powerbi.md) and [interview practice](interview.md) are optional.
- [Dataset details](data/README.md) list the required columns. Keep raw data and row-level exports local.

The starter implementation was AI-assisted. Review the analysis and explain the checks in your own words when presenting it.
