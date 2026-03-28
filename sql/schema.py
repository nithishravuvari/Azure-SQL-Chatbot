SCHEMA = """
Database: company_analytics_db

Tables:
regions(region_id, region_name)
customers(customer_id, customer_name, region_id, created_at)
categories(category_id, category_name)
products(product_id, product_name, category_id, price)
orders(order_id, customer_id, order_date, total_amount)
order_items(order_item_id, order_id, product_id, quantity, unit_price)
payments(payment_id, order_id, payment_date, payment_method, payment_status)
employees(employee_id, employee_name, region_id, role)

Relationships:
customers.region_id → regions.region_id
products.category_id → categories.category_id
orders.customer_id → customers.customer_id
order_items.order_id → orders.order_id
order_items.product_id → products.product_id
payments.order_id → orders.order_id
employees.region_id → regions.region_id
"""
