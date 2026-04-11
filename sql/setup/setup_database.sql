-- ============================================
-- company_analytics_db - Full Setup Script
-- ============================================

-- ----------------
-- 1. CREATE TABLES
-- ----------------

CREATE TABLE regions (
    region_id INT PRIMARY KEY,
    region_name VARCHAR(50) NOT NULL
);

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    region_id INT NOT NULL,
    created_at DATE NOT NULL,
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
);

CREATE TABLE categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL
);

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category_id INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    order_item_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE TABLE payments (
    payment_id INT PRIMARY KEY,
    order_id INT NOT NULL,
    payment_date DATE NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    payment_status VARCHAR(20) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
);

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100) NOT NULL,
    region_id INT NOT NULL,
    role VARCHAR(50) NOT NULL,
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
);

-- ----------------
-- 2. INSERT DATA
-- ----------------

-- Regions
INSERT INTO regions VALUES (1, 'North');
INSERT INTO regions VALUES (2, 'South');
INSERT INTO regions VALUES (3, 'East');
INSERT INTO regions VALUES (4, 'West');

-- Categories
INSERT INTO categories VALUES (1, 'Electronics');
INSERT INTO categories VALUES (2, 'Clothing');
INSERT INTO categories VALUES (3, 'Food');
INSERT INTO categories VALUES (4, 'Furniture');
INSERT INTO categories VALUES (5, 'Sports');

-- Customers
INSERT INTO customers VALUES (1,  'Aiden Clark',     1, '2022-01-15');
INSERT INTO customers VALUES (2,  'Priya Sharma',    2, '2022-03-22');
INSERT INTO customers VALUES (3,  'James Wilson',    3, '2022-05-10');
INSERT INTO customers VALUES (4,  'Sara Ahmed',      4, '2022-07-01');
INSERT INTO customers VALUES (5,  'Ravi Kumar',      1, '2022-09-18');
INSERT INTO customers VALUES (6,  'Emily Davis',     2, '2023-01-05');
INSERT INTO customers VALUES (7,  'Carlos Mendez',   3, '2023-03-14');
INSERT INTO customers VALUES (8,  'Li Wei',          4, '2023-05-20');
INSERT INTO customers VALUES (9,  'Nina Patel',      1, '2023-07-30');
INSERT INTO customers VALUES (10, 'Omar Hassan',     2, '2023-10-12');

-- Products
INSERT INTO products VALUES (1,  'Laptop Pro 15',      1, 1200.00);
INSERT INTO products VALUES (2,  'Wireless Headphones', 1,  150.00);
INSERT INTO products VALUES (3,  'Smartphone X',        1,  899.00);
INSERT INTO products VALUES (4,  'Running Shoes',       2,   85.00);
INSERT INTO products VALUES (5,  'Winter Jacket',       2,  120.00);
INSERT INTO products VALUES (6,  'Organic Coffee 1kg',  3,   18.00);
INSERT INTO products VALUES (7,  'Protein Bars Pack',   3,   25.00);
INSERT INTO products VALUES (8,  'Office Chair',        4,  350.00);
INSERT INTO products VALUES (9,  'Standing Desk',       4,  600.00);
INSERT INTO products VALUES (10, 'Yoga Mat',            5,   40.00);
INSERT INTO products VALUES (11, 'Tennis Racket',       5,   95.00);
INSERT INTO products VALUES (12, 'Bluetooth Speaker',   1,   80.00);

-- Orders
INSERT INTO orders VALUES (1,  1,  '2023-01-10', 1350.00);
INSERT INTO orders VALUES (2,  2,  '2023-01-15',  205.00);
INSERT INTO orders VALUES (3,  3,  '2023-02-02',  899.00);
INSERT INTO orders VALUES (4,  4,  '2023-02-20',  470.00);
INSERT INTO orders VALUES (5,  5,  '2023-03-05',   43.00);
INSERT INTO orders VALUES (6,  6,  '2023-03-18',  150.00);
INSERT INTO orders VALUES (7,  7,  '2023-04-01',  950.00);
INSERT INTO orders VALUES (8,  8,  '2023-04-15',  120.00);
INSERT INTO orders VALUES (9,  9,  '2023-05-10',  680.00);
INSERT INTO orders VALUES (10, 10, '2023-05-22',   85.00);
INSERT INTO orders VALUES (11, 1,  '2023-06-01',  230.00);
INSERT INTO orders VALUES (12, 2,  '2023-06-15',  600.00);
INSERT INTO orders VALUES (13, 3,  '2023-07-04',   65.00);
INSERT INTO orders VALUES (14, 4,  '2023-07-20',  350.00);
INSERT INTO orders VALUES (15, 5,  '2023-08-08',  899.00);
INSERT INTO orders VALUES (16, 6,  '2023-08-25',   40.00);
INSERT INTO orders VALUES (17, 7,  '2023-09-10',  120.00);
INSERT INTO orders VALUES (18, 8,  '2023-09-28',  150.00);
INSERT INTO orders VALUES (19, 9,  '2023-10-15',   95.00);
INSERT INTO orders VALUES (20, 10, '2023-11-01', 1200.00);

-- Order Items
INSERT INTO order_items VALUES (1,  1,  1,  1, 1200.00);
INSERT INTO order_items VALUES (2,  1,  2,  1,  150.00);
INSERT INTO order_items VALUES (3,  2,  6,  2,   18.00);
INSERT INTO order_items VALUES (4,  2,  7,  3,   25.00);
INSERT INTO order_items VALUES (5,  3,  3,  1,  899.00);
INSERT INTO order_items VALUES (6,  4,  8,  1,  350.00);
INSERT INTO order_items VALUES (7,  4,  10, 3,   40.00);
INSERT INTO order_items VALUES (8,  5,  10, 1,   40.00);
INSERT INTO order_items VALUES (9,  5,  6,  1,   18.00);
INSERT INTO order_items VALUES (10, 6,  2,  1,  150.00);
INSERT INTO order_items VALUES (11, 7,  9,  1,  600.00);
INSERT INTO order_items VALUES (12, 7,  11, 1,   95.00);
INSERT INTO order_items VALUES (13, 8,  5,  1,  120.00);
INSERT INTO order_items VALUES (14, 9,  1,  1,  600.00);
INSERT INTO order_items VALUES (15, 9,  12, 1,   80.00);
INSERT INTO order_items VALUES (16, 10, 4,  1,   85.00);
INSERT INTO order_items VALUES (17, 11, 7,  5,   25.00);
INSERT INTO order_items VALUES (18, 11, 6,  3,   18.00);
INSERT INTO order_items VALUES (19, 12, 9,  1,  600.00);
INSERT INTO order_items VALUES (20, 13, 10, 1,   40.00);
INSERT INTO order_items VALUES (21, 13, 6,  1,   18.00);
INSERT INTO order_items VALUES (22, 14, 8,  1,  350.00);
INSERT INTO order_items VALUES (23, 15, 3,  1,  899.00);
INSERT INTO order_items VALUES (24, 16, 10, 1,   40.00);
INSERT INTO order_items VALUES (25, 17, 5,  1,  120.00);
INSERT INTO order_items VALUES (26, 18, 2,  1,  150.00);
INSERT INTO order_items VALUES (27, 19, 11, 1,   95.00);
INSERT INTO order_items VALUES (28, 20, 1,  1, 1200.00);

-- Payments
INSERT INTO payments VALUES (1,  1,  '2023-01-10', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (2,  2,  '2023-01-15', 'PayPal',         'Completed');
INSERT INTO payments VALUES (3,  3,  '2023-02-02', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (4,  4,  '2023-02-21', 'Bank Transfer',  'Completed');
INSERT INTO payments VALUES (5,  5,  '2023-03-05', 'PayPal',         'Completed');
INSERT INTO payments VALUES (6,  6,  '2023-03-18', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (7,  7,  '2023-04-01', 'Bank Transfer',  'Pending');
INSERT INTO payments VALUES (8,  8,  '2023-04-15', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (9,  9,  '2023-05-10', 'PayPal',         'Completed');
INSERT INTO payments VALUES (10, 10, '2023-05-22', 'Credit Card',    'Failed');
INSERT INTO payments VALUES (11, 11, '2023-06-01', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (12, 12, '2023-06-15', 'Bank Transfer',  'Completed');
INSERT INTO payments VALUES (13, 13, '2023-07-04', 'PayPal',         'Completed');
INSERT INTO payments VALUES (14, 14, '2023-07-20', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (15, 15, '2023-08-08', 'Bank Transfer',  'Pending');
INSERT INTO payments VALUES (16, 16, '2023-08-25', 'PayPal',         'Completed');
INSERT INTO payments VALUES (17, 17, '2023-09-10', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (18, 18, '2023-09-28', 'Credit Card',    'Completed');
INSERT INTO payments VALUES (19, 19, '2023-10-15', 'Bank Transfer',  'Failed');
INSERT INTO payments VALUES (20, 20, '2023-11-01', 'Credit Card',    'Completed');

-- Employees
INSERT INTO employees VALUES (1,  'Alice Johnson',  1, 'Manager');
INSERT INTO employees VALUES (2,  'Bob Smith',      1, 'Sales Rep');
INSERT INTO employees VALUES (3,  'Carol White',    2, 'Manager');
INSERT INTO employees VALUES (4,  'David Brown',    2, 'Analyst');
INSERT INTO employees VALUES (5,  'Eva Green',      3, 'Sales Rep');
INSERT INTO employees VALUES (6,  'Frank Lee',      3, 'Manager');
INSERT INTO employees VALUES (7,  'Grace Kim',      4, 'Analyst');
INSERT INTO employees VALUES (8,  'Henry Adams',    4, 'Sales Rep');
INSERT INTO employees VALUES (9,  'Isla Turner',    1, 'Analyst');
INSERT INTO employees VALUES (10, 'Jack Moore',     2, 'Sales Rep');