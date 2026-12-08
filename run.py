import pandas as pd
from pathlib import Path
import sqlite3
import plotly.express as px
import html
import argparse

BASE = Path(__file__).resolve().parent


def analyze(raw):
    d = raw.rename(
        columns={
            "Order ID": "order_id",
            "Order Date": "order_date",
            "Sales": "sales",
            "Profit": "profit",
            "Category": "category",
            "Region": "region",
            "Customer ID": "customer_id",
            "Product Name": "product",
        }
    )
    d = d[
        [
            "order_id",
            "order_date",
            "sales",
            "profit",
            "category",
            "region",
            "customer_id",
            "product",
        ]
    ].copy()
    d["order_date"] = pd.to_datetime(d.order_date, errors="raise")
    for c in ["sales", "profit"]:
        d[c] = pd.to_numeric(d[c], errors="raise")
    assert not d.isna().any().any(), "Investigate missing values before continuing"
    d["month"] = d.order_date.dt.strftime("%Y-%m")
    monthly = d.groupby("month", as_index=False).agg(
        revenue=("sales", "sum"), profit=("profit", "sum")
    )
    category = d.groupby("category", as_index=False).agg(
        revenue=("sales", "sum"), profit=("profit", "sum")
    )
    region = d.groupby("region", as_index=False).agg(
        revenue=("sales", "sum"), profit=("profit", "sum")
    )
    total = d.sales.sum()
    orders = d.order_id.nunique()
    return (
        d,
        {
            "Monthly performance": monthly,
            "Category performance": category,
            "Regional performance": region,
        },
        {
            "Revenue": total,
            "Profit": d.profit.sum(),
            "Orders": orders,
            "Average order value": total / orders if orders else 0,
            "Profit margin %": 100 * d.profit.sum() / total if total else 0,
        },
        [
            ("Monthly performance", "month", "revenue", "line"),
            ("Category performance", "category", "profit", "bar"),
            ("Regional performance", "region", "revenue", "bar"),
        ],
    )


def main():
    parser = argparse.ArgumentParser(description="Build the analytics dashboard.")
    parser.add_argument(
        "dataset",
        nargs="?",
        type=Path,
        default=BASE / "data" / "input.csv",
        help="Path to the downloaded dataset, in quotes if it contains spaces.",
    )
    src = parser.parse_args().dataset
    suffix = src.suffix.lower()
    if suffix not in (".csv", ".xlsx", ".xls"):
        parser.error(
            "Choose a dataset ending in " + ", ".join((".csv", ".xlsx", ".xls"))
        )
    if not src.is_file():
        parser.error(
            f"Dataset not found: {src}. Download it using the README link and pass its path."
        )
    if suffix == ".csv":
        raw = pd.read_csv(src, encoding="utf-8-sig")
    else:
        raw = pd.read_excel(src, sheet_name="Orders")
    data, tables, kpis, charts = analyze(raw)
    out = BASE / "output"
    out.mkdir(exist_ok=True)
    data.to_csv(out / "fact.csv", index=False)
    with sqlite3.connect(out / "analysis.sqlite") as conn:
        data.to_sql("fact", conn, if_exists="replace", index=False)
        for i, query in enumerate(
            (BASE / "sql" / "analysis.sql").read_text().split(";")
        ):
            if query.strip():
                pd.read_sql_query(query, conn).to_csv(
                    out / f"sql_result_{i+1}.csv", index=False
                )
    for i, (name, table) in enumerate(tables.items()):
        table.to_csv(out / f"table_{i+1}.csv", index=False)
    parts = [
        '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Retail Sales & Business Performance</title><style>body{font-family:system-ui;background:#f3f6fa;color:#16304a;margin:0;padding:32px}main{max-width:1200px;margin:auto}.cards{display:flex;gap:12px;flex-wrap:wrap}.kpi,section{background:white;padding:20px;border-radius:10px;margin:12px 0}.kpi{flex:1;min-width:130px}strong{display:block;font-size:26px}small{color:#53677c}</style></head><body><main><h1>Retail Sales & Business Performance</h1>',
        '<p>Public dataset portfolio analysis · Hover and zoom charts to explore</p><div class="cards">',
    ]
    for name, value in kpis.items():
        parts.append(
            f'<div class="kpi"><small>{html.escape(name)}</small><strong>{value:,.2f}</strong></div>'
        )
    parts.append(
        "</div><p>Source rows: "
        + str(len(raw))
        + " · Analyzed rows: "
        + str(len(data))
        + "</p>"
    )
    for i, (name, x, y, kind) in enumerate(charts):
        fig = (px.line if kind == "line" else px.bar)(
            tables[name], x=x, y=y, title=name, template="plotly_white"
        )
        parts.append(
            "<section>"
            + fig.to_html(
                full_html=False,
                include_plotlyjs=True if i == 0 else False,
                config={"responsive": True},
            )
            + "</section>"
        )
    parts.append(
        '<p>Source: <a href="https://public.tableau.com/app/resources/sample-data">https://public.tableau.com/app/resources/sample-data</a></p></main></body></html>'
    )
    (out / "dashboard.html").write_text("".join(parts), encoding="utf-8")
    print("Source rows:", len(raw), "Analyzed rows:", len(data))
    print(kpis)


if __name__ == "__main__":
    main()
