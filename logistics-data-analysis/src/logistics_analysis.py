"""
Logistics Data Analysis - Week 1
Author: Aniruddha Mehta

This script loads the Olist order and item data, prepares delivery-related
features and calculates the main Week 1 logistics KPIs.
"""

from pathlib import Path
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def load_data():
    orders = pd.read_csv(RAW / "olist_orders_dataset.csv")
    items = pd.read_csv(RAW / "olist_order_items_dataset.csv")
    reviews = pd.read_csv(RAW / "olist_order_reviews_dataset.csv")
    return orders, items, reviews


def prepare_orders(orders):
    date_columns = [
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]

    for col in date_columns:
        orders[col] = pd.to_datetime(orders[col], errors="coerce")

    # Only delivered orders are used for delivery KPIs.
    delivered = orders[
        orders["order_status"].eq("delivered")
        & orders["order_delivered_customer_date"].notna()
        & orders["order_estimated_delivery_date"].notna()
    ].copy()

    delivered["delivery_days"] = (
        delivered["order_delivered_customer_date"]
        - delivered["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400

    delivered["delay_days"] = (
        delivered["order_delivered_customer_date"]
        - delivered["order_estimated_delivery_date"]
    ).dt.total_seconds() / 86400

    delivered["on_time"] = (delivered["delay_days"] <= 0).astype(int)

    return delivered


def calculate_item_metrics(items):
    item_metrics = (
        items.groupby("order_id")
        .agg(
            order_value=("price", "sum"),
            freight_value=("freight_value", "sum"),
            items_per_order=("order_item_id", "count"),
        )
        .reset_index()
    )

    return item_metrics


def calculate_kpis(delivered, item_metrics):
    df = delivered.merge(item_metrics, on="order_id", how="left")

    on_time_rate = df["on_time"].mean() * 100
    late_rate = 100 - on_time_rate
    avg_delivery_days = df["delivery_days"].mean()
    freight_per_order = df["freight_value"].mean()

    print("\n===== LOGISTICS KPI SUMMARY =====")
    print(f"On-Time Delivery Rate : {on_time_rate:.2f}%")
    print(f"Late Delivery Rate    : {late_rate:.2f}%")
    print(f"Average Delivery Days : {avg_delivery_days:.2f}")
    print(f"Freight Cost / Order  : {freight_per_order:.2f}")

    return df


def main():
    try:
        orders, items, reviews = load_data()
    except FileNotFoundError:
        print("Dataset not found.")
        print("Download the Olist dataset and place the CSV files in data/raw/.")
        return

    delivered = prepare_orders(orders)
    item_metrics = calculate_item_metrics(items)
    analysis_df = calculate_kpis(delivered, item_metrics)

    output = ROOT / "data" / "processed" / "logistics_analysis_ready.csv"
    analysis_df.to_csv(output, index=False)
    print(f"\nProcessed dataset saved to: {output}")


if __name__ == "__main__":
    main()
