## Wed 23 Dec: SQL basics

- **What I learned:** SQL basics on the Telco data in SQLite, matched to pandas. WHERE filters rows before grouping, HAVING filters groups after. COUNT(*) counts all rows (7043), COUNT(TotalCharges) skips NULLs (7032). Churn rate per group with CASE WHEN.
- **What confused me:** Why the mean of a 0/1 column is the rate. The sum counts the 1s, and dividing by the number of rows gives the proportion.
- **One interview question I can now answer:** "What is the difference between WHERE and HAVING?"