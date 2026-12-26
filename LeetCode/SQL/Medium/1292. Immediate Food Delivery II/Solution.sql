# Write your MySQL query statement below

WITH CTE AS (
    SELECT 
        customer_id,
        MIN(order_date) AS first_order
    FROM Delivery
    GROUP BY customer_id
)

SELECT 
    ROUND(
        COUNT(CASE 
            WHEN D.order_date = D.customer_pref_delivery_date 
            THEN 1 
        END) * 100.0 / COUNT(*),
        2
    ) AS immediate_percentage
FROM Delivery D
JOIN CTE C
ON D.customer_id = C.customer_id
AND D.order_date = C.first_order;