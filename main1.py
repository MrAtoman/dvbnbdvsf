import psycopg2
from psycopg2 import sql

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

cursor.close()
connection.close()