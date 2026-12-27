
SELECT department , name , salary , rnk
from ( select department , name, salary, dense_rank() over (partition by department order by salary desc) as rnk from employees ) as temp
where rnk <= 3;
