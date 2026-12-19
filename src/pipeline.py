from pathlib import Path
import sqlite3
import pandas as pd

def extract(csv_path: str | Path) -> pd.DataFrame:
    return pd.read_csv(csv_path)

def transform(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.drop_duplicates(subset=["order_id"]).copy()
    cleaned["order_date"] = pd.to_datetime(cleaned["order_date"]).dt.strftime("%Y-%m-%d")
    cleaned["status"] = cleaned["status"].str.strip().str.lower()
    cleaned["total_amount"] = (cleaned["quantity"] * cleaned["unit_price"]).round(2)
    cleaned = cleaned[(cleaned["unit_price"] > 0) & (cleaned["status"] == "completed")].reset_index(drop=True)
    return cleaned

def load(df: pd.DataFrame, db_path: str | Path, table_name: str = "fact_orders") -> None:
    db_file = Path(db_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_file) as conn:
        df.to_sql(table_name, conn, if_exists="replace", index=False)

def run_pipeline(raw_path: str = "data/raw/orders.csv", db_path: str = "data/output/ecommerce.db") -> pd.DataFrame:
    raw = extract(raw_path)
    curated = transform(raw)
    load(curated, db_path)
    return curated

if __name__ == "__main__":
    result = run_pipeline()
    print(f"Loaded {len(result)} curated orders.")
