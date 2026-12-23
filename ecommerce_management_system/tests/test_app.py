import os
import tempfile
import unittest
import database
from app import app

class EcommerceAppTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        database.DB_PATH = __import__("pathlib").Path(self.tmp.name) / "test.db"
        database.init_db()
        app.config["TESTING"] = True
        self.client = app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def test_dashboard_loads(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_products_page_loads(self):
        self.assertEqual(self.client.get("/products").status_code, 200)

    def test_add_product(self):
        response = self.client.post("/products", data={
            "name":"Test Keyboard","category":"Electronics","price":"999","stock":"4"
        }, follow_redirects=True)
        self.assertIn(b"Test Keyboard", response.data)

    def test_add_customer(self):
        response = self.client.post("/customers", data={
            "name":"Test User","email":"test@example.com","phone":"9000000000"
        }, follow_redirects=True)
        self.assertIn(b"Test User", response.data)

    def test_order_reduces_stock(self):
        db=database.get_db()
        customer=db.execute("SELECT id FROM customers LIMIT 1").fetchone()
        product=db.execute("SELECT id,stock FROM products LIMIT 1").fetchone()
        before=product["stock"]
        db.close()
        response=self.client.post("/orders",data={
            "customer_id":customer["id"],"product_id":product["id"],"quantity":"2"
        },follow_redirects=True)
        self.assertIn(b"Order placed successfully",response.data)
        db=database.get_db()
        after=db.execute("SELECT stock FROM products WHERE id=?",(product["id"],)).fetchone()["stock"]
        db.close()
        self.assertEqual(after,before-2)

    def test_reports_load(self):
        self.assertEqual(self.client.get("/reports").status_code,200)

if __name__ == "__main__":
    unittest.main()
