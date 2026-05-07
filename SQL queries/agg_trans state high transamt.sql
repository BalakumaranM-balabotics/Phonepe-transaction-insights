SELECT State,year,quarter,
       SUM(Transaction_amount) AS Total_Amount
FROM agg_trans
GROUP BY State,year,quarter
ORDER BY Total_Amount DESC;