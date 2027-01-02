SELECT
    Employee,
    Department,
    Salary,
    AVG(Salary) OVER (
        PARTITION BY Department
    ) AS Department_Average
FROM Employees;


'Concept 2: ROW_NUMBER()'
SELECT
    Employee,
    Department,
    Salary,
    ROW_NUMBER() OVER (
        PARTITION BY Department
        ORDER BY Salary DESC
    ) AS Row_Num
FROM Employees;

SELECT
    Employee,
    Salary,
    RANK() OVER (
        ORDER BY Salary DESC
    ) AS Salary_Rank,
    DENSE_RANK() OVER (
        ORDER BY Salary DESC
    ) AS Dense_Rank
FROM Employees;

SELECT
    Order_Date,
    Sales,
    LAG(Sales, 1) OVER (
        ORDER BY Order_Date
    ) AS Previous_Sales
FROM Daily_Sales;

SELECT
    Order_Date,
    Sales,
    LEAD(Sales, 1) OVER (
        ORDER BY Order_Date
    ) AS Next_Sales
FROM Daily_Sales;

SELECT
    Order_Date,
    Sales,
    SUM(Sales) OVER (
        ORDER BY Order_Date
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS Running_Total
FROM Daily_Sales;


SELECT
    Order_Date,
    Sales,
    AVG(Sales) OVER (
        ORDER BY Order_Date
        ROWS BETWEEN 6 PRECEDING
        AND CURRENT ROW
    ) AS Moving_Average
FROM Daily_Sales;

