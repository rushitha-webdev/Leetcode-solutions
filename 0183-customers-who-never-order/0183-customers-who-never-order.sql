# Write your MySQL query statement below
select name as Customers from Customers 
LEFT JOIN Orders on Customers.id=Orders.customerId
where customerId IS NULL ;
