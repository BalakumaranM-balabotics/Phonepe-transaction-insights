SELECT Level, Region, Year, Quarter,
       SUM(Count) AS Total_Count
FROM top_trans
WHERE Level = 'District'
GROUP BY Level, Region, Year, Quarter
ORDER BY Total_Count DESC;