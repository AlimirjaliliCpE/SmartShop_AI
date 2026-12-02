
import sqlite3
import json
from pathlib import Path

# مسیر اصلی پروژه
BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "data"
DB_PATH = DB_DIR / "products.db"


def get_connection():
    DB_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            brand TEXT NOT NULL,
            price INTEGER NOT NULL CHECK(price >= 0),
            description TEXT,
            features TEXT,
            rating REAL DEFAULT 0,
            stock BOOLEAN DEFAULT 1,
            image TEXT
        )
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_products_category
        ON products(category)
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


def get_all_products():
    connection = get_connection()

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM products")

    products = []

    for row in cursor.fetchall():
        product = dict(row)

        if product["features"]:
            product["features"] = json.loads(product["features"])

        products.append(product)

    connection.close()

    return products


if __name__ == "__main__":
    init_db()
