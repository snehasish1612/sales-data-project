-- Create table
CREATE TABLE sales (
    OrderID INT,
    Product VARCHAR(50),
    Category VARCHAR(50),
    Price FLOAT,
    Quantity INT,
    City VARCHAR(50),
    Date DATE
);

-- Total revenue
SELECT SUM(Price * Quantity) AS total_revenue FROM sales;

-- Top 5 products
SELECT Product, SUM(Price * Quantity) AS revenue
FROM sales
GROUP BY Product
ORDER BY revenue DESC
LIMIT 5;

-- City-wise sales
SELECT City, SUM(Price * Quantity) AS revenue
FROM sales
GROUP BY City;

-- Monthly sales
SELECT MONTH(Date) AS month, SUM(Price * Quantity) AS revenue
FROM sales
GROUP BY month
ORDER BY month;