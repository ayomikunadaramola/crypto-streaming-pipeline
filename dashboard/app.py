import pandas as pd
import psycopg2
import streamlit as st

st.set_page_config(page_title="Crypto Streaming Dashboard", layout="wide")

st.title("🚀 Real-Time Crypto Streaming Dashboard")

connection = psycopg2.connect(
    host="crypto_postgres",
    database="crypto_db",
    user="crypto_user",
    password="crypto_pass",
    port=5432
)

query = """
SELECT *
FROM crypto_prices
ORDER BY processed_at DESC
LIMIT 50;
"""

df = pd.read_sql(query, connection)

st.dataframe(df, use_container_width=True)

st.subheader("Latest Prices")

latest_prices = df.groupby("symbol").first().reset_index()

st.bar_chart(
    latest_prices.set_index("symbol")["price_usd"]
)

st.subheader("24h Price Change")

st.line_chart(
    latest_prices.set_index("symbol")["price_change_24h"]
)