SELECT Year, Quarter,
       SUM(Transaction_amount) AS Total_Amount
FROM agg_trans
GROUP BY Year, Quarter
ORDER BY Year, Quarter;