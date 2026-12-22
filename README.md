# payment-analytics-python
# Payment Analytics with Python & SQLite

Educational portfolio project extending [`sql-payments-analytics`](https://github.com/tomatoma1588/sql-payments-analytics).  
All data is **synthetic** (generated locally with a fixed seed for reproducibility). No real payment or merchant data is used.

## Overview
This project connects SQL queries with Python (`sqlite3`, `pandas`, and `matplotlib`) to analyze synthetic payment transactions:
- Generates a reproducible dataset of 1,000 payment transactions (`merchant`, `country`, `card_scheme`, `amount`, `currency`, `status`, `decline_code`, `created_at`) and loads it into a local SQLite database (`data/payments.db`).
- Runs standalone `.sql` scripts from Python and loads query results into `pandas` DataFrames.
- Prints summary tables and short takeaways to the terminal, and saves charts to `outputs/`.

## Project Structure
- `data/generate_data.py` — synthetic transaction generator and SQLite database initializer
- `sql/approval_by_country.sql` — approval rate breakdown by country
- `sql/approval_by_scheme.sql` — approval rate breakdown by card scheme
- `sql/top_declines.sql` — top decline reasons by transaction count, share of declines, and USD volume
- `src/analyze.py` — executes SQL queries, prints takeaways, and saves charts
- `outputs/` — generated PNG charts (`approval_by_country.png`, `top_declines.png`)
- `requirements.txt` — Python dependencies

## How to Run
```bash
pip install -r requirements.txt
python data/generate_data.py
python src/analyze.py


## Key Findings
- **Highest approval rate:** US (88.14%)
- **Lowest approval rate:** UA (73.94%)
- **Weakest card scheme:** amex (71.08%)
- **Main decline reason:** `insufficient_funds` (64 txns, 35.56% of declines, $6,629.47 declined)