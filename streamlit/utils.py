import pandas as pd


def run_query(query, engine):
    raw_conn = engine.raw_connection()
    try:
        return pd.read_sql(query, con=raw_conn)
    finally:
        raw_conn.close()


def format_currency(value):
    if value >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"
    if value >= 1_000:
        return f"${value / 1_000:.1f}K"
    return f"${value:.2f}"