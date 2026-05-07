SELECT Year, insurance_count,
       SUM(insurance_amount) AS Total_Amount
FROM agg_insurance
GROUP BY Year, insurance_count
ORDER BY Year;