SELECT State, Year,
       SUM(Insurance_Count) AS Total_Count
FROM map_insurance
GROUP BY State, Year
ORDER BY Year;