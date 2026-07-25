import sqlite3

connection = sqlite3.connect("mydata.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        title TEXT UNIQUE,
        priority TEXT,
        done INTEGER
    )
""")

cursor.execute("PRAGMA table_info(tasks)")
print(cursor.fetchall())

cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done) VALUES ('Buy groceries', 'low', 0)")
cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done) VALUES ('Finish resume', 'high', 0)")
cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done) VALUES ('Walk the dog', 'medium', 1)")

connection.commit()

cursor.execute("SELECT * FROM tasks")
results = cursor.fetchall()

cursor.execute("SELECT * FROM tasks WHERE priority = 'high'")
high_priority = cursor.fetchall()

print("\nHigh priority tasks:")
for row in high_priority:
    print(row)
