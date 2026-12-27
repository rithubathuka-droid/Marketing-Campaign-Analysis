USE Marketing_Campaign_Analysis;
GO

-- ==========================================
-- 1. BASIC DATA OVERVIEW
-- ==========================================

PRINT '1. BASIC DATA OVERVIEW';

SELECT COUNT(*) AS Total_Customers
FROM dbo.Marketing_Campaign_Cleaned;


SELECT TOP 10 *
FROM dbo.Marketing_Campaign_Cleaned;


-- ==========================================
-- 2. DATA QUALITY ANALYSIS
-- ==========================================

PRINT '2. DATA QUALITY ANALYSIS';

-- Missing Values

SELECT
    COUNT(*) AS Total_Rows,
    COUNT(Income) AS Available_Income,
    COUNT(*) - COUNT(Income) AS Missing_Income,
    COUNT(Education) AS Available_Education,
    COUNT(*) - COUNT(Education) AS Missing_Education,
    COUNT(Marital_Status) AS Available_Marital_Status,
    COUNT(*) - COUNT(Marital_Status) AS Missing_Marital_Status
FROM dbo.Marketing_Campaign_Cleaned;


-- Duplicate Customer IDs

SELECT
    ID,
    COUNT(*) AS Duplicate_Count
FROM dbo.Marketing_Campaign_Cleaned
GROUP BY ID
HAVING COUNT(*) > 1;


-- Negative and Zero Income

SELECT
    SUM(CASE WHEN Income < 0 THEN 1 ELSE 0 END) AS Negative_Income,
    SUM(CASE WHEN Income = 0 THEN 1 ELSE 0 END) AS Zero_Income
FROM dbo.Marketing_Campaign_Cleaned;


-- ==========================================
-- 3. CUSTOMER DEMOGRAPHIC ANALYSIS
-- ==========================================

PRINT '3. CUSTOMER DEMOGRAPHIC ANALYSIS';


-- Education-wise Customers

SELECT
    Education,
    COUNT(*) AS Total_Customers
FROM dbo.Marketing_Campaign_Cleaned
GROUP BY Education
ORDER BY Total_Customers DESC;


-- Marital Status-wise Customers

SELECT
    Marital_Status,
    COUNT(*) AS Total_Customers
FROM dbo.Marketing_Campaign_Cleaned
GROUP BY Marital_Status
ORDER BY Total_Customers DESC;


-- Age Analysis

SELECT
    MIN(2026 - Year_Birth) AS Minimum_Age,
    MAX(2026 - Year_Birth) AS Maximum_Age,
    AVG(2026.0 - Year_Birth) AS Average_Age
FROM dbo.Marketing_Campaign_Cleaned
WHERE Year_Birth > 1900;


-- ==========================================
-- 4. CUSTOMER INCOME ANALYSIS
-- ==========================================

PRINT '4. CUSTOMER INCOME ANALYSIS';


-- Income Statistics

SELECT
    MIN(Income) AS Minimum_Income,
    MAX(Income) AS Maximum_Income,
    AVG(Income) AS Average_Income,
    SUM(Income) AS Total_Income
FROM dbo.Marketing_Campaign_Cleaned;


-- Top 10 Highest Income Customers

SELECT TOP 10
    ID,
    Education,
    Marital_Status,
    Income
FROM dbo.Marketing_Campaign_Cleaned
ORDER BY Income DESC;


-- Income by Education

SELECT
    Education,
    AVG(Income) AS Average_Income,
    COUNT(*) AS Total_Customers
FROM dbo.Marketing_Campaign_Cleaned
GROUP BY Education
ORDER BY Average_Income DESC;


-- ==========================================
-- 5. CUSTOMER SPENDING ANALYSIS
-- ==========================================

PRINT '5. CUSTOMER SPENDING ANALYSIS';


-- Total Spending by Product Category

SELECT
    SUM(MntWines) AS Wine_Spending,
    SUM(MntFruits) AS Fruit_Spending,
    SUM(MntMeatProducts) AS Meat_Spending,
    SUM(MntFishProducts) AS Fish_Spending,
    SUM(MntSweetProducts) AS Sweet_Spending,
    SUM(MntGoldProds) AS Gold_Spending
FROM dbo.Marketing_Campaign_Cleaned;


-- Average Spending by Product

SELECT
    AVG(CAST(MntWines AS FLOAT)) AS Avg_Wine_Spending,
    AVG(CAST(MntFruits AS FLOAT)) AS Avg_Fruit_Spending,
    AVG(CAST(MntMeatProducts AS FLOAT)) AS Avg_Meat_Spending,
    AVG(CAST(MntFishProducts AS FLOAT)) AS Avg_Fish_Spending,
    AVG(CAST(MntSweetProducts AS FLOAT)) AS Avg_Sweet_Spending,
    AVG(CAST(MntGoldProds AS FLOAT)) AS Avg_Gold_Spending
FROM dbo.Marketing_Campaign_Cleaned;


-- Total Customer Spending

SELECT
    SUM(
        MntWines +
        MntFruits +
        MntMeatProducts +
        MntFishProducts +
        MntSweetProducts +
        MntGoldProds
    ) AS Total_Customer_Spending
FROM dbo.Marketing_Campaign_Cleaned;


-- ==========================================
-- 6. PRODUCT PREFERENCE ANALYSIS
-- ==========================================

PRINT '6. PRODUCT PREFERENCE ANALYSIS';


SELECT Product_Category, Total_Spending
FROM
(
    SELECT
        'Wines' AS Product_Category,
        SUM(MntWines) AS Total_Spending
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Fruits', SUM(MntFruits)
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Meat Products', SUM(MntMeatProducts)
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Fish Products', SUM(MntFishProducts)
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Sweet Products', SUM(MntSweetProducts)
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Gold Products', SUM(MntGoldProds)
    FROM dbo.Marketing_Campaign_Cleaned
) AS Product_Analysis
ORDER BY Total_Spending DESC;


-- ==========================================
-- 7. PURCHASE BEHAVIOUR ANALYSIS
-- ==========================================

PRINT '7. PURCHASE BEHAVIOUR ANALYSIS';


-- Purchase Channel Analysis

SELECT
    SUM(NumWebPurchases) AS Web_Purchases,
    SUM(NumCatalogPurchases) AS Catalog_Purchases,
    SUM(NumStorePurchases) AS Store_Purchases,
    SUM(NumDealsPurchases) AS Deals_Purchases
FROM dbo.Marketing_Campaign_Cleaned;


-- Average Purchases

SELECT
    AVG(CAST(NumWebPurchases AS FLOAT)) AS Avg_Web_Purchases,
    AVG(CAST(NumCatalogPurchases AS FLOAT)) AS Avg_Catalog_Purchases,
    AVG(CAST(NumStorePurchases AS FLOAT)) AS Avg_Store_Purchases,
    AVG(CAST(NumDealsPurchases AS FLOAT)) AS Avg_Deals_Purchases
FROM dbo.Marketing_Campaign_Cleaned;


-- Most Popular Purchase Channel

SELECT TOP 1
    Purchase_Channel,
    Total_Purchases
FROM
(
    SELECT 'Website' AS Purchase_Channel,
           SUM(NumWebPurchases) AS Total_Purchases
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Catalog',
           SUM(NumCatalogPurchases)
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Store',
           SUM(NumStorePurchases)
    FROM dbo.Marketing_Campaign_Cleaned

    UNION ALL

    SELECT 'Deals',
           SUM(NumDealsPurchases)
    FROM dbo.Marketing_Campaign_Cleaned
) AS Purchase_Analysis
ORDER BY Total_Purchases DESC;


-- ==========================================
-- 8. MARKETING CAMPAIGN ANALYSIS
-- ==========================================

PRINT '8. MARKETING CAMPAIGN ANALYSIS';


-- Campaign Acceptance Summary

SELECT
    SUM(AcceptedCmp1) AS Campaign_1,
    SUM(AcceptedCmp2) AS Campaign_2,
    SUM(AcceptedCmp3) AS Campaign_3,
    SUM(AcceptedCmp4) AS Campaign_4,
    SUM(AcceptedCmp5) AS Campaign_5
FROM dbo.Marketing_Campaign_Cleaned;


-- Campaign Acceptance Percentage

SELECT
    CAST(SUM(AcceptedCmp1) * 100.0 / COUNT(*) AS DECIMAL(10,2))
        AS Campaign_1_Rate,

    CAST(SUM(AcceptedCmp2) * 100.0 / COUNT(*) AS DECIMAL(10,2))
        AS Campaign_2_Rate,

    CAST(SUM(AcceptedCmp3) * 100.0 / COUNT(*) AS DECIMAL(10,2))
        AS Campaign_3_Rate,

    CAST(SUM(AcceptedCmp4) * 100.0 / COUNT(*) AS DECIMAL(10,2))
        AS Campaign_4_Rate,

    CAST(SUM(AcceptedCmp5) * 100.0 / COUNT(*) AS DECIMAL(10,2))
        AS Campaign_5_Rate

FROM dbo.Marketing_Campaign_Cleaned;


-- ==========================================
-- 9. CUSTOMER RESPONSE ANALYSIS
-- ==========================================

PRINT '9. CUSTOMER RESPONSE ANALYSIS';


-- Accepted and Rejected Customers

SELECT
    Response,
    COUNT(*) AS Total_Customers
FROM dbo.Marketing_Campaign_Cleaned
GROUP BY Response;


-- Overall Campaign Response Rate

SELECT
    COUNT(*) AS Total_Customers,

    SUM(Response) AS Accepted_Customers,

    COUNT(*) - SUM(Response) AS Non_Accepted_Customers,

    CAST(
        SUM(Response) * 100.0 / COUNT(*)
        AS DECIMAL(10,2)
    ) AS Response_Rate

FROM dbo.Marketing_Campaign_Cleaned;


-- ==========================================
-- 10. CUSTOMER FAMILY ANALYSIS
-- ==========================================

PRINT '10. CUSTOMER FAMILY ANALYSIS';


-- Customers with Children

SELECT
    CASE
        WHEN Kidhome + Teenhome = 0 THEN 'No Children'
        ELSE 'With Children'
    END AS Family_Category,

    COUNT(*) AS Total_Customers

FROM dbo.Marketing_Campaign_Cleaned

GROUP BY
    CASE
        WHEN Kidhome + Teenhome = 0 THEN 'No Children'
        ELSE 'With Children'
    END;


-- ==========================================
-- 11. CUSTOMER ONLINE ACTIVITY
-- ==========================================

PRINT '11. CUSTOMER ONLINE ACTIVITY';


SELECT
    AVG(CAST(NumWebVisitsMonth AS FLOAT))
        AS Average_Web_Visits,

    MAX(NumWebVisitsMonth)
        AS Maximum_Web_Visits,

    MIN(NumWebVisitsMonth)
        AS Minimum_Web_Visits

FROM dbo.Marketing_Campaign_Cleaned;


-- ==========================================
-- 12. FINAL PROJECT SUMMARY
-- ==========================================

PRINT '12. FINAL PROJECT SUMMARY';


SELECT
    COUNT(*) AS Total_Customers,

    AVG(Income) AS Average_Income,

    SUM(MntWines + MntFruits + MntMeatProducts
        + MntFishProducts + MntSweetProducts
        + MntGoldProds) AS Total_Spending,

    SUM(Response) AS Campaign_Accepted_Customers,

    CAST(
        SUM(Response) * 100.0 / COUNT(*)
        AS DECIMAL(10,2)
    ) AS Campaign_Response_Rate

FROM dbo.Marketing_Campaign_Cleaned;


PRINT '=====================================';
PRINT 'MARKETING CAMPAIGN SQL ANALYSIS COMPLETED';
PRINT '=====================================';