-- Step 1: Create Table
CREATE TABLE sales (
    order_id INT,
    order_date DATE,
    customer_id VARCHAR(10),
    product VARCHAR(50),
    category VARCHAR(50),
    price DECIMAL(10,2),
    quantity INT,
    region VARCHAR(20),
    revenue DECIMAL(10,2)
);

-- Step 2: Insert Data
INSERT INTO sales (order_id, order_date, customer_id, product, category, price, quantity, region, revenue)
VALUES 
(1001, '2024-01-05', 'C001', 'Laptop Pro', 'Electronics', 1200, 1, 'North', 1200),
(1002, '2024-01-06', 'C002', 'Wireless Mouse', 'Electronics', 25, 2, 'South', 50),
(1003, '2024-01-07', 'C003', 'Office Chair', 'Furniture', 180, 1, 'East', 180),
(1004, '2024-01-08', 'C001', 'USB-C Hub', 'Electronics', 45, 1, 'North', 45),
(1005, '2024-01-10', 'C004', 'Standing Desk', 'Furniture', 350, 1, 'West', 350),
(1006, '2024-01-12', 'C005', 'Keyboard', 'Electronics', 50, 2, 'South', 100),
(1007, '2024-01-15', 'C006', 'Monitor 27"', 'Electronics', 400, 3, 'North', 1200),
(1008, '2024-01-18', 'C007', 'Desk Lamp', 'Stationery', 15, 5, 'East', 75),
(1009, '2024-01-20', 'C008', 'Notebook', 'Stationery', 10, 10, 'West', 100),
(1010, '2024-01-22', 'C009', 'Office Chair', 'Furniture', 180, 2, 'South', 360),
(1011, '2024-01-25', 'C010', 'Laptop Pro', 'Electronics', 1200, 1, 'North', 1200),
(1012, '2024-01-27', 'C001', 'Wireless Mouse', 'Electronics', 25, 1, 'North', 25),
(1013, '2024-02-01', 'C002', 'Standing Desk', 'Furniture', 350, 2, 'West', 700),
(1014, '2024-02-03', 'C003', 'Keyboard', 'Electronics', 50, 1, 'East', 50),
(1015, '2024-02-05', 'C004', 'Monitor 27"', 'Electronics', 400, 1, 'South', 400),
(1016, '2024-02-08', 'C005', 'Notebook', 'Stationery', 10, 15, 'North', 150),
(1017, '2024-02-10', 'C006', 'Desk Lamp', 'Stationery', 15, 4, 'East', 60),
(1018, '2024-02-12', 'C007', 'Laptop Pro', 'Electronics', 1200, 1, 'South', 1200),
(1019, '2024-02-15', 'C008', 'Office Chair', 'Furniture', 180, 1, 'West', 180),
(1020, '2024-02-18', 'C009', 'USB-C Hub', 'Electronics', 45, 2, 'North', 90),
(1021, '2024-02-20', 'C010', 'Monitor 27"', 'Electronics', 400, 2, 'South', 800),
(1022, '2024-02-22', 'C001', 'Notebook', 'Stationery', 10, 20, 'North', 200),
(1023, '2024-03-01', 'C002', 'Desk Lamp', 'Stationery', 15, 6, 'East', 90),
(1024, '2024-03-03', 'C003', 'Laptop Pro', 'Electronics', 1200, 1, 'West', 1200),
(1025, '2024-03-05', 'C004', 'Wireless Mouse', 'Electronics', 25, 3, 'South', 75),
(1026, '2024-03-08', 'C005', 'Standing Desk', 'Furniture', 350, 1, 'North', 350),
(1027, '2024-03-10', 'C006', 'Keyboard', 'Electronics', 50, 2, 'East', 100),
(1028, '2024-03-12', 'C007', 'Monitor 27"', 'Electronics', 400, 1, 'North', 400),
(1029, '2024-03-15', 'C008', 'Office Chair', 'Furniture', 180, 1, 'West', 180),
(1030, '2024-03-18', 'C009', 'Laptop Pro', 'Electronics', 1200, 1, 'South', 1200);

-- Step 3: Queries

-- 1. Total Revenue
SELECT SUM(revenue) AS total_revenue FROM sales;

-- 2. Revenue by Category
SELECT category, SUM(revenue) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;

-- 3. Top 5 Products by Revenue
SELECT product, SUM(revenue) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 5;

-- 4. Revenue by Region
SELECT region, SUM(revenue) AS total_revenue
FROM sales
GROUP BY region;

-- 5. Monthly Revenue
SELECT strftime('%Y-%m', order_date) AS month, SUM(revenue) AS total_revenue
FROM sales
GROUP BY month
ORDER BY month;

-- 6. Customers with spending above average
SELECT customer_id, SUM(revenue) AS total_spending
FROM sales
GROUP BY customer_id
HAVING total_spending > (
    SELECT AVG(total_revenue) FROM (
        SELECT SUM(revenue) AS total_revenue
        FROM sales
        GROUP BY customer_id
    )
);
