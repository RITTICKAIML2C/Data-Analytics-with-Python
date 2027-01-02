'Dataset 1 — Employees
Copy and execute this SQL:
CREATE TABLE Employees (
    Employee_ID INTEGER,
    Employee_Name TEXT,
    Department TEXT,
    Salary INTEGER
);

INSERT INTO Employees VALUES
(1, 'Amit', 'IT', 60000),
(2, 'Rahul', 'IT', 75000),
(3, 'Priya', 'HR', 50000),
(4, 'Neha', 'HR', 65000),
(5, 'Arjun', 'IT', 75000),
(6, 'Sneha', 'Finance', 55000),
(7, 'Karan', 'Finance', 70000);


To check your data:
SELECT * FROM Employees;


Your exercises
Exercise 1: Assign row numbers to employees within each department, ordered by salary from highest to lowest.

Exercise 2: Calculate RANK() and DENSE_RANK() for salaries within each department.

Exercise 3: Find the highest-paid employee in every department. Include all employees tied for first place.

Hint: Use DENSE_RANK() inside a subquery.

Exercise 4: Calculate the average salary of each department while displaying every employee.
Dataset 2 — Daily sales
Create the second table:
CREATE TABLE Daily_Sales (
    Order_Date DATE,
    Sales INTEGER
);

INSERT INTO Daily_Sales VALUES
('2026-01-01', 1000),
('2026-01-02', 1200),
('2026-01-03', 1100),
('2026-01-04', 1500),
('2026-01-05', 1700),
('2026-01-06', 1600),
('2026-01-07', 1800),
('2026-01-08', 1900),
('2026-01-09', 1750),
('2026-01-10', 2100);


Your exercises
5. Calculate previous day's sales using LAG().
6. Calculate day-over-day sales growth percentage.
\[
Growth\%=\frac{Current-Previous}{Previous}\times100
\]

7. Calculate cumulative sales using a running total.
8. Calculate a seven-row moving average.
9. Calculate next day's sales using LEAD().'

SELECT 
    Employee_ID,
    Employee_Name,
    Department,
    Salary,
    ROW_NUMBER() OVER (PARTITION BY Department ORDER BY Salary DESC) AS Row_Num
FROM Employees;


SELECT 
    Employee_ID,
    Employee_Name,
    Department,
    Salary,
    RANK() OVER (PARTITION BY Department ORDER BY Salary DESC) AS Salary_Rank,
    DENSE_RANK() OVER (PARTITION BY Department ORDER BY Salary DESC) AS Salary_Dense_Rank
FROM Employees;


WITH RankedEmployees AS (
    SELECT 
        Employee_ID,
        Employee_Name,
        Department,
        Salary,
        DENSE_RANK() OVER (PARTITION BY Department ORDER BY Salary DESC) AS dr
    FROM Employees
)
SELECT 
    Employee_ID,
    Employee_Name,
    Department,
    Salary
FROM RankedEmployees
WHERE dr = 1;

SELECT 
    Employee_ID,
    Employee_Name,
    Department,
    Salary,
    AVG(Salary) OVER (PARTITION BY Department) AS Dept_Avg_Salary
FROM Employees;


SELECT 
    Order_Date,
    Sales,
    LAG(Sales, 1) OVER (ORDER BY Order_Date) AS Previous_Sales
FROM Daily_Sales;

WITH PrevSales AS (
    SELECT 
        Order_Date,
        Sales,
        LAG(Sales, 1) OVER (ORDER BY Order_Date) AS Previous_Sales
    FROM Daily_Sales
)
SELECT 
    Order_Date,
    Sales,
    Previous_Sales,
    CASE 
        WHEN Previous_Sales IS NULL OR Previous_Sales = 0 THEN NULL
        ELSE ROUND(CAST((Sales - Previous_Sales) AS REAL) / Previous_Sales * 100, 2)
    END AS Growth_Percentage
FROM PrevSales;

SELECT 
    Order_Date,
    Sales,
    SUM(Sales) OVER (ORDER BY Order_Date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS Running_Total
FROM Daily_Sales;

SELECT 
    Order_Date,
    Sales,
    AVG(Sales) OVER (ORDER BY Order_Date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS Moving_Avg_7
FROM Daily_Sales;


SELECT 
    Order_Date,
    Sales,
    LEAD(Sales, 1) OVER (ORDER BY Order_Date) AS Next_Sales
FROM Daily_Sales;
