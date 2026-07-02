"""Quick helper: prints the headline numbers used in the README."""
import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).parent.parent / "data" / "ecommerce_sales.csv")
df = df.drop_duplicates()
df["region"] = df["region"].fillna("Unknown")
df["total_sales"] = df["quantity"] * df["unit_price"]
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
cat = df.groupby("category")["total_sales"].sum().sort_values(ascending=False)
monthly = df.groupby("month")["total_sales"].sum()
prod = df.groupby("product")["total_sales"].sum().sort_values(ascending=False)
region = df.groupby("region")["total_sales"].sum().sort_values(ascending=False)
aov = df.groupby("order_id")["total_sales"].sum().mean()

print(f"revenue={df['total_sales'].sum():,.2f}")
print(f"orders={df['order_id'].nunique():,}")
print(f"aov={aov:,.2f}")
print(f"units={df['quantity'].sum():,}")
print(f"top_category={cat.index[0]} ({cat.iloc[0]/df['total_sales'].sum()*100:.1f}%)")
print(f"best_month={months[monthly.idxmax()-1]}")
print(f"best_product={prod.index[0]}")
print(f"top_region={region.index[0]}")
