## Wed 23 Dec: SQL basics

- **What I learned:** SQL basics on the Telco data in SQLite, matched to pandas. WHERE filters rows before grouping, HAVING filters groups after. COUNT(*) counts all rows (7043), COUNT(TotalCharges) skips NULLs (7032). Churn rate per group with CASE WHEN.
- **What confused me:** Why the mean of a 0/1 column is the rate. The sum counts the 1s, and dividing by the number of rows gives the proportion.
- **One interview question I can now answer:** "What is the difference between WHERE and HAVING?"

## Thu 24 Dec: Joins, subqueries, CASE WHEN, window functions

- **What I learned:** An inner join keeps only matches (5517 rows). A left join keeps every customer (7043), with NULL where there is no team (1526 with no internet). Subqueries work in WHERE and HAVING. CASE WHEN makes bands: churn falls from 47% in the first year to 10% after 48 months. Window functions keep every row, while GROUP BY gives one row per group.
- **What confused me:** Longer queries with several steps (I needed another AI tool for one). TotalCharges vs MonthlyCharges in problem 15.
- **One interview question I can now answer:** "How do you get the top 3 customers in each group?"