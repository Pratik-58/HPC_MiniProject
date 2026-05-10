import pandas as pd
import random

def generate_dataset(rows=500000):
    print("Generating dataset...")

    data = {
        "order_id": [],
        "customer_id": [],
        "amount": [],
        "city": []
    }

    cities = ["Mumbai", "Pune", "Delhi", "Bangalore", "Chennai"]

    for i in range(rows):
        data["order_id"].append(i + 1)
        data["customer_id"].append(random.randint(1, 5000))
        data["amount"].append(random.randint(100, 1000))
        data["city"].append(random.choice(cities))

    df = pd.DataFrame(data)
    df.to_csv("orders.csv", index=False)

    print("Dataset created with", rows, "rows.")

if __name__ == "__main__":
    generate_dataset()