import numpy  as np
import pandas as pd
from datetime import datetime, timedelta
import random

def generate_sacco_data(n=10000, fraud_ratio=0.05):
    np.random.seed(42)

    data = []

    start_date = datetime(2023, 1, 1)

    for i in range(n):
        member_id = np.random.randint(1000, 2000)
        amount = np.random.exponential(scale=5000)
        txn_type = np.random.choice(["deposit", "withdrawal", "loan", "transfer"])
        channel = np.random.choice(["mobile", "branch", "agent"])
        balance_before = np.random.randint(1000, 50000)

        is_fraud = 0

        # Fraud logic (synthetic rules)
        if amount > 20000 and txn_type == "withdrawal":
            is_fraud = 1
        if channel == "agent" and amount > 15000:
            is_fraud = 1
        if random.random() < fraud_ratio:
            is_fraud = 1

        timestamp = start_date + timedelta(minutes=np.random.randint(0, 100000))

        data.append([
            member_id,
            amount,
            txn_type,
            channel,
            balance_before,
            timestamp,
            is_fraud
        ])

    df = pd.DataFrame(data, columns=[
        "member_id", "amount", "txn_type",
        "channel", "balance_before",
        "timestamp", "is_fraud"
    ])

    return df


if __name__ == "__main__":
    df = generate_sacco_data()
    df.to_csv("data/synthetic_transactions.csv", index=False)
    print("Synthetic data generated.")
