WITH salary_rank AS (
    SELECT * ,
    DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
    FROM employees
)
SELECT employee_id, emp_name, department, salary
FROM salary_rank 
WHERE rnk = 3;
