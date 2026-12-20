# Write your MySQL query statement below

WITH TMP AS (
    SELECT 
        salary,
        DENSE_RANK() OVER(
            ORDER BY salary DESC
        ) AS rn
    FROM Employee
)

SELECT MAX(salary) AS SecondHighestSalary
FROM TMP
WHERE rn = 2;



