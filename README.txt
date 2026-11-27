1: Create Database
CREATE DATABASE ecommerce_analytics;

USE ecommerce_analytics;

Step 2: Create Table
CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    employee_name VARCHAR(100),
    product_name VARCHAR(100),
    category VARCHAR(50),
    city VARCHAR(50),
    quantity INT,
    sale_amount DECIMAL(10,2),
    sale_date DATE
);

Step 3: Insert Sample Data
INSERT INTO sales VALUES
(1, 'Arun', 'Laptop', 'Electronics', 'Chennai', 2, 100000, '2026-01-05'),
(2, 'Priya', 'Mobile', 'Electronics', 'Madurai', 3, 75000, '2026-01-10'),
(3, 'Rahul', 'Shoes', 'Fashion', 'Coimbatore', 4, 12000, '2026-01-15'),
(4, 'Divya', 'Watch', 'Fashion', 'Chennai', 2, 10000, '2026-01-20'),

(5, 'Arun', 'Tablet', 'Electronics', 'Chennai', 2, 40000, '2026-02-05'),
(6, 'Priya', 'Laptop', 'Electronics', 'Madurai', 1, 50000, '2026-02-10'),
(7, 'Rahul', 'Shoes', 'Fashion', 'Coimbatore', 3, 9000, '2026-02-15'),
(8, 'Divya', 'Watch', 'Fashion', 'Chennai', 4, 20000, '2026-02-20'),

(9, 'Arun', 'Mobile', 'Electronics', 'Chennai', 2, 50000, '2026-03-05'),
(10, 'Priya', 'Tablet', 'Electronics', 'Madurai', 3, 60000, '2026-03-10'),
(11, 'Rahul', 'Shoes', 'Fashion', 'Coimbatore', 5, 15000, '2026-03-15'),
(12, 'Divya', 'Watch', 'Fashion', 'Chennai', 2, 10000, '2026-03-20'),

(13, 'Arun', 'Laptop', 'Electronics', 'Chennai', 1, 50000, '2026-04-05'),
(14, 'Priya', 'Mobile', 'Electronics', 'Madurai', 2, 50000, '2026-04-10'),
(15, 'Rahul', 'Shoes', 'Fashion', 'Coimbatore', 4, 12000, '2026-04-15'),
(16, 'Divya', 'Watch', 'Fashion', 'Chennai', 3, 15000, '2026-04-20'),

(17, 'Arun', 'Tablet', 'Electronics', 'Chennai', 2, 40000, '2026-05-05'),
(18, 'Priya', 'Laptop', 'Electronics', 'Madurai', 2, 100000, '2026-05-10'),
(19, 'Rahul', 'Shoes', 'Fashion', 'Coimbatore', 3, 9000, '2026-05-15'),
(20, 'Divya', 'Watch', 'Fashion', 'Chennai', 2, 10000, '2026-05-20');

Step 4: Advanced SQL Concepts & Queries
1. Window Functions
Window functions perform calculations across related rows without combining them into a single row.

Example: Display each sale with the overall average sales amount.
SELECT
    sale_id,
    employee_name,
    sale_amount,
    AVG(sale_amount) OVER() AS average_sales
FROM sales;

2. OVER() Clause
OVER() defines the rows that a window function works on.
SELECT
    employee_name,
    sale_amount,
    SUM(sale_amount) OVER() AS total_sales
FROM sales;

Output concept: Every row displays the same overall sales total.
3. PARTITION BY
PARTITION BY divides rows into groups without combining them.

Example: Calculate total sales for each employee.
SELECT
    employee_name,
    sale_amount,
    SUM(sale_amount) OVER(
        PARTITION BY employee_name
    ) AS employee_total
FROM sales;

4. ORDER BY Inside OVER()
Sorts rows within a window function.
SELECT
    sale_id,
    employee_name,
    sale_amount,
    SUM(sale_amount) OVER(
        ORDER BY sale_date
    ) AS running_sales
FROM sales;

Use: Calculate sales progressively based on sale date.
5. ROW_NUMBER()
Assigns a unique sequential number to each row.
SELECT
    employee_name,
    sale_amount,
    ROW_NUMBER() OVER(
        ORDER BY sale_amount DESC
    ) AS row_number
FROM sales;

Use: Find the first five highest sales records.
SELECT *
FROM (
    SELECT
        employee_name,
        sale_amount,
        ROW_NUMBER() OVER(
            ORDER BY sale_amount DESC
        ) AS rn
    FROM sales
) AS ranked_sales
WHERE rn <= 5;

6. RANK()
Assigns rankings. If two rows have the same value, they receive the same rank, and the next rank is skipped.
SELECT
    employee_name,
    sale_amount,
    RANK() OVER(
        ORDER BY sale_amount DESC
    ) AS sales_rank
FROM sales;

Example: Ranking may look like 1, 2, 2, 4.
7. DENSE_RANK()
Assigns rankings without skipping numbers when values are tied.
SELECT
    employee_name,
    sale_amount,
    DENSE_RANK() OVER(
        ORDER BY sale_amount DESC
    ) AS dense_rank
FROM sales;

Example: Ranking may look like 1, 2, 2, 3.
8. LAG() and LEAD()
LAG() gets the previous row's value.

LEAD() gets the next row's value.

LAG Example:
SELECT
    sale_date,
    sale_amount,
    LAG(sale_amount) OVER(
        ORDER BY sale_date
    ) AS previous_sale
FROM sales;

LEAD Example:
SELECT
    sale_date,
    sale_amount,
    LEAD(sale_amount) OVER(
        ORDER BY sale_date
    ) AS next_sale
FROM sales;

Use: Compare current sales with previous and next sales.
9. FIRST_VALUE() and LAST_VALUE()
FIRST_VALUE() returns the first value in the window frame.

LAST_VALUE() returns the last value in the window frame.

FIRST_VALUE Example:
SELECT
    employee_name,
    sale_amount,
    FIRST_VALUE(sale_amount) OVER(
        ORDER BY sale_amount DESC
    ) AS highest_sale
FROM sales;

LAST_VALUE Example:
SELECT
    employee_name,
    sale_amount,
    LAST_VALUE(sale_amount) OVER(
        ORDER BY sale_amount
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND UNBOUNDED FOLLOWING
    ) AS lowest_sale
FROM sales;

Important: The explicit window frame in LAST_VALUE() makes it return the last value across the entire ordered window.
10. Running Totals
Running total calculates the cumulative sales amount row by row.
SELECT
    sale_date,
    sale_amount,
    SUM(sale_amount) OVER(
        ORDER BY sale_date, sale_id
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS running_total
FROM sales;

Use: Track how total revenue increases over time.
11. Moving Averages
Moving average calculates the average of a selected number of consecutive rows.

Example: Calculate the average sales of the current row and previous two rows.
SELECT
    sale_date,
    sale_amount,
    AVG(sale_amount) OVER(
        ORDER BY sale_date, sale_id
        ROWS BETWEEN 2 PRECEDING
        AND CURRENT ROW
    ) AS moving_average
FROM sales;

Use: Analyze sales trends and performance changes.
12. PERCENT_RANK() and NTILE()
PERCENT_RANK()
Calculates the relative rank of a row as a percentage between 0 and 1.
SELECT
    employee_name,
    sale_amount,
    PERCENT_RANK() OVER(
        ORDER BY sale_amount
    ) AS percentage_rank
FROM sales;

NTILE()
Divides ordered rows into a specified number of groups.

Example: Divide sales records into four groups.
SELECT
    employee_name,
    sale_amount,
    NTILE(4) OVER(
        ORDER BY sale_amount DESC
    ) AS sales_group
FROM sales;

Use: Divide sales performance into four groups for analysis.
Step 5: Bonus Business Analysis Queries
Try these queries after completing all 12 topics.
1. Find the highest sale for each employee.
SELECT *
FROM (
    SELECT
        employee_name,
        sale_amount,
        MAX(sale_amount) OVER(
            PARTITION BY employee_name
        ) AS highest_sale
    FROM sales
) AS result
WHERE sale_amount = highest_sale;

2. Find the top three sales in each category.
SELECT *
FROM (
    SELECT
        category,
        employee_name,
        sale_amount,
        DENSE_RANK() OVER(
            PARTITION BY category
            ORDER BY sale_amount DESC
        ) AS sales_rank
    FROM sales
) AS result
WHERE sales_rank <= 3;

3. Calculate employee-wise running sales.
SELECT
    employee_name,
    sale_date,
    sale_amount,
    SUM(sale_amount) OVER(
        PARTITION BY employee_name
        ORDER BY sale_date, sale_id
    ) AS employee_running_total
FROM sales;

4. Compare current sale with previous sale.
SELECT
    employee_name,
    sale_date,
    sale_amount,
    LAG(sale_amount) OVER(
        PARTITION BY employee_name
        ORDER BY sale_date
    ) AS previous_sale
FROM sales;

5. Find each employee's total sales ranking.
SELECT *
FROM (
    SELECT
        employee_name,
        SUM(sale_amount) AS total_sales
    FROM sales
    GROUP BY employee_name
) AS employee_totals;

To rank the totals, use:
SELECT
    employee_name,
    total_sales,
    DENSE_RANK() OVER(
        ORDER BY total_sales DESC
    ) AS employee_rank
FROM (
    SELECT
        employee_name,
        SUM(sale_amount) AS total_sales
    FROM sales
    GROUP BY employee_name
) AS employee_totals;