SELECT Level, Region, Year, Quarter,
       SUM(Amount) AS Total_amount
FROM top_trans
GROUP BY Level, Region, Year, Quarter
ORDER BY Total_amount DESC;