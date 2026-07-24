import sqlite3

connection = sqlite3.connect("mydata.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE task (
        id INTEGER PRIMARY KEY,
        title TEXT
        priortiy TEXT
        done INERGER
    )
""")

connection.commit()
print ("Database and table created.")