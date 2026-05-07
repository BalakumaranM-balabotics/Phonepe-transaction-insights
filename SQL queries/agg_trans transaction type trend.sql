SELECT Transaction_type, Year,
       SUM(Transaction_amount) AS Total_Amount
FROM agg_trans
GROUP BY Transaction_type, Year
ORDER BY Year;