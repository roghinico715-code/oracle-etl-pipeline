# Oracle ETL Pipeline

A Python ETL pipeline that **extracts** data from an Oracle database, **cleans and transforms** it with pandas, and **loads** the result into a target table, with logging and error handling at every stage.

Built as a hands-on project to move SQL and shell-based data processing into Python.

---

## Pipeline flow

```mermaid
flowchart LR
    A[(Oracle<br/>source table)] -->|oracledb| B[Extract]
    B --> C[Transform<br/>pandas]
    C --> D[Validate]
    D -->|oracledb<br/>batch insert| E[(Oracle<br/>target table)]
    D -.->|bad rows| F[rejected_rows.csv]
```

```
Oracle (source) → Extract → Transform (pandas) → Validate → Load → Oracle (target)
                                                     └──→ rejected rows saved to CSV
```

| Stage | What it does |
|---|---|
| **Extract** | Connects with `oracledb`, runs a SELECT using bind variables, loads results into a DataFrame |
| **Transform** | Trims text, standardizes dates, handles nulls, removes duplicates, fixes data types |
| **Validate** | Checks required fields and value rules; sends failing rows to `rejected_rows.csv` |
| **Load** | Inserts clean rows into the target table in batches, with commit and rollback on failure |
| **Logging** | Writes each step's row counts, timings, and errors to the console and a log file |

---

## Tech stack

- Python 3.10+
- pandas
- python-oracledb
- python-dotenv
- pytest

---

## Project structure

```
oracle-etl-pipeline/
├── src/
│   ├── extract.py        # read from Oracle into a DataFrame
│   ├── transform.py      # cleaning and business rules
│   ├── load.py           # batch insert into target table
│   └── main.py           # runs the full pipeline
├── tests/
│   └── test_transform.py # unit tests for transform logic
├── data/
│   └── sample/           # small sample/synthetic data
├── docs/
├── .env.example          # template for connection settings
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/roghinico715-code/oracle-etl-pipeline.git
cd oracle-etl-pipeline
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate          # Windows (Command Prompt)
# source venv/bin/activate     # Mac / Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure the database connection
Copy `.env.example` to `.env` and fill in your own details:
```
ORACLE_USER=your_user
ORACLE_PASSWORD=your_password
ORACLE_DSN=localhost:1521/XEPDB1
```
> `.env` is listed in `.gitignore` and is never committed.

### 5. Prepare the tables
Create a source table and a target table in your own test database (for example Oracle XE). Sample SQL for synthetic data can go in `data/sample/`.

### 6. Run the pipeline
```bash
python src/main.py
```

### 7. Run the tests
```bash
pytest
```

---

## Sample output

> Example log from a run on synthetic data. Replace with the output from your own run.

```
2026-12-01 10:15:02 | INFO  | Starting ETL run
2026-12-01 10:15:02 | INFO  | Extract: connected to Oracle
2026-12-01 10:15:03 | INFO  | Extract: 1,000 rows read from SOURCE_ORDERS
2026-12-01 10:15:03 | INFO  | Transform: removed 35 duplicate rows
2026-12-01 10:15:03 | INFO  | Transform: filled 12 missing values, standardized order_date
2026-12-01 10:15:03 | WARN  | Validate: 8 rows rejected, see rejected_rows.csv
2026-12-01 10:15:04 | INFO  | Load: 957 rows inserted into TARGET_ORDERS (batch size 500)
2026-12-01 10:15:04 | INFO  | ETL run completed in 2.1s
```

Example summary:

| Stage | Rows |
|---|---|
| Extracted | 1,000 |
| After de-duplication | 965 |
| Rejected | 8 |
| Loaded | 957 |

---

## Error handling

- Failed database connections are caught and logged with a clear message.
- If a batch insert fails, the transaction is **rolled back** so the target table is never left half-loaded.
- Invalid rows are written to `rejected_rows.csv` instead of stopping the run.

---

## What I learned

- Connecting to Oracle from Python with `oracledb`, including bind variables and batch inserts
- Re-creating SQL operations (joins, group by, de-duplication) in pandas
- Structuring a project into small, testable modules
- Keeping credentials out of source control with environment variables

## Next improvements

- [ ] Incremental loads (only new or changed rows)
- [ ] Configurable table names and rules through a config file
- [ ] More unit tests and a GitHub Actions workflow
- [ ] Scheduling the run automatically

---

## Author

**Rogh Inico**: [LinkedIn](https://linkedin.com/in/rogh-inico) · [GitHub](https://github.com/roghinico715-code)
