-- Table: CUSTOMERS_STG
CREATE TABLE customers_stg (
    customer_id                VARCHAR(50),
    customer_unique_id         VARCHAR(50),
    customer_zip_code_prefix   INT,
    customer_city              VARCHAR(100),
    customer_state             VARCHAR(10)
);
CREATE INDEX idx_cust_id ON customers_stg(customer_id);

-- Table: ORDERS_STG
CREATE TABLE orders_stg (
    order_id                      VARCHAR(50),
    customer_id                   VARCHAR(50),
    order_status                  VARCHAR(20),
    order_purchase_timestamp      DATETIME,
    order_approved_at             DATETIME,
    order_delivered_carrier_date  DATETIME,
    order_delivered_customer_date DATETIME,
    order_estimated_delivery_date DATETIME
);
CREATE INDEX idx_order_id ON orders_stg(order_id);

-- Table: ORDER_ITEMS_STG
CREATE TABLE order_items_stg (
    order_id               VARCHAR(50),
    order_item_id          INT,
    product_id             VARCHAR(50),
    seller_id              VARCHAR(50),
    shipping_limit_date    DATETIME,
    price                  DECIMAL(10, 2),
    freight_value          DECIMAL(10, 2)
);
CREATE INDEX idx_order_items_order_id ON order_items_stg(order_id);

-- Table: PRODUCTS_STG
CREATE TABLE products_stg (
    product_id                 VARCHAR(50),
    product_category_name      VARCHAR(100),
    product_name_length        INT,
    product_description_length INT,
    product_photos_qty         INT,
    product_weight_g           INT,
    product_length_cm          INT,
    product_height_cm          INT,
    product_width_cm           INT
);
CREATE INDEX idx_product_id ON products_stg(product_id);
