SELECT State, Region,
       SUM(Transaction_amount) AS Total_Amount
FROM map_trans
GROUP BY State, Region
ORDER BY Total_Amount DESC;