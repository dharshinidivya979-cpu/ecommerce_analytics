-- E-Commerce Sales Performance and Business Analytics
-- SQLite-compatible setup script

DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    employee_name TEXT,
    product_name TEXT,
    category TEXT,
    city TEXT,
    quantity INTEGER,
    sale_amount REAL,
    sale_date TEXT
);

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
