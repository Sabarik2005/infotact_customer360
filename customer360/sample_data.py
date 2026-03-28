import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)

rows = []

regions = ["North", "South", "East", "West"]
products = ["Laptop", "Mobile", "Shoes", "Watch", "Bag", "Headphones", "Keyboard"]

for customer in range(1, 101):
    customer_id = f"CUST{customer:03}"

    num_orders = random.randint(1, 5)

    for order in range(num_orders):
        invoice_id = f"INV{customer:03}{order:02}"
        purchase_date = datetime.now() - timedelta(days=random.randint(1, 365))

        num_products = random.randint(1, 3)

        selected_products = random.sample(products, num_products)

        for product in selected_products:
            rows.append({
                "invoice_id": invoice_id,
                "customer_id": customer_id,
                "purchase_date": purchase_date,
                "amount": random.randint(500, 10000),
                "product": product,
                "region": random.choice(regions),
                "quantity": random.randint(1, 3)
            })

df = pd.DataFrame(rows)
df.to_csv("data/retail_customers.csv", index=False)

print("Dataset with transactions created successfully")