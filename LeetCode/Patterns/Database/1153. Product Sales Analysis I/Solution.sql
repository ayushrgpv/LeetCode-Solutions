# Write your MySQL query statement below
select Product.Product_name , Sales.year ,Sales.price from Sales left join Product on Sales.product_id = Product.product_id;
