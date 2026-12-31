SELECT employee_id, emp_name, department, salary
FROM (
  SELECT * , DENSE_RANK() OVER (ORDER BY salary DESC) AS salary_rank
  FROM employees
)ranked
WHERE salary_rank = 2;
