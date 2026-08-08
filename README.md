# 🏦 Bank Transaction Analytics

**Premium Banking Analytics Project**  
Stack: Python · Pandas · NumPy · Seaborn · Matplotlib · MySQL · SQLAlchemy

---

## Overview

End-to-end analytics pipeline on synthetic Indian banking data:

- **2,000** customers
- **2,800** accounts
- **40,000** transactions (2023–2025)

Analyzes:

- Spending by category
- Monthly inflow vs outflow
- Channel distribution (UPI, ATM, MobileApp, etc.)
- Transaction type mix
- Top customers by volume
- Hourly transaction patterns

---

## Project Structure

```
bank_transaction_analytics/
├── data/                  # Generated CSV datasets
│   ├── customers.csv
│   ├── accounts.csv
│   └── transactions.csv
├── sql/
│   └── schema.sql         # MySQL schema
├── outputs/               # Charts + KPI CSVs (generated)
├── generate_data.py       # Synthetic data generator (Faker)
├── load_to_mysql.py       # Load CSVs → MySQL
├── analysis.py            # Analytics + visualizations
├── requirements.txt
└── README.md
```

---

## Setup & Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Generate data (optional – data already included)

```bash
python generate_data.py
```

### 3. Create MySQL database & load data

Make sure MySQL is running. Then:

```bash
python load_to_mysql.py
```

Default credentials used in scripts:

| Setting   | Value          |
|-----------|----------------|
| Host      | localhost      |
| Database  | bank_analytics |
| User      | analytics      |
| Password  | analytics123   |

> Create the user if needed:
> ```sql
> CREATE USER 'analytics'@'localhost' IDENTIFIED BY 'analytics123';
> GRANT ALL PRIVILEGES ON bank_analytics.* TO 'analytics'@'localhost';
> FLUSH PRIVILEGES;
> ```

### 4. Run analysis

```bash
python analysis.py
```

Charts and KPIs will be saved in the `outputs/` folder.

---

## Sample Outputs

| File | Description |
|------|-------------|
| `01_category_spending.png` | Bar chart – spending by category |
| `02_monthly_flow.png` | Monthly inflow vs outflow trend |
| `03_channels.png` | Transaction count by channel |
| `04_txn_types.png` | Pie chart of transaction types |
| `05_hourly.png` | Hourly transaction pattern |
| `kpis.csv` | High-level KPIs |
| `top_customers.csv` | Top 12 customers by volume |

---

## Tech Stack

- **Data Generation**: Faker + NumPy
- **Data Processing**: Pandas
- **Database**: MySQL + SQLAlchemy + PyMySQL
- **Visualization**: Matplotlib + Seaborn

---

## License

This project is for educational / portfolio purposes.
