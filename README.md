# Databricks End-to-End Project

This workspace folder organizes a full Databricks project covering the complete analytics lifecycle: ingestion, medallion transforms, pipelines, analytics, ML, orchestration, apps, and testing.

## Project Structure

```
Final/
├── 00_setup/               # Environment & configuration
│   ├── configs/             # Parameter files, environment configs (dev/test/prod)
│   └── init_scripts/        # Cluster init scripts, library installs
├── 01_ingestion/            # Landing data into the lakehouse
│   ├── auto_loader/         # Auto Loader / read_files() ingestion notebooks
│   └── lakeflow_connect/    # Managed connector pipelines (Salesforce, PostgreSQL, etc.)
├── 02_pipelines/
│   └── sdp/                 # Lakeflow Spark Declarative Pipeline source files (streaming tables, MVs, expectations)
├── 03_transforms/           # Medallion architecture code
│   ├── bronze/              # Raw ingest notebooks/SQL (schema-on-read)
│   ├── silver/              # Cleaned, validated, deduplicated data
│   └── gold/                # Business-level aggregates, dimensions & facts
├── 04_analytics/            # SQL & BI
│   ├── queries/             # Saved Databricks SQL queries
│   └── dashboards/          # AI/BI dashboards (lvdash.json)
├── 05_notebooks/            # Exploratory & reporting notebooks
│   ├── eda/                 # Exploratory data analysis
│   └── reporting/           # Report/narrative notebooks
├── 06_ml/                   # Machine learning lifecycle
│   ├── feature_engineering/ # Feature engineering & feature views
│   ├── training/            # Model training & MLflow experiment tracking
│   └── serving/             # Model serving endpoints, batch scoring
├── 07_jobs/
│   └── orchestration/       # Lakeflow Jobs: task DAGs, schedules, triggers
├── 08_apps/                 # Databricks Apps (app.py, AppKit projects)
├── 09_tests/                # Quality & testing
│   ├── data_quality/        # Data quality checks, expectations, alerts
│   └── unit_tests/          # Pytest unit tests for transforms & functions
└── docs/                    # Architecture diagrams, runbooks, design docs
```

## Suggested Workflow Order

1. **Setup (00_setup)** — define configs, catalogs/schemas, compute policies.
2. **Ingest (01_ingestion)** — land source data into bronze with Auto Loader or a managed connector.
3. **Pipeline (02_pipelines)** — build a Spark Declarative Pipeline with streaming tables and expectations.
4. **Transform (03_transforms)** — bronze → silver → gold with clean naming, DQ checks, and slowly changing dimensions.
5. **Analyze (04_analytics, 05_notebooks)** — SQL queries, dashboards, EDA.
6. **ML (06_ml)** — features → training (MLflow) → serving.
7. **Orchestrate (07_jobs)** — schedule notebooks/pipelines as Lakeflow Jobs.
8. **Apps (08_apps)** — build a small app to expose results.
9. **Test & monitor (09_tests)** — data quality checks, unit tests, alerts.

## Tips

* Use one Unity Catalog schema per layer (e.g. `bronze`, `silver`, `gold`) in a dedicated project catalog.
* Keep source code in Git — consider a Declarative Automation Bundle (DAB) once the structure stabilizes.
* Name files by purpose: `ingest_orders.py`, `silver_orders_clean.sql`, `gold_sales_summary.sql`.
