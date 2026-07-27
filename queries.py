import sqlite3

connection = sqlite3.connect("mydata.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY,
        name TEXT UNIQUE
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        title TEXT UNIQUE,
        priority TEXT,
        done INTEGER,
        category_id INTEGER
    )
""")

cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Errands')")
cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Career')")
cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Pets')")
cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Fitness')")

cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done, category_id) VALUES ('Buy groceries', 'low', 0, 1)")
cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done, category_id) VALUES ('Finish resume', 'high', 0, 2)")
cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done, category_id) VALUES ('Walk the dog', 'medium', 1, 3)")
cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done, category_id) VALUES ('Clean the car', 'low', 0, 1)")
cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done, category_id) VALUES ('Return library books', 'low', 1, 1)")
cursor.execute("INSERT OR IGNORE INTO tasks (title, priority, done, category_id) VALUES ('Update LinkedIn', 'medium', 0, 2)")

connection.commit()

cursor.execute("""
    SELECT tasks.title, tasks.priority, categories.name
    FROM tasks
    JOIN categories ON tasks.category_id = categories.id
""")
joined_results = cursor.fetchall()

print("\nTasks with their category names:")
for row in joined_results:
    print(row)

cursor.execute("""
    SELECT categories.name, COUNT(tasks.id)
    FROM tasks
    JOIN categories ON tasks.category_id = categories.id
    GROUP BY categories.name
""")
counts = cursor.fetchall()

cursor.execute("""
    SELECT categories.name, SUM(tasks.done)
    FROM tasks
    JOIN categories ON tasks.category_id = categories.id
    GROUP BY categories.name
""")
completed_counts = cursor.fetchall()


print("\nNumber of tasks per category:")
for row in counts:
    print(row)

print("\nCompleted tasks per category:")
for row in completed_counts:
    print(row)

cursor.execute("""
    SELECT * FROM tasks
    WHERE category_id = (
        SELECT id FROM categories WHERE name = 'Errands'
    )
""")
errands_tasks = cursor.fetchall()

print("\nTasks in the Errands category (via subquery):")
for row in errands_tasks:
    print(row)

cursor.execute("""
    SELECT categories.name, tasks.title
    FROM categories
    LEFT JOIN tasks ON categories.id = tasks.category_id
""")
all_categories = cursor.fetchall()

print("\nAll categories, even empty ones:")
for row in all_categories:
    print(row)
