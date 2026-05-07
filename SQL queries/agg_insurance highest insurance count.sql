SELECT State,insurance_count,
	 SUM(insurance_amount) AS Total_Amount       
FROM agg_insurance
GROUP BY State,insurance_count
ORDER BY insurance_count DESC;