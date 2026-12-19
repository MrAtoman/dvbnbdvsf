import psycopg2
from datetime import datetime
connection = psycopg2.connect(
    user="postgres",
    password="1234",
    host="localhost",
    port="5432"
)
connection.autocommit = True
cursor = connection.cursor()
cursor.execute("SELECT version();")
print("Успешное подключение! Версия БД:", cursor.fetchone()[0])

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales(
    id SERIAL PRIMARY KEY,
    product_name VARCHAR(100),
    quantity INT,
    price DECIMAL,
    sale_date DATE
)
""")
connection.commit()

sales_data = [
    ("Laptop", 10, 700, datetime(year=2024, month=1, day=10)),
    ("Smartphone", 25, 300, datetime(year=2024, month=1, day=11)),
    ("Tablet", 15, 250, datetime(year=2024, month=1, day=12)),
    ("Headphones", 50, 50, datetime(year=2024, month=1, day=13)),
    ("Smartwatch", 30, 150, datetime(year=2024, month=1, day=14)),
]

for sale in sales_data:
    cursor.execute("INSERT INTO sales (product_name, quantity, price, sale_date) VALUES (%s, %s, %s, %s)", sale)

connection.commit()
print("Данные добавлены")

cursor.execute("""
SELECT product_name, SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY product_name
ORDER BY total_revenue DESC
""")
revenue_data = cursor.fetchall()
for row in revenue_data:
    print(f"Продукт: {row[0]}, Общая выручка: {row[1]}")

cursor.close()
connection.close()