-- VINIT QUANTIX | Sales Analytics Database
CREATE DATABASE IF NOT EXISTS vinit_sales_analytics;
USE vinit_sales_analytics;

CREATE TABLE IF NOT EXISTS sales (
  Order_ID VARCHAR(20) PRIMARY KEY,
  Order_Date DATE NOT NULL,
  Customer_ID VARCHAR(20) NOT NULL,
  Customer_Name VARCHAR(100) NOT NULL,
  Region VARCHAR(30) NOT NULL,
  City VARCHAR(50) NOT NULL,
  Product VARCHAR(100) NOT NULL,
  Category VARCHAR(50) NOT NULL,
  Quantity INT NOT NULL,
  Unit_Price DECIMAL(12,2) NOT NULL,
  Discount DECIMAL(5,2) NOT NULL DEFAULT 0,
  Revenue DECIMAL(14,2) NOT NULL,
  Cost DECIMAL(14,2) NOT NULL,
  Profit DECIMAL(14,2) NOT NULL,
  Payment_Mode VARCHAR(30),
  Order_Status VARCHAR(20)
);

-- After importing dataset/sales_data.csv using MySQL Workbench Table Data Import Wizard:
-- Select schema vinit_sales_analytics > right-click Tables > Table Data Import Wizard.

-- 1. Overall KPIs
SELECT COUNT(*) AS total_orders, SUM(Revenue) AS total_revenue,
       SUM(Profit) AS total_profit, AVG(Revenue) AS avg_order_value
FROM sales WHERE Order_Status = 'Delivered';

-- 2. Monthly revenue and profit
SELECT DATE_FORMAT(Order_Date,'%Y-%m') AS month,
       SUM(Revenue) AS revenue, SUM(Profit) AS profit
FROM sales WHERE Order_Status = 'Delivered'
GROUP BY month ORDER BY month;

-- 3. Region performance
SELECT Region, SUM(Revenue) AS revenue, SUM(Profit) AS profit
FROM sales WHERE Order_Status = 'Delivered'
GROUP BY Region ORDER BY revenue DESC;

-- 4. Top products
SELECT Product, SUM(Quantity) AS units_sold, SUM(Revenue) AS revenue
FROM sales WHERE Order_Status = 'Delivered'
GROUP BY Product ORDER BY revenue DESC LIMIT 10;

-- 5. Category performance
SELECT Category, SUM(Revenue) AS revenue, SUM(Profit) AS profit
FROM sales WHERE Order_Status = 'Delivered'
GROUP BY Category ORDER BY revenue DESC;

-- 6. Customer value
SELECT Customer_ID, Customer_Name, COUNT(*) AS orders,
       SUM(Revenue) AS lifetime_revenue
FROM sales WHERE Order_Status = 'Delivered'
GROUP BY Customer_ID, Customer_Name
ORDER BY lifetime_revenue DESC LIMIT 20;
