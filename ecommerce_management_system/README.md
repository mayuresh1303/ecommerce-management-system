# E-Commerce Management System

A beginner-friendly web-based E-Commerce Management System built with Python, Flask and SQLite. It demonstrates product inventory, customer records, order processing and simple sales reports.

## Features
- Dashboard with product, order, revenue and low-stock summaries
- Add and view products with price and stock validation
- Register and view customers
- Place orders with automatic stock deduction
- Update order status (Processing, Shipped, Delivered, Cancelled)
- Basic sales and top-selling-product reports
- SQLite database created automatically with fictional demo records

## Technology
Python 3.10+, Flask, SQLite, HTML, CSS, Jinja2, unittest

## Run locally (Windows)
1. Install Python and open this project folder in PyCharm.
2. (Recommended) Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Start the application:
   ```powershell
   python app.py
   ```
5. The browser should open automatically. If not, visit http://127.0.0.1:5000.

Keep the terminal open while using the app. Press Ctrl+C to stop the server.

## Screenshots
See `screenshots/dashboard_preview.png` for an illustrative dashboard preview. It is a design preview, not a captured runtime screenshot. Capture your own screenshots after running the application and replace/add them here.

Suggested screenshots:
- `screenshots/dashboard.png`
- `screenshots/products.png`
- `screenshots/customers.png`
- `screenshots/orders.png`
- `screenshots/reports.png`

## Tests
Run:
```powershell
python -m unittest discover -s tests -v
```

## Project structure
```text
ecommerce_management_system/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
├── static/
├── screenshots/
└── tests/
```

## Disclaimer
This is an educational portfolio project. It is not a production e-commerce platform and does not process real payments. Use fictional customer information only.

## Author
Mayuresh Shinde
