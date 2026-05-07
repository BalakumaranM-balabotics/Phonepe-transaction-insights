SELECT State, Region,
       SUM(Insurance_Count) AS Total_Count
FROM map_insurance
GROUP BY State, Region
ORDER BY State, Total_Count DESC;