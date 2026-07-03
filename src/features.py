import pandas as pd

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    df["is_night"] = df["hour"].apply(lambda x: 1 if x < 6 or x > 20 else 0)

    df["high_value_txn"] = (df["amount"] > 15000).astype(int)

    df["balance_ratio"] = df["amount"] / (df["balance_before"] + 1)

    # One-hot encoding
    df = pd.get_dummies(df, columns=["txn_type", "channel"], drop_first=True)

    drop_cols = ["timestamp", "member_id"]
    df = df.drop(columns=drop_cols)

    return df
