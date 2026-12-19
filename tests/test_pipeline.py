import pandas as pd
from src.pipeline import transform, load

def test_transform_deduplicates_and_filters():
    sample = pd.DataFrame([
        {"order_id": 1, "customer_id": "C1", "order_date": "2026-10-01", "product_category": "Tech", "quantity": 2, "unit_price": 50.0, "status": " Completed "},
        {"order_id": 1, "customer_id": "C1", "order_date": "2026-10-01", "product_category": "Tech", "quantity": 2, "unit_price": 50.0, "status": "completed"},
        {"order_id": 2, "customer_id": "C2", "order_date": "2026-10-02", "product_category": "Home", "quantity": 1, "unit_price": 0.0, "status": "cancelled"},
    ])
    out = transform(sample)
    assert len(out) == 1
    assert out.loc[0, "total_amount"] == 100.0
    assert out.loc[0, "status"] == "completed"

def test_load_writes_sqlite_table(tmp_path):
    df = pd.DataFrame([{"order_id": 10, "total_amount": 25.0}])
    db = tmp_path / "test.db"
    load(df, db, "fact_orders")
    assert db.exists()
