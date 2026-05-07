SELECT Year, Quarter,
       SUM(insurance_amount) AS Total_Amount
FROM agg_insurance
GROUP BY Year, Quarter
ORDER BY Year, Quarter;