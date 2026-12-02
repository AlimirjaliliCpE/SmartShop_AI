
from database import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.execute("""
    SELECT category, COUNT(*) AS total
    FROM products
    GROUP BY category
    ORDER BY category
""")

print("\nProduct categories:")

for row in cursor.fetchall():
    print(f"{row['category']}: {row['total']} products")

cursor.execute("SELECT COUNT(*) FROM products")
total = cursor.fetchone()[0]

print(f"\nTotal products: {total}")

if total == 30:
    print("Database verification successful!")
else:
    print("Warning: Expected 30 products.")

connection.close()
