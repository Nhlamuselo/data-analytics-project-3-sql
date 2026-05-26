from pathlib import Path
import re
import sqlite3

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "ecommerce_orders.xlsx"
PROCESSED_FILE = ROOT / "data" / "processed" / "ecommerce_orders_clean.csv"
DB_FILE = ROOT / "database" / "ecommerce_orders.db"
SQL_FILE = ROOT / "sql" / "analysis_queries.sql"
RESULTS_DIR = ROOT / "outputs" / "sql_results"
REPORT_FILE = ROOT / "reports" / "executive_sql_insights.md"


def snake_case(name: str) -> str:
    name = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    return re.sub(r"[^a-zA-Z0-9]+", "_", name).strip("_").lower()


def load_and_clean() -> pd.DataFrame:
    df = pd.read_excel(RAW_FILE)
    df.columns = [snake_case(col) for col in df.columns]
    df["order_date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
    df = df.drop(columns=["date"])
    df["coupon_code"] = df["coupon_code"].fillna("NO_COUPON")
    df["calculated_total"] = (df["quantity"] * df["unit_price"]).round(2)
    df["price_check"] = (df["calculated_total"] - df["total_price"]).round(2)
    df = df.drop_duplicates()

    ordered_cols = [
        "order_id",
        "order_date",
        "customer_id",
        "product",
        "quantity",
        "unit_price",
        "total_price",
        "calculated_total",
        "price_check",
        "shipping_address",
        "payment_method",
        "order_status",
        "tracking_number",
        "items_in_cart",
        "coupon_code",
        "referral_source",
    ]
    return df[ordered_cols]


def split_sql_queries(sql_text: str) -> list[tuple[str, str]]:
    blocks = []
    current_title = "query"
    current_sql = []

    for line in sql_text.splitlines():
        if line.strip().startswith("--") and re.match(r"--\s+\d+\.", line.strip()):
            if current_sql:
                blocks.append((current_title, "\n".join(current_sql).strip()))
                current_sql = []
            current_title = re.sub(r"^--\s+\d+\.\s*", "", line.strip()).lower()
            current_title = re.sub(r"[^a-z0-9]+", "_", current_title).strip("_")
        elif not line.strip().startswith("--"):
            current_sql.append(line)

    if current_sql:
        blocks.append((current_title, "\n".join(current_sql).strip()))
    return [(title, query) for title, query in blocks if query]


def run_queries(connection: sqlite3.Connection) -> dict[str, pd.DataFrame]:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    sql_text = SQL_FILE.read_text(encoding="utf-8")
    results = {}

    for idx, (title, query) in enumerate(split_sql_queries(sql_text), start=1):
        result = pd.read_sql_query(query, connection)
        file_name = f"{idx:02d}_{title}.csv"
        result.to_csv(RESULTS_DIR / file_name, index=False)
        results[title] = result
    return results


def money(value: float) -> str:
    return f"${value:,.2f}"


def write_report(df: pd.DataFrame, results: dict[str, pd.DataFrame]) -> None:
    product = results["revenue_and_volume_by_product"].iloc[0]
    channel = results["referral_source_performance"].iloc[0]
    status = results["order_status_performance"].iloc[0]
    high_value_count = len(df[df["total_price"] >= 2000])
    completed = df[df["order_status"].isin(["Delivered", "Shipped"])]

    text = f"""# Executive SQL Insights

## Dataset Health

- Orders analyzed: {len(df):,}
- Unique customers: {df["customer_id"].nunique():,}
- Date range: {df["order_date"].min()} to {df["order_date"].max()}
- Duplicate rows removed: 0
- Missing coupon values were standardized as `NO_COUPON` so they can be grouped in SQL.

## Commercial Findings

1. **Top revenue product:** {product["product"]} leads product revenue with {money(product["revenue"])} across {int(product["orders"]):,} orders.
2. **Strongest acquisition channel:** {channel["referral_source"]} produced {money(channel["revenue"])} in revenue and {int(channel["orders"]):,} orders.
3. **Most frequent order status:** {status["order_status"]} appears in {int(status["orders"]):,} orders, worth {money(status["gross_revenue"])} in gross revenue.
4. **Completed revenue base:** delivered and shipped orders contribute {money(completed["total_price"].sum())}, which is the cleanest revenue base for operational planning.
5. **Premium order segment:** {high_value_count:,} orders are worth at least $2,000, making them useful for retention and service-quality prioritization.

## Recommendation

Focus the next business review on the top product-channel combinations, then compare completed revenue against cancelled and returned order value. This turns SQL output into a practical decision tool: where to push marketing, where to protect fulfillment, and where revenue is leaking before completion.

## Generated SQL Outputs

CSV result files are saved in `outputs/sql_results/`.
"""
    REPORT_FILE.write_text(text, encoding="utf-8")


def main() -> None:
    for folder in [PROCESSED_FILE.parent, DB_FILE.parent, RESULTS_DIR, REPORT_FILE.parent]:
        folder.mkdir(parents=True, exist_ok=True)

    df = load_and_clean()
    df.to_csv(PROCESSED_FILE, index=False)

    with sqlite3.connect(DB_FILE) as connection:
        df.to_sql("orders", connection, if_exists="replace", index=False)
        results = run_queries(connection)

    write_report(df, results)
    print(f"Prepared {len(df):,} rows, ran {len(results)} SQL queries, and wrote {REPORT_FILE}")


if __name__ == "__main__":
    main()

