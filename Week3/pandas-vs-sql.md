# pandas vs SQL

| Job | pandas | SQL |
|---|---|---|
| Pick columns | `df[["tenure", "Churn"]]` | SELECT tenure, Churn |
| Filter rows | `df[df["tenure"] > 12]` | WHERE tenure > 12 |
| Combine two filters | `(cond1) & (cond2)` | WHERE Cond1 AND Cond2 |
| Sort, highest first | `sort_values("tenure", ascending=False)` | ORDER BY Tenure DESC |
| First 5 rows | `head(5)` | LIMIT 5 |
| Group | `groupby("Contract")` | GROUP BY Contract |
| Filter groups | filter after `agg` | Having COUNT(*) > 1000 |
| Count all rows | `len(df)` | COUNT(*)|
| Count non-missing | `df["TotalCharges"].count()` | COUNT(TotalCharges) |
| Find missing values | `df[df["TotalCharges"].isna()]` |WHERE TotalCharges IS NULL |

