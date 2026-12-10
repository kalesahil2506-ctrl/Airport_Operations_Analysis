-- COMMON TABLE EXPRESSION (CTE)

-- city stand for comman table expression 
-- cte is used to create a temporary result set 
-- that we can use inside a select query 

-- CTE is created using the WITH KEYWORD 


-- SYNTAX

-- WITH cte_name AS
-- (
-- 	SELECT colunm1,colunm2
--     FROM table_name
--     WHERE condition
-- )
-- SELECT * FROM cte_name




use view_and_indexes;

CREATE TABLE Products (
    product_id INT,
    product_name VARCHAR(50),
    category VARCHAR(30),
    price INT,
    stock INT
);

INSERT INTO Products VALUES
(1, 'Laptop', 'Electronics', 60000, 10),
(2, 'Mobile', 'Electronics', 30000, 20),
(3, 'Tablet', 'Electronics', 25000, 15),
(4, 'Keyboard', 'Accessories', 3000, 50),
(5, 'Mouse', 'Accessories', 2000, 60),
(6, 'Headphones', 'Accessories', 5000, 30),
(7, 'Chair', 'Furniture', 8000, 12),
(8, 'Table', 'Furniture', 12000, 8),
(9, 'Sofa', 'Furniture', 35000, 5),
(10, 'Monitor', 'Electronics', 22000, 18);



select * from products;
-- find product whose price is greter than 20000

with expensive_product as(
select * from products
where  price > 20000
)
select * From expensive_product ;


-- create a cte to display product name and prize 

with product_name as(
select product_name ,price  from products

)
select * From product_name  ;


with  product_list  as(
select * from products
)
select * from product_list 
order by price desc;


-- create  a calculated total stock 
-- availbal product table 

with stock_tota as(
select  Sum(stock) from products
)
select * from stock_tota;




with category_avgg as(
select avg(price),category from products 
group by category 
)
select * from  category_avgg






--





