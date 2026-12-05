import sqlite3

conn = sqlite3.connect("test.bd") # Подключение к БД
cur = conn.cursor() # Через курсор отправляются SQL-команды