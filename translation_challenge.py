import sqlite3
import pandas as pd

# =====================================================================
# --- Setup ---
# =====================================================================
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

sales_data = [
    ("Widget A", "Electronics", 29.99, 150, "2025-Q1"),
    ("Widget B", "Electronics", 49.99, 89, "2025-Q1"),
    ("Gadget X", "Accessories", 15.99, 300, "2025-Q1"),
    ("Widget A", "Electronics", 29.99, 200, "2025-Q2"),
    ("Gadget Y", "Accessories", 22.99, 175, "2025-Q2"),
    ("Widget C", "Electronics", 79.99, 50, "2025-Q2"),
    ("Gadget X", "Accessories", 15.99, 280, "2025-Q2"),
    ("Widget B", "Electronics", 49.99, 120, "2025-Q3"),
]

cursor.execute("""
    CREATE TABLE sales_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product TEXT NOT NULL,
        category TEXT NOT NULL,
        unit_price REAL NOT NULL,
        quantity INTEGER NOT NULL,
        quarter TEXT NOT NULL
    )
""")

# Fixed: Match 5 placeholders for the 5 elements in sales_data tuple rows
cursor.executemany(
    "INSERT INTO sales_data (product, category, unit_price, quantity, quarter) VALUES (?, ?, ?, ?, ?)", 
    sales_data
)
conn.commit()

df = pd.DataFrame(sales_data, columns=["product", "category", "unit_price", "quantity", "quarter"])

print("Data loaded in both SQL and pandas!\n")
print("=" * 60)

# =====================================================================
# --- 3. Solution: Total revenue per product ---
# =====================================================================

print("--- SQL Solution ---")
sql_query = """
    SELECT 
        product,
        SUM(unit_price * quantity) AS total_revenue
    FROM sales_data
    GROUP BY product;
"""
cursor.execute(sql_query)
sql_results = cursor.fetchall()

for row in sql_results:
    print(f"Product: {row[0]:<10} | Total Revenue: ${row[1]:,.2f}")


print("\n--- pandas Solution ---")
# Calculate revenue for each row first
df["revenue"] = df["unit_price"] * df["quantity"]

# Group by product and sum up the values
pandas_results = df.groupby("product")["revenue"].sum().reset_index()

for index, row in pandas_results.iterrows():
    print(f"Product: {row['product']:<10} | Total Revenue: ${row['revenue']:,.2f}")
# =====================================================================
# Q1: Which quarter had the highest total quantity sold?
# =====================================================================
print("\n[Q1] Which quarter had the highest total quantity sold?")

# --- SQL ---
sql_q1 = """
    SELECT quarter, SUM(quantity) AS total_qty
    FROM sales_data
    GROUP BY quarter
    ORDER BY total_qty DESC
    LIMIT 1;
"""
cursor.execute(sql_q1)
print("SQL Result:", cursor.fetchone())

# --- pandas ---
# Group, sum, sort values descending, and take the top row
pandas_q1 = df.groupby("quarter")["quantity"].sum().sort_values(ascending=False).head(1)
print("pandas Result:\n", pandas_q1, sep="")
print("-" * 40)


# =====================================================================
# Q2: What is the average unit price per category?
# =====================================================================
print("\n[Q2] What is the average unit price per category?")

# --- SQL ---
sql_q2 = """
    SELECT category, AVG(unit_price) AS avg_price
    FROM sales_data
    GROUP BY category;
"""
cursor.execute(sql_q2)
print("SQL Results:", cursor.fetchall())

# --- pandas ---
# Since there are repeating rows, calculating the mean of the unique unit prices per category
pandas_q2 = df.groupby("category")["unit_price"].mean().reset_index()
print("pandas Results:\n", pandas_q2, sep="")
print("-" * 40)


# =====================================================================
# Q3: Which products had total quantity over 200 across all quarters?
# =====================================================================
print("\n[Q3] Which products had total quantity over 200 across all quarters?")

# --- SQL ---
# Note: Filters aggregated metrics using HAVING instead of WHERE
sql_q3 = """
    SELECT product, SUM(quantity) AS total_qty
    FROM sales_data
    GROUP BY product
    HAVING total_qty > 200;
"""
cursor.execute(sql_q3)
print("SQL Results:", cursor.fetchall())

# --- pandas ---
# First aggregate, then filter the resulting groups using boolean indexing
grouped_products = df.groupby("product")["quantity"].sum().reset_index()
pandas_q3 = grouped_products[grouped_products["quantity"] > 200]
print("pandas Results:\n", pandas_q3, sep="")
print("-" * 40)


# =====================================================================
# BONUS: Use pd.read_sql() to run one of your SQL queries
# =====================================================================
print("\n[BONUS] Using pd.read_sql() to convert SQL outputs directly into a DataFrame:")

# Pass the SQL statement and the connection engine/object directly to pandas
bonus_df = pd.read_sql("SELECT category, AVG(unit_price) FROM sales_data GROUP BY category", conn)
print(bonus_df)

# Clean up database resource
conn.close()