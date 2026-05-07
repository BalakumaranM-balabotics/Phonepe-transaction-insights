SELECT State, Year, Quarter,
       SUM(Transaction_amount) AS Total_Amount
FROM agg_trans
GROUP BY State, Year, Quarter
ORDER BY Total_Amount DESC
LIMIT 10;