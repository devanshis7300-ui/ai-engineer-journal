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

| Inner join (matches only) | `a.merge(b, on="key")` | `FROM a JOIN b ON a.key = b.key` |
| Left join (keep all of a) | `a.merge(b, on="key", how="left")` | `FROM a LEFT JOIN b ON a.key = b.key` |
| Compare with the average | `df[df["x"] > df["x"].mean()]` | `WHERE x > (SELECT AVG(x) FROM t)` |
| If/else column | `np.where(df["x"] > 80, "high", "low")` | `CASE WHEN x > 80 THEN 'high' ELSE 'low' END` |
| Group average on every row | `groupby("g")["x"].transform("mean")` | `AVG(x) OVER (PARTITION BY g)` |
| Number rows in each group | `sort_values("x", ascending=False).groupby("g").cumcount() + 1` | `ROW_NUMBER() OVER (PARTITION BY g ORDER BY x DESC)` |
| Rank with ties | `df["x"].rank(method="min", ascending=False)` | `RANK() OVER (ORDER BY x DESC)` |
| Running total | `sort_values("day")["n"].cumsum()` | `SUM(n) OVER (ORDER BY day)` |

**Top 3 per group:** number the rows in a CTE, then filter outside it, because WHERE can't use a window function.

    WITH ranked AS (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY g ORDER BY x DESC) AS rn
        FROM t
    )
    SELECT * FROM ranked WHERE rn <= 3