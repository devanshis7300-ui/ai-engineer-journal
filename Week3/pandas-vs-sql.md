# pandas vs SQL

| Job | pandas | SQL |
|---|---|---|
| Pick columns | `df[["tenure", "Churn"]]` | |
| Filter rows | `df[df["tenure"] > 12]` | |
| Combine two filters | `(cond1) & (cond2)` | |
| Sort, highest first | `sort_values("tenure", ascending=False)` | |
| First 5 rows | `head(5)` | |
| Group | `groupby("Contract")` | |
| Filter groups | filter after `agg` | |
| Count all rows | `len(df)` | |
| Count non-missing | `df["TotalCharges"].count()` | |
| Find missing values | `df[df["TotalCharges"].isna()]` | |

SELECT tenure, Churn
WHERE tenure > 12
WHERE Cond1 AND Cond2
ORDER BY Tenure DESC
LIMIT 5
GROUP BY Contract
Having COUNT(*) > 1000
WHERE COUNT(TotalCharges) IS NULL
