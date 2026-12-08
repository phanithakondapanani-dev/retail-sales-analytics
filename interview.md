# Interview practice

Explain the business goal in 30 seconds, the dataset grain, cleaning choices, metric definitions, three observed findings and a limitation. Walk through one SQL query line by line.

Why use distinct order IDs instead of row count? Each order can contain multiple lines.
Why use total profit divided by total sales? Averaging line margins misweights small transactions.
How do you investigate high sales but low profit? Compare product and region mix, then investigate discounts if available.

## Exercises
1. Run the project yourself and reconcile dashboard totals with SQL output.
2. Add a new grouping or filter and explain how it changes the interpretation.
3. Rewrite one aggregation independently in SQL or Excel.
4. Create a Power BI report from the fact CSV and compare totals.
5. Record three measured insights and actionable recommendations, then discuss potential confounders.
6. Explain accurately which parts were AI-assisted and which you implemented or modified.
