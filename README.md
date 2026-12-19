# E-Commerce ETL & Airflow Pipeline

Automated Python **ETL Pipeline** that extracts raw e-commerce order exports, enforces deduplication and data quality rules with **pandas**, and loads curated records into a **SQLite** analytics database.

## Pipeline Architecture

```mermaid
flowchart LR
    A[Raw Orders CSV] --> B[Extract<br/>pandas]
    B --> C[Transform<br/>Dedupe & Validate]
    C --> D[Load<br/>SQLite fact_orders]
    D --> E[Analytics & BI]
```

## Quick Start (Windows PowerShell)

```powershell
Copy-Item .env.example .env
pip install -r requirements.txt
python -m src.pipeline
pytest -v
```

## CI & Quality

- Automated linting (uff) and unit tests (pytest) run on every push via .github/workflows/ci.yml.
- See CONTRIBUTING.md for coding and testing conventions.

## License

Licensed under the [MIT License](LICENSE).
