# Grossery Management System

A Python Flask and SQLite web application for managing grocery products, customers, orders, stock, and sales reports.

## Application Output

After running the application, open **http://127.0.0.1:5000** in your browser.

Add your actual application screenshots to the `screenshots` folder using the filenames below. The images will then appear automatically in this README on GitHub.



## Features

- Dashboard with product, order, revenue, and low-stock summaries
- Add and view grocery products
- Add and view customers
- Place customer orders
- Automatically update product stock when an order is placed
- Update order status
- View sales and order reports
- SQLite database created automatically by the application

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2

## Project Structure

```text
ecommerce_management_system/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── ecommerce.db                 # Created automatically; not committed
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── products.html
│   ├── customers.html
│   ├── orders.html
│   └── reports.html
├── static/
│   └── style.css
├── screenshots/
│   ├── dashboard.png
│   ├── products.png
│   ├── customers.png
│   ├── orders.png
│   └── reports.png
└── tests/
    └── test_app.py
```

## Installation and Setup

1. Clone or download this repository.
2. Open the project folder in PyCharm or PowerShell.
3. Create and activate a virtual environment (recommended):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   python app.py
   ```

6. Open **http://127.0.0.1:5000** in your browser.

## How to Capture and Add Output Screenshots

1. Run the application with `python app.py`.
2. Open each page in your browser: Dashboard, Products, Customers, Orders, and Reports.
3. Press **Windows + Shift + S** to capture the page.
4. Save each image inside the project's `screenshots` folder with these exact names:
   - `dashboard.png`
   - `products.png`
   - `customers.png`
   - `orders.png`
   - `reports.png`
5. In PowerShell, from the folder containing `README.md`, run:

   ```powershell
   git add README.md screenshots/
   git commit -m "Add README and application screenshots"
   git push origin main
   ```

Use only fictional customer details in screenshots. Do not show passwords, private information, or real customer data.

## Running Tests

Run the test suite from the project folder:

```powershell
python -m unittest discover -s tests -v
```

## Database

The application uses SQLite. The database file is generated locally when the application starts. It is excluded from Git by `.gitignore`, so each user gets a local database.

## Author

**Mayuresh Shinde**

## Disclaimer

This is an educational portfolio project. Use fictional data for demonstrations. It is not intended to process real customer payments or sensitive customer information.
