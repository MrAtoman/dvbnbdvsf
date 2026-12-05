import sqlite3

conn = sqlite3.connect("test.bd") # Подключение к БД
cur = conn.cursor() # Через курсор отправляются SQL-команды

cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")
# создаем таблицу users, если она еще не создана, внутри скобок перечисляем столбцы

cur.execute("INSERT INTO users (name, age) VALUES ('Иван', 30)")
cur.execute("INSERT INTO users (name, age) VALUES ('Анна', 25)")

conn.commit()
conn.close()


conn = sqlite3.connect("test.bd") # Подключение к БД
cur = conn.cursor() # Через курсор отправляются SQL-команды


cur.execute("SELECT * FROM users")
rows = cur.fetchall()

for row in rows:
    print(row)


conn.close()