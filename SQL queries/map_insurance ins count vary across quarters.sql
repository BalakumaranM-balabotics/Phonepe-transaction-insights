SELECT Region, Year, Quarter,
       SUM(Insurance_Count) AS Total_Count
FROM map_insurance
GROUP BY Region, Year, Quarter
ORDER BY Region, Year, Quarter;