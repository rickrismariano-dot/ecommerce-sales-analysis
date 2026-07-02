"""
generate_data.py
----------------
Creates a realistic (synthetic) e-commerce sales dataset for the analysis.

Why synthetic? It lets anyone reproduce this project with zero downloads or
accounts, while still containing believable patterns (seasonality, category
price differences) and a few *messy* values so we can practice data cleaning.

Run it with:  python scripts/generate_data.py
Output:       data/ecommerce_sales.csv
"""

import os
import random
from datetime import date, timedelta

import numpy as np
import pandas as pd

# A fixed random seed makes the output reproducible: everyone who runs this
# script gets the exact same dataset. Reproducibility is a core analyst habit.
SEED = 42
random.seed(SEED)
np.random.seed(SEED)

N_ORDERS = 5000
START_DATE = date(2024, 1, 1)
END_DATE = date(2024, 12, 31)

# Product catalog: category -> list of (product name, typical price)
CATALOG = {
    "Electronics": [
        ("Wireless Earbuds", 79.99),
        ("Bluetooth Speaker", 49.99),
        ("Smartwatch", 199.99),
        ("USB-C Charger", 24.99),
        ("Laptop Stand", 39.99),
    ],
    "Home & Kitchen": [
        ("Coffee Maker", 89.99),
        ("Air Fryer", 119.99),
        ("Knife Set", 59.99),
        ("Water Bottle", 19.99),
        ("Desk Lamp", 34.99),
    ],
    "Clothing": [
        ("T-Shirt", 22.99),
        ("Hoodie", 44.99),
        ("Sneakers", 74.99),
        ("Cap", 17.99),
        ("Socks (5-pack)", 14.99),
    ],
    "Books": [
        ("Data Analysis Guide", 29.99),
        ("Mystery Novel", 12.99),
        ("Cookbook", 24.99),
        ("Self-Help Bestseller", 18.99),
    ],
    "Beauty": [
        ("Face Serum", 34.99),
        ("Lipstick", 19.99),
        ("Shampoo", 12.99),
        ("Perfume", 64.99),
    ],
}

REGIONS = ["North", "South", "East", "West"]
SEGMENTS = ["Consumer", "Corporate", "Home Office"]
PAYMENTS = ["Credit Card", "PayPal", "Debit Card", "Gift Card"]

# Some categories sell more than others; weights bias the random choice.
CATEGORY_WEIGHTS = {
    "Electronics": 0.30,
    "Home & Kitchen": 0.25,
    "Clothing": 0.22,
    "Books": 0.13,
    "Beauty": 0.10,
}


def random_date_with_seasonality():
    """Pick an order date, biased so Nov/Dec (holidays) get more sales."""
    total_days = (END_DATE - START_DATE).days
    # Base weight 1.0 for every day, boosted for Nov & Dec (holiday season).
    days = [START_DATE + timedelta(days=i) for i in range(total_days + 1)]
    weights = []
    for d in days:
        w = 1.0
        if d.month in (11, 12):
            w = 2.2  # holiday shopping spike
        elif d.month in (6, 7):
            w = 1.3  # mid-year sales bump
        weights.append(w)
    weights = np.array(weights) / np.sum(weights)
    return np.random.choice(days, p=weights)


def build_rows():
    categories = list(CATEGORY_WEIGHTS.keys())
    cat_probs = list(CATEGORY_WEIGHTS.values())
    rows = []

    for i in range(1, N_ORDERS + 1):
        category = np.random.choice(categories, p=cat_probs)
        product, base_price = random.choice(CATALOG[category])

        # Vary the unit price slightly (+/- 10%) to mimic discounts/promos.
        unit_price = round(base_price * random.uniform(0.90, 1.10), 2)
        quantity = random.choices([1, 2, 3, 4, 5], weights=[50, 25, 13, 8, 4])[0]

        order_date = random_date_with_seasonality()

        rows.append(
            {
                "order_id": f"ORD-{100000 + i}",
                "order_date": order_date.isoformat(),
                "product": product,
                "category": category,
                "region": random.choice(REGIONS),
                "customer_segment": random.choices(
                    SEGMENTS, weights=[60, 25, 15]
                )[0],
                "payment_method": random.choice(PAYMENTS),
                "quantity": quantity,
                "unit_price": unit_price,
            }
        )
    return rows


def make_messy(df):
    """
    Inject a small amount of realistic 'mess' so the analysis notebook has
    something to clean. Real-world data is never perfectly tidy.
    """
    # 1) A handful of duplicate rows (double-recorded orders).
    dupes = df.sample(n=30, random_state=SEED)
    df = pd.concat([df, dupes], ignore_index=True)

    # 2) Some missing region values (~2%).
    missing_idx = df.sample(frac=0.02, random_state=SEED).index
    df.loc[missing_idx, "region"] = np.nan

    # 3) Inconsistent text casing in a few payment methods.
    casing_idx = df.sample(frac=0.03, random_state=1).index
    df.loc[casing_idx, "payment_method"] = df.loc[
        casing_idx, "payment_method"
    ].str.upper()

    return df


def main():
    rows = build_rows()
    df = pd.DataFrame(rows)
    df = make_messy(df)

    # Shuffle so duplicates/messy rows aren't all clustered at the end.
    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)

    out_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "ecommerce_sales.csv")
    df.to_csv(out_path, index=False)

    print(f"Wrote {len(df):,} rows to {out_path}")
    print(df.head())


if __name__ == "__main__":
    main()
