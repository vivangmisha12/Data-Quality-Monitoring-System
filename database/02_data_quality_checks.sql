-- Rule 1: Detect Duplicate Customers
-- Purpose: Find customer_ids that appear more than once in the staging table.

SELECT 
    customer_id, 
    COUNT(*) as total_occurrences
FROM 
    customers_stg
GROUP BY 
    customer_id
HAVING 
    COUNT(*) > 1;
-- Rule 2: Detect NULL Order Status
-- Purpose: Find orders where the status is missing.

SELECT 
    order_id, 
    customer_id,
    order_purchase_timestamp
FROM 
    orders_stg
WHERE 
    order_status IS NULL;

-- Rule 3: Detect Negative Price in Order Items
-- Purpose: Find items where the price is less than 0.

SELECT 
    order_id, 
    order_item_id, 
    price
FROM 
    order_items_stg
WHERE 
    price < 0;
-- Rule 4: Detect Orders with Invalid Customers (Foreign Key Check)
-- Purpose: Find customer_ids in orders that don't exist in the customers table.

SELECT 
    o.order_id, 
    o.customer_id
FROM 
    orders_stg o
LEFT JOIN 
    customers_stg c ON o.customer_id = c.customer_id
WHERE 
    c.customer_id IS NULL;

