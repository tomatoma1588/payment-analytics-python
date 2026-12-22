import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "payments.db"
SQL_DIR = ROOT / "sql"
OUTPUTS_DIR = ROOT / "outputs"


def run_sql(conn: sqlite3.Connection, filename: str) -> pd.DataFrame:
    query = (SQL_DIR / filename).read_text(encoding="utf-8")
    return pd.read_sql_query(query, conn)


def plot_approval_by_country(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(df["country"], df["approval_rate_pct"], color="#2b6cb0")
    ax.set_title("Approval Rate by Country (%)")
    ax.set_ylabel("Approval Rate (%)")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    for bar, val in zip(bars, df["approval_rate_pct"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.5,
            f"{val:.1f}%",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "approval_by_country.png", dpi=150)
    plt.close(fig)


def plot_top_declines(df: pd.DataFrame) -> None:
    df_sorted = df.sort_values("decline_count", ascending=True)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.barh(df_sorted["decline_code"], df_sorted["decline_count"], color="#c53030")
    ax.set_title("Top Decline Reasons (Count)")
    ax.set_xlabel("Declined Transactions")
    ax.grid(axis="x", linestyle="--", alpha=0.5)

    for bar, val, share in zip(
        bars, df_sorted["decline_count"], df_sorted["share_of_declines_pct"]
    ):
        ax.text(
            val + 1,
            bar.get_y() + bar.get_height() / 2,
            f"{val} ({share:.1f}%)",
            va="center",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "top_declines.png", dpi=150)
    plt.close(fig)


def print_summary(
    df_country: pd.DataFrame, df_scheme: pd.DataFrame, df_declines: pd.DataFrame
) -> None:
    worst_country = df_country.iloc[-1]
    best_country = df_country.iloc[0]
    worst_scheme = df_scheme.iloc[-1]
    top_decline = df_declines.iloc[0]

    print("=== Approval Rate by Country ===")
    print(df_country.to_string(index=False))
    print("\n=== Approval Rate by Card Scheme ===")
    print(df_scheme.to_string(index=False))
    print("\n=== Top Decline Reasons ===")
    print(df_declines.to_string(index=False))

    print("\n=== Short Takeaways ===")
    print(
        f"- Highest approval rate: {best_country['country']} ({best_country['approval_rate_pct']}%)"
    )
    print(
        f"- Lowest approval rate: {worst_country['country']} ({worst_country['approval_rate_pct']}%)"
    )
    print(
        f"- Weakest card scheme: {worst_scheme['card_scheme']} ({worst_scheme['approval_rate_pct']}%)"
    )
    print(
        f"- Main decline reason: {top_decline['decline_code']} "
        f"({top_decline['decline_count']} txns, {top_decline['share_of_declines_pct']}% of declines, "
        f"${top_decline['declined_volume_usd']} declined)"
    )


def main() -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        df_country = run_sql(conn, "approval_by_country.sql")
        df_scheme = run_sql(conn, "approval_by_scheme.sql")
        df_declines = run_sql(conn, "top_declines.sql")

    plot_approval_by_country(df_country)
    plot_top_declines(df_declines)
    print_summary(df_country, df_scheme, df_declines)


if __name__ == "__main__":
    main()
