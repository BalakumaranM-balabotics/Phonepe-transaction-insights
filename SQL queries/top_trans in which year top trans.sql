SELECT Year, Level, Region,
	SUM(Amount) AS Total_Amount
FROM top_trans
GROUP BY Year, Level, Region
ORDER BY Total_Amount DESC;