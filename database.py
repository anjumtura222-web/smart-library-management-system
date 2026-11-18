import sqlite3

# 1. Connect to the database (creates 'library.db' if it doesn't exist)
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# 2. Create the 'books' table to store book details
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        category TEXT
    )
""")

# 3. Save (commit) changes and close the database connection
conn.commit()
conn.close()

print("Database and 'books' table created successfully!")
