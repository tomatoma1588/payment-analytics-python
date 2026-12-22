import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "payments.db"

COUNTRIES = ["US", "GB", "DE", "UA", "PL", "FR"]
COUNTRY_WEIGHTS = [0.30, 0.18, 0.16, 0.14, 0.12, 0.10]

SCHEMES = ["visa", "mastercard", "amex"]
SCHEME_WEIGHTS = [0.52, 0.38, 0.10]

MERCHANTS = ["StreamBox", "CloudHost", "FitApp", "GameStore", "ShopEasy"]

DECLINE_CODES = [
    "insufficient_funds",
    "do_not_honor",
    "suspected_fraud",
    "issuer_unavailable",
    "expired_card",
]
DECLINE_WEIGHTS = [0.35, 0.25, 0.18, 0.12, 0.10]

# Вероятность одобрения по странам 
BASE_APPROVAL_BY_COUNTRY = {
    "US": 0.86,
    "GB": 0.84,
    "DE": 0.81,
    "PL": 0.78,
    "FR": 0.76,
    "UA": 0.71,
}


def init_db(conn: sqlite3.Connection) -> None:
    conn.execute("DROP TABLE IF EXISTS payments")
    conn.execute(
        """
        CREATE TABLE payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            merchant TEXT NOT NULL,
            country TEXT NOT NULL,
            card_scheme TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            status TEXT NOT NULL,
            decline_code TEXT,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()


def generate_rows(n: int = 1000) -> list[tuple]:
    random.seed(42)
    start_date = datetime(2026, 11, 1)
    rows = []

    for _ in range(n):
        country = random.choices(COUNTRIES, weights=COUNTRY_WEIGHTS, k=1)[0]
        scheme = random.choices(SCHEMES, weights=SCHEME_WEIGHTS, k=1)[0]
        merchant = random.choice(MERCHANTS)
        amount = round(random.uniform(5.0, 250.0), 2)
        currency = "USD"

        approval_prob = BASE_APPROVAL_BY_COUNTRY[country]
        if scheme == "amex":
            approval_prob -= 0.05

        is_approved = random.random() < approval_prob
        if is_approved:
            status = "approved"
            decline_code = None
        else:
            status = "declined"
            decline_code = random.choices(DECLINE_CODES, weights=DECLINE_WEIGHTS, k=1)[0]

        days_offset = random.randint(0, 29)
        seconds_offset = random.randint(0, 86399)
        created_at = (start_date + timedelta(days=days_offset, seconds=seconds_offset)).isoformat(
            sep=" "
        )

        rows.append(
            (merchant, country, scheme, amount, currency, status, decline_code, created_at)
        )

    return rows


def main() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        init_db(conn)
        rows = generate_rows(1000)
        conn.executemany(
            """
            INSERT INTO payments (
                merchant, country, card_scheme, amount, currency, status, decline_code, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )
        conn.commit()
        print(f"Done: inserted {len(rows)} rows into {DB_PATH}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
