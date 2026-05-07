SELECT Region, Year, Quarter,
       SUM(Transaction_amount) AS Total_Amount
FROM map_trans
GROUP BY Region, Year, Quarter
ORDER BY Year, Quarter;