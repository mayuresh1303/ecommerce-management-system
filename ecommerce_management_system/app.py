from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-development-secret"
init_db()

@app.route("/")
def dashboard():
    db = get_db()
    stats = {
        "products": db.execute("SELECT COUNT(*) FROM products").fetchone()[0],
        "orders": db.execute("SELECT COUNT(*) FROM orders").fetchone()[0],
        "revenue": db.execute("SELECT COALESCE(SUM(total), 0) FROM orders WHERE status != 'Cancelled'").fetchone()[0],
        "low_stock": db.execute("SELECT COUNT(*) FROM products WHERE stock <= 5").fetchone()[0],
    }
    recent = db.execute("""SELECT orders.id, customers.name, orders.total, orders.status, orders.created_at
                           FROM orders JOIN customers ON customers.id=orders.customer_id
                           ORDER BY orders.id DESC LIMIT 6""").fetchall()
    return render_template("dashboard.html", stats=stats, recent=recent)

@app.route("/products", methods=["GET", "POST"])
def products():
    db = get_db()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        price = request.form.get("price", "0")
        stock = request.form.get("stock", "0")
        if not name or not category:
            flash("Product name and category are required.", "error")
        else:
            try:
                price_value, stock_value = float(price), int(stock)
                if price_value <= 0 or stock_value < 0: raise ValueError
                db.execute("INSERT INTO products(name, category, price, stock) VALUES(?,?,?,?)",
                           (name, category, price_value, stock_value))
                db.commit()
                flash("Product added successfully.", "success")
                return redirect(url_for("products"))
            except ValueError:
                flash("Enter a positive price and a non-negative whole-number stock.", "error")
    rows = db.execute("SELECT * FROM products ORDER BY id DESC").fetchall()
    return render_template("products.html", products=rows)

@app.route("/customers", methods=["GET", "POST"])
def customers():
    db = get_db()
    if request.method == "POST":
        name, email, phone = (request.form.get(k, "").strip() for k in ("name","email","phone"))
        if not name or not email or not phone:
            flash("All customer fields are required.", "error")
        else:
            try:
                db.execute("INSERT INTO customers(name,email,phone) VALUES(?,?,?)",(name,email,phone))
                db.commit()
                flash("Customer added successfully.", "success")
                return redirect(url_for("customers"))
            except Exception:
                db.rollback()
                flash("That email may already be registered.", "error")
    rows = db.execute("SELECT * FROM customers ORDER BY id DESC").fetchall()
    return render_template("customers.html", customers=rows)

@app.route("/orders", methods=["GET", "POST"])
def orders():
    db = get_db()
    if request.method == "POST":
        try:
            customer_id = int(request.form["customer_id"])
            product_id = int(request.form["product_id"])
            quantity = int(request.form["quantity"])
            product = db.execute("SELECT * FROM products WHERE id=?", (product_id,)).fetchone()
            customer = db.execute("SELECT * FROM customers WHERE id=?", (customer_id,)).fetchone()
            if not product or not customer or quantity < 1 or quantity > product["stock"]:
                raise ValueError
            total = product["price"] * quantity
            cur = db.execute("INSERT INTO orders(customer_id,total,status) VALUES(?,?,'Processing')",
                             (customer_id,total))
            db.execute("INSERT INTO order_items(order_id,product_id,quantity,unit_price) VALUES(?,?,?,?)",
                       (cur.lastrowid,product_id,quantity,product["price"]))
            db.execute("UPDATE products SET stock=stock-? WHERE id=?", (quantity,product_id))
            db.commit()
            flash("Order placed successfully.", "success")
            return redirect(url_for("orders"))
        except (ValueError, KeyError, TypeError):
            db.rollback()
            flash("Please choose a valid customer, product and available quantity.", "error")
    customers_list = db.execute("SELECT * FROM customers ORDER BY name").fetchall()
    products_list = db.execute("SELECT * FROM products WHERE stock > 0 ORDER BY name").fetchall()
    rows = db.execute("""SELECT orders.*, customers.name AS customer_name FROM orders
                         JOIN customers ON customers.id=orders.customer_id ORDER BY orders.id DESC""").fetchall()
    return render_template("orders.html", orders=rows, customers=customers_list, products=products_list)

@app.route("/orders/<int:order_id>/status", methods=["POST"])
def update_order_status(order_id):
    status = request.form.get("status")
    if status not in {"Processing","Shipped","Delivered","Cancelled"}:
        flash("Invalid order status.", "error")
    else:
        db = get_db()
        db.execute("UPDATE orders SET status=? WHERE id=?", (status,order_id))
        db.commit()
        flash("Order status updated.", "success")
    return redirect(url_for("orders"))

@app.route("/reports")
def reports():
    db = get_db()
    totals = db.execute("""SELECT status, COUNT(*) AS count, COALESCE(SUM(total),0) AS amount
                           FROM orders GROUP BY status ORDER BY status""").fetchall()
    top = db.execute("""SELECT products.name, SUM(order_items.quantity) AS sold
                        FROM order_items JOIN products ON products.id=order_items.product_id
                        GROUP BY products.id ORDER BY sold DESC LIMIT 5""").fetchall()
    return render_template("reports.html", totals=totals, top=top)

if __name__ == "__main__":
    import webbrowser
    from threading import Timer
    Timer(1.2, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    app.run(debug=True, use_reloader=False)
