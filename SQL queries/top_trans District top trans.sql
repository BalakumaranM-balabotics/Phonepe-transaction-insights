SELECT Level, Region,
	SUM(Amount) AS Total_Amount
FROM top_trans
WHERE Level = 'District'
GROUP BY Level, Region
ORDER BY Total_Amount DESC;