import sqlite3

# 1. Connect to the database (creates 'company.db' if it doesn't exist)
conn = sqlite3.connect("company.db")

# 2. Create a cursor object to run SQL commands
cursor = conn.cursor()

# 3. Create a table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        role TEXT
    )
""")

# 4. Insert data safely using placeholders (?) to prevent SQL injection
cursor.execute(
    "INSERT INTO employees (name, role) VALUES (?, ?)",
    ("Aarav", "Developer")
)

# Save (commit) the changes to the database file
conn.commit()

# 5. Query (read) the data
cursor.execute("SELECT * FROM employees")
rows = cursor.fetchall()

for row in rows:
    print(row)  # Output: (1, 'Aarav', 'Developer')

# 6. Close the connection
conn.close()