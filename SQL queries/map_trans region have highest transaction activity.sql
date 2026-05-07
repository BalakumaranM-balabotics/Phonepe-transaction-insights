SELECT Region,State,
       SUM(Transaction_amount) AS Total_Amount
FROM map_trans
GROUP BY Region, State
ORDER BY Total_Amount DESC;