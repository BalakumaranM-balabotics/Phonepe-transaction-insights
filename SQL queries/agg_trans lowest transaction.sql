SELECT State,
       SUM(Transaction_amount) AS Total_Amount
FROM agg_trans
GROUP BY State
ORDER BY Total_Amount ASC;