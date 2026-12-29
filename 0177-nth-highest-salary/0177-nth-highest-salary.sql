CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
    SET n=n-1;
  RETURN (
      # Write your MySQL query statement below.
      select IFNULL(
        (select DISTINCT(salary) from Employee 
        ORDER BY salary DESC 
        LIMIT n,1),null
      )
        );
END