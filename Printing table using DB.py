import sqlite3

connection = sqlite3.connect('example.db')

print(connection)

cursor = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    department TEXT
)
''')

connection.commit()
connection.close()

print("Table created successfully!")