SELECT Region,
       SUM(Insurance_Count) AS Total_Count
FROM map_insurance
GROUP BY Region
ORDER BY Total_Count DESC;