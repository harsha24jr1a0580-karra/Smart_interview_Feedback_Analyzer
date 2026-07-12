import sqlite3

conn = sqlite3.connect("interview.db")
cursor = conn.cursor()

# Show all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:")
print(cursor.fetchall())

# Show all users
cursor.execute("SELECT * FROM users")
print("\nUsers:")
for row in cursor.fetchall():
    print(row)

# Show interview results
cursor.execute("SELECT * FROM results")
print("\nResults:")
for row in cursor.fetchall():
    print(row)

conn.close()