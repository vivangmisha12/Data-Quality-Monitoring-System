-- Table: ERROR_LOG (MySQL Version)
CREATE TABLE error_log (
    log_id          INT AUTO_INCREMENT PRIMARY KEY,
    table_name      VARCHAR(50),
    rule_name       VARCHAR(100),
    bad_record_id   VARCHAR(50),
    error_message   VARCHAR(255),
    log_date        DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Stored Procedure (MySQL Version)
DELIMITER //

CREATE PROCEDURE run_dq_checks()
BEGIN
    -- 1. Insert Duplicate Customers into Error Log
    INSERT INTO error_log (table_name, rule_name, bad_record_id, error_message)
    SELECT 
        'CUSTOMERS_STG', 
        'Duplicate Customer ID', 
        customer_id, 
        CONCAT('Found ', COUNT(*), ' times')
    FROM customers_stg
    GROUP BY customer_id
    HAVING COUNT(*) > 1;

    -- 2. Insert NULL Order Status into Error Log
    INSERT INTO error_log (table_name, rule_name, bad_record_id, error_message)
    SELECT 
        'ORDERS_STG', 
        'NULL Order Status', 
        order_id, 
        'Order status is missing'
    FROM orders_stg
    WHERE order_status IS NULL;

    COMMIT;
END //

DELIMITER ;
