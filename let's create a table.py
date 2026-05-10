import sqlite3
import pandas as pd

conn = sqlite3.connect('database.sqlite')
print("Opened database successfully")

conn.execute("DROP TABLE IF EXISTS class_10")

conn.execute('''
CREATE TABLE class_10 (
    s_NO INTEGER PRIMARY KEY AUTOINCREMENT,
    Roll_NO INT NOT NULL,
    Name TEXT NOT NULL,
    Age INT DEFAULT(15),
    Gender TEXT NOT NULL,
    Email_ID TEXT NOT NULL,
    Contact_NO REAL NOT NULL
);
''')

print("Table created successfully")

conn.execute("""
INSERT INTO class_10
(Roll_NO, Name, Age, Gender, Email_ID, Contact_NO)

VALUES
(1, 'abeeha', 15, 'female', 'abeeha@example.com', 1234567890)
""")

conn.commit()

print("Records inserted successfully")

tables = pd.read_sql("SELECT * FROM class_10", conn)
print(tables)

conn.close()