SELECT State, Year, Quarter,
       SUM(insurance_amount) AS Total_Amount
FROM agg_insurance
GROUP BY State, Year, Quarter
ORDER BY Total_Amount DESC;