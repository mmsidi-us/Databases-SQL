import sqlite3

# 1. Setup the database and schema
connection = sqlite3.connect(":memory:")  # In-memory DB — disappears when script ends
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL,
        rating REAL,
        in_stock INTEGER DEFAULT 1
    )
""")

# 2. Insert sample data
products = [
    ("Wireless Mouse", "Accessories", 29.99, 4.5, 1),
    ("Mechanical Keyboard", "Accessories", 89.99, 4.8, 1),
    ("USB-C Hub", "Accessories", 34.99, 4.2, 0),
    ("27-inch Monitor", "Displays", 299.99, 4.6, 1),
    ("24-inch Monitor", "Displays", 179.99, 4.3, 1),
    ("Webcam HD", "Accessories", 49.99, 3.9, 1),
    ("Noise-Canceling Headphones", "Audio", 199.99, 4.7, 1),
    ("Bluetooth Speaker", "Audio", 59.99, 4.1, 0),
    ("Laptop Stand", "Accessories", 39.99, 4.4, 1),
    ("External SSD 1TB", "Storage", 89.99, 4.6, 1),
    ("External SSD 2TB", "Storage", 149.99, 4.5, 1),
    ("Flash Drive 64GB", "Storage", 12.99, 4.0, 1),
]

cursor.executemany("""
    INSERT INTO products (name, category, price, rating, in_stock) 
    VALUES (?, ?, ?, ?, ?)
""", products)
connection.commit()

# --- QUERIES ---

print("=== 1. Out of Stock Products ===")
# Fixed typo: changed 'catagory' to 'category'
cursor.execute("""
    SELECT name, category FROM products WHERE in_stock = 0
""")
for row in cursor.fetchall():
    print(f"{row[0]} ({row[1]})")

print("\n=== 2. Rating >= 4.5 and Price < $100 ===")
# Fixed: Removed '$' from price condition. Adjusted row indices to match selected columns.
cursor.execute("""
    SELECT name, rating, price FROM products WHERE rating >= 4.5 AND price < 100
""")
for row in cursor.fetchall():
    print(f"{row[0]} | Rating: {row[1]} | Price: ${row[2]}")

print("\n=== 3. Top 3 Most Expensive Accessories ===")
# Fixed: Added WHERE clause to filter for 'Accessories'. Adjusted row indexing.
cursor.execute("""
    SELECT name, price FROM products WHERE category = 'Accessories' ORDER BY price DESC LIMIT 3
""")
for row in cursor.fetchall():
    print(f"{row[0]} - ${row[1]}")

print("\n=== 4. Products with 'Monitor' in Name ===")
# Fixed: Adjusted indices to safely print all columns fetched by SELECT *
cursor.execute("""
    SELECT * FROM products WHERE name LIKE '%Monitor%'
""")
for row in cursor.fetchall():
    print(f"ID: {row[0]} | {row[1]} | Cat: {row[2]} | ${row[3]} | Rating: {row[4]} | Stock: {row[5]}")

print("\n=== 5. In-Stock, Non-Accessories (Sorted by Category then Price) ===")
# Fixed: Added missing FROM clause, fixed 'catagory' typo, corrected != syntax, explicitly checked in_stock = 1
cursor.execute("""
    SELECT name, category, price FROM products 
    WHERE category != 'Accessories' AND in_stock = 1
    ORDER BY category ASC, price ASC
""")
for row in cursor.fetchall():
    print(f"[{row[1]}] {row[0]} - ${row[2]}")

# Clean up
connection.close()