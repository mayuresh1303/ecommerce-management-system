import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("ecommerce.db")

def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    db = get_db()
    db.executescript("""
    CREATE TABLE IF NOT EXISTS products(
      id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
      category TEXT NOT NULL, price REAL NOT NULL CHECK(price > 0),
      stock INTEGER NOT NULL CHECK(stock >= 0));
    CREATE TABLE IF NOT EXISTS customers(
      id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
      email TEXT NOT NULL UNIQUE, phone TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS orders(
      id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER NOT NULL,
      total REAL NOT NULL, status TEXT NOT NULL DEFAULT 'Processing',
      created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY(customer_id) REFERENCES customers(id));
    CREATE TABLE IF NOT EXISTS order_items(
      id INTEGER PRIMARY KEY AUTOINCREMENT, order_id INTEGER NOT NULL,
      product_id INTEGER NOT NULL, quantity INTEGER NOT NULL,
      unit_price REAL NOT NULL,
      FOREIGN KEY(order_id) REFERENCES orders(id),
      FOREIGN KEY(product_id) REFERENCES products(id));
    """)
    if db.execute("SELECT COUNT(*) FROM products").fetchone()[0] == 0:
        db.executemany("INSERT INTO products(name,category,price,stock) VALUES(?,?,?,?)", [
          ("Wireless Headphones","Electronics",2499,18),
          ("Classic Backpack","Accessories",1299,12),
          ("Smart Watch","Electronics",3999,7),
          ("Ceramic Coffee Mug","Home",399,30)])
    if db.execute("SELECT COUNT(*) FROM customers").fetchone()[0] == 0:
        db.executemany("INSERT INTO customers(name,email,phone) VALUES(?,?,?)", [
          ("Aarav Sharma","aarav.demo@example.com","9000000001"),
          ("Anaya Patil","anaya.demo@example.com","9000000002")])
    db.commit()
    db.close()
