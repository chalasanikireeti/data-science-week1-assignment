"""Reproduce the Week 1 cleaning audit and delivered sales analysis."""

from math import ceil
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw = pd.read_csv(ROOT / "data/raw/Amazon_dirty_demo.csv")
clean = pd.read_csv(ROOT / "data/cleaned/amazon_cleaned.csv")

# The demo file appends deliberately altered copies after the original orders.
reconstructed = raw.drop_duplicates("OrderID", keep="first").reset_index(drop=True)
pd.testing.assert_frame_equal(reconstructed, clean)
assert clean.OrderID.is_unique
assert not clean.isna().any().any()

for label, frame in [("Raw", raw), ("Cleaned", clean)]:
    date = pd.to_datetime(frame.OrderDate, format="%Y-%m-%d", errors="coerce")
    checks = {
        "rows": len(frame),
        "missing cells": int(frame.isna().sum().sum()),
        "exact duplicates beyond first": int(frame.duplicated().sum()),
        "repeated order IDs beyond first": int(frame.OrderID.duplicated().sum()),
        "invalid dates": int(date.isna().sum()),
        "nonpositive quantity": int(frame.Quantity.le(0).sum()),
        "nonpositive unit price": int(frame.UnitPrice.le(0).sum()),
        "invalid discount": int((~frame.Discount.between(0, 1)).sum()),
        "negative tax": int(frame.Tax.lt(0).sum()),
        "negative shipping": int(frame.ShippingCost.lt(0).sum()),
    }
    print(label, checks)

delivered = clean.loc[clean.OrderStatus.eq("Delivered")].copy()
delivered["Month"] = pd.to_datetime(delivered.OrderDate).dt.to_period("M")
revenue = delivered.TotalAmount.sum()
print(f"Revenue {revenue:,.2f}, delivered orders {len(delivered):,}, "
      f"average order value {revenue / len(delivered):,.2f}, "
      f"units {delivered.Quantity.sum():,}")
print("Order status\n", clean.OrderStatus.value_counts())
monthly = delivered.groupby("Month").TotalAmount.sum()
print("Annual revenue\n", monthly.groupby(monthly.index.year).sum())
print("Peak / trough month", monthly.idxmax(), monthly.max(), monthly.idxmin(), monthly.min())

for field in ["Category", "ProductName", "PaymentMethod"]:
    ranked = delivered.groupby(field).TotalAmount.sum().nlargest(10)
    print(f"Revenue by {field}\n", ranked)
print("Top products by units\n", delivered.groupby("ProductName").Quantity.sum().nlargest(5))
print("Cities by delivered orders\n", delivered.City.value_counts().head(10))
threshold = delivered.TotalAmount.quantile(.90)
print("Cities by high-value orders\n", delivered.loc[delivered.TotalAmount.ge(threshold), "City"].value_counts().head())
print("Payment revenue share\n", delivered.groupby("PaymentMethod").TotalAmount.sum() / revenue)

customers = delivered.groupby("CustomerID").TotalAmount.agg(["size", "sum"])
repeat = customers.loc[customers["size"].gt(1)]
print(f"Repeat ID share {len(repeat) / len(customers):.2%}, "
      f"repeat ID revenue share {repeat['sum'].sum() / revenue:.2%}, "
      f"top 20% ID revenue share {customers['sum'].nlargest(ceil(.2 * len(customers))).sum() / revenue:.2%}")
print("Customer IDs with multiple names", clean.groupby("CustomerID").CustomerName.nunique().gt(1).sum())
print("City labels in multiple countries", clean.groupby("City").Country.nunique().gt(1).sum())
print("Maximum categories per product name", clean.groupby("ProductName").Category.nunique().max())

details = raw.drop(columns="OrderID")
other_id_matches = raw.loc[details.duplicated(keep=False)].groupby(list(details.columns)).OrderID.nunique()
print("Raw detail groups shared by distinct IDs", other_id_matches.gt(1).sum())
expected_amount = clean.Quantity * clean.UnitPrice * (1 - clean.Discount) + clean.Tax + clean.ShippingCost
assert (expected_amount - clean.TotalAmount).abs().le(.00500001).all()
