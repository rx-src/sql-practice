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

cursor.execute("SELECT * FROM tasks WHERE priority = 'high' OR done = 1")
important_or_done = cursor.fetchall()

print("\nHigh priority OR already done:")
for row in important_or_done:
    print(row)

cursor.execute("SELECT * FROM tasks WHERE priority = 'low' and done = 0")
low_and_pending = cursor.fetchall()

print("\nLow priority AND not done:")
for row in low_and_pending:
    print(row)

cursor.execute("SELECT * FROM tasks ORDER BY priority")
sorted_tasks = cursor.fetchall()

print("\nTasks sorted by priority:")
for row in sorted_tasks:
    print(row)

print("\nHigh priority tasks:")
for row in high_priority:
    print(row)

cursor.execute("""
    SELECT * FROM tasks
    ORDER BY
        CASE priority
            WHEN 'high' THEN 1
            WHEN 'medium' THEN 2
            WHEN 'low' THEN 3
        END
""")
custom_sorted = cursor.fetchall()

print("\nTasks sorted by actual priority order:")
for row in custom_sorted:
    print(row)
