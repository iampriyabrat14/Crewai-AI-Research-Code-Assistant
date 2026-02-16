import duckdb
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

DB_NAME = "analytics.duckdb"

NUM_CUSTOMERS = 50
NUM_PRODUCTS = 10
NUM_ORDERS = 500

cities = ["Delhi", "Mumbai", "Bangalore", "Pune", "Hyderabad"]
segments = ["Consumer", "Corporate"]

customers = pd.DataFrame({
    "customer_id": range(1, NUM_CUSTOMERS + 1),
    "name": [f"Customer_{i}" for i in range(1, NUM_CUSTOMERS + 1)],
    "city": np.random.choice(cities, NUM_CUSTOMERS),
    "segment": np.random.choice(segments, NUM_CUSTOMERS)
})

categories = ["Electronics", "Furniture"]

products = pd.DataFrame({
    "product_id": range(101, 101 + NUM_PRODUCTS),
    "product_name": [f"Product_{i}" for i in range(1, NUM_PRODUCTS + 1)],
    "category": np.random.choice(categories, NUM_PRODUCTS),
    "price": np.random.randint(1000, 50000, NUM_PRODUCTS)
})

start_date = datetime(2025, 1, 1)

sales_data = []
for i in range(NUM_ORDERS):
    order_date = start_date + timedelta(days=random.randint(0, 180))
    sales_data.append([
        1000 + i,
        random.randint(1, NUM_CUSTOMERS),
        random.randint(101, 100 + NUM_PRODUCTS),
        order_date,
        random.randint(1, 5)
    ])

sales = pd.DataFrame(sales_data, columns=[
    "order_id", "customer_id", "product_id", "order_date", "quantity"
])

months = pd.date_range("2025-01-01", periods=6, freq="MS")

targets = pd.DataFrame({
    "month": months.strftime("%Y-%m"),
    "target_revenue": np.random.randint(200000, 400000, len(months))
})

con = duckdb.connect(DB_NAME)

con.execute("CREATE OR REPLACE TABLE customers AS SELECT * FROM customers")
con.register("customers", customers)

con.execute("CREATE OR REPLACE TABLE products AS SELECT * FROM products")
con.register("products", products)

con.execute("CREATE OR REPLACE TABLE sales AS SELECT * FROM sales")
con.register("sales", sales)

con.execute("CREATE OR REPLACE TABLE targets AS SELECT * FROM targets")
con.register("targets", targets)

con.close()

print("✅ Dummy Database Created")
