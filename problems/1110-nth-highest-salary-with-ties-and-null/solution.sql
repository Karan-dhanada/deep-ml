
SELECT salary
from ( select distinct salary , dense_rank() over (order by salary desc) as rnk from employee) as temp
where rnk = 3;
