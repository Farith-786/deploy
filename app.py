import os
import streamlit as st
import pandas as pd
import mysql.connector
from mysql.connector import Error

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="Cross Market overview",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM DESIGN
# ============================================================
st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #081225 0%, #101d35 55%, #142943 100%); color: #eef4ff; }
    [data-testid="stSidebar"] { background: linear-gradient(180deg, #101b31, #172b45); border-right: 1px solid #294363; }
    [data-testid="stSidebar"] * { color: #edf4ff !important; }
    .hero {
        padding: 28px 30px; border-radius: 18px; margin-bottom: 20px;
        background: linear-gradient(110deg, #173b62, #176b78 58%, #263e72);
        border: 1px solid rgba(255,255,255,.15);
        box-shadow: 0 12px 35px rgba(0,0,0,.22);
    }
    .hero h1 { color: white; font-size: 2.25rem; margin: 0; }
    .hero p { color: #d8eaff; margin: 8px 0 0 0; font-size: 1rem; }
    .section-title { color: #8edcf0; font-size: 1.2rem; font-weight: 700; margin: 8px 0 12px; }
    div[data-testid="stMetric"] {
        background: rgba(27, 49, 77, .82); padding: 16px 18px;
        border: 1px solid #2e5275; border-radius: 14px;
    }
    div[data-testid="stMetricLabel"] { color: #a9c4df; }
    div[data-testid="stMetricValue"] { color: #ffffff; }
    .stButton > button {
        border-radius: 10px; border: 1px solid #55c5d5;
        background: linear-gradient(90deg, #167b91, #2356a0);
        color: white; font-weight: 700;
    }
    .stButton > button:hover { border-color: white; color: white; }
    hr { border-color: #294363; }
    .hint { color: #a9c4df; font-size: .88rem; }
</style>
""", unsafe_allow_html=True)

# ============================================================
# MYSQL CONNECTION
# Local default matches the connection details shared by you.
# For deployment, use Streamlit Secrets or environment variables.
# ============================================================
def get_db_config():
    """Read credentials from Streamlit Cloud Secrets or local environment variables."""
    try:
        mysql_secrets = st.secrets.get("mysql", {})
    except Exception:
        mysql_secrets = {}

    config = {
        "host": mysql_secrets.get("host", os.getenv("MYSQL_HOST", "")),
        "user": mysql_secrets.get("user", os.getenv("MYSQL_USER", "")),
        "password": mysql_secrets.get("password", os.getenv("MYSQL_PASSWORD", "")),
        "database": mysql_secrets.get("database", os.getenv("MYSQL_DATABASE", "Crypto_data")),
        "port": int(mysql_secrets.get("port", os.getenv("MYSQL_PORT", "3306"))),
        "connection_timeout": 10,
    }
    missing = [key for key in ("host", "user", "password", "database") if not config[key]]
    if missing:
        raise ValueError(
            "Database settings are missing: " + ", ".join(missing)
            + ". Add them in Streamlit Cloud: Manage app > Settings > Secrets."
        )
    return config


@st.cache_resource
def get_connection():
    return mysql.connector.connect(**get_db_config())


def read_sql(query, params=None):
    conn = get_connection()
    return pd.read_sql(query, conn, params=params)


def test_connection():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT DATABASE(), VERSION()")
        result = cursor.fetchone()
        cursor.close()
        return True, result
    except Exception as exc:
        return False, str(exc)


# ============================================================
# TEN PROJECT SQL EXPLORER QUERIES
# Based on the four tables created in your notebook:
# cryptocurrencies, crypto_prices, oil_prices, stock_prices
# ============================================================
QUERIES = {
    "01 · Top 10 cryptocurrencies by market cap": """
        SELECT market_cap_rank, name, UPPER(symbol) AS symbol,
               current_price AS price_inr, market_cap, total_volume
        FROM cryptocurrencies
        WHERE market_cap IS NOT NULL
        ORDER BY market_cap_rank ASC
        LIMIT 10
    """,
    "02 · Top 10 cryptocurrencies by 24-hour trading volume": """
        SELECT name, UPPER(symbol) AS symbol, current_price AS price_inr,
               total_volume, market_cap_rank
        FROM cryptocurrencies
        WHERE total_volume IS NOT NULL
        ORDER BY total_volume DESC
        LIMIT 10
    """,
    "03 · Top 10 highest-priced cryptocurrencies (INR)": """
        SELECT name, UPPER(symbol) AS symbol, current_price AS price_inr,
               market_cap_rank
        FROM cryptocurrencies
        WHERE current_price IS NOT NULL
        ORDER BY current_price DESC
        LIMIT 10
    """,
    "04 · Top 10 lowest-priced cryptocurrencies (INR)": """
        SELECT name, UPPER(symbol) AS symbol, current_price AS price_inr,
               market_cap_rank
        FROM cryptocurrencies
        WHERE current_price IS NOT NULL AND current_price > 0
        ORDER BY current_price ASC
        LIMIT 10
    """,
    "05 · Top 10 coins by circulating supply": """
        SELECT name, UPPER(symbol) AS symbol, circulating_supply,
               total_supply, current_price AS price_inr
        FROM cryptocurrencies
        WHERE circulating_supply IS NOT NULL
        ORDER BY circulating_supply DESC
        LIMIT 10
    """,
    "06 · Historical daily price for a selected coin": """
        SELECT cp.date, cp.coin_id, c.name, cp.price_inr
        FROM crypto_prices cp
        LEFT JOIN cryptocurrencies c ON c.id = cp.coin_id
        WHERE cp.coin_id = %s
        ORDER BY cp.date DESC
        LIMIT 365
    """,
    "07 · Monthly average crypto price (selected coin)": """
        SELECT DATE_FORMAT(date, '%Y-%m') AS month,
               ROUND(AVG(price_inr), 2) AS average_price_inr,
               MIN(price_inr) AS minimum_price_inr,
               MAX(price_inr) AS maximum_price_inr
        FROM crypto_prices
        WHERE coin_id = %s
        GROUP BY DATE_FORMAT(date, '%Y-%m')
        ORDER BY month
    """,
    "08 · Recent crude oil prices (WTI)": """
        SELECT date, price_usd
        FROM oil_prices
        ORDER BY date DESC
        LIMIT 30
    """,
    "09 · Latest stock market prices (all tickers)": """
        SELECT s.date, s.ticker, s.open, s.high, s.low, s.close, s.volume
        FROM stock_prices s
        INNER JOIN (
            SELECT ticker, MAX(date) AS latest_date
            FROM stock_prices
            GROUP BY ticker
        ) latest ON s.ticker = latest.ticker AND s.date = latest.latest_date
        ORDER BY s.ticker
    """,
    "10 · Top 10 stock trading-volume days": """
        SELECT date, ticker, `close`, volume
        FROM stock_prices
        WHERE volume IS NOT NULL
        ORDER BY volume DESC
        LIMIT 10
    """
}

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("## 🌐 MARKET HUB")
    st.caption("Cross Market Overview")
    st.markdown("---")
    page = st.radio(
        "NAVIGATION",
        ["🏠 Dashboard", "🔎 SQL Query Explorer", "🗃️ Database Tables", "ℹ️ Project Guide", "Creator Info"],
        index=0
    )
    st.markdown("---")
    st.markdown("### 🔌 MySQL Status")
    if st.button("Test MySQL connection", use_container_width=True):
        ok, info = test_connection()
        if ok:
            st.success(f"Connected · {info[0]}")
        else:
            st.error(info)
    st.caption("Database: Crypto_data")
    st.caption("Host: " + get_db_config()["host"])

# ============================================================
# HEADER
# ============================================================
st.markdown("""
<div class="hero">
  <h1>🌍 CROSS MARKET OVERVIEW</h1>
  <p>Cryptocurrency · Oil · Global Stock Markets | SQL-powered analytics dashboard</p>
</div>
""", unsafe_allow_html=True)

# Check connection
connected, connection_info = test_connection()
if connected:
    st.success(f"Connected to MySQL database: {connection_info[0]}", icon="✅")
else:
    st.error("MySQL connection failed. Check your remote database settings and credentials.")
    st.code("pip install -r requirements.txt\nstreamlit run app.py", language="bash")
    st.caption(f"Connection detail: {connection_info}")

# ============================================================
# DASHBOARD PAGE
# ============================================================
if page == "🏠 Dashboard":
    st.markdown('<div class="section-title">📊 Market Snapshot</div>', unsafe_allow_html=True)
    if connected:
        try:
            overview = read_sql("""
                SELECT
                  (SELECT COUNT(*) FROM cryptocurrencies) AS coin_count,
                  (SELECT COUNT(*) FROM crypto_prices) AS crypto_price_rows,
                  (SELECT COUNT(*) FROM oil_prices) AS oil_rows,
                  (SELECT COUNT(DISTINCT ticker) FROM stock_prices) AS stock_markets
            """)
            a, b, c, d = st.columns(4)
            a.metric("Cryptocurrencies", f"{int(overview.iloc[0]['coin_count']):,}")
            b.metric("Crypto price records", f"{int(overview.iloc[0]['crypto_price_rows']):,}")
            c.metric("Oil price records", f"{int(overview.iloc[0]['oil_rows']):,}")
            d.metric("Stock indices", f"{int(overview.iloc[0]['stock_markets']):,}")

            st.markdown("---")
            left, right = st.columns(2)
            with left:
                st.markdown("#### 🏆 Top 10 coins by market capitalisation")
                top_coins = read_sql(QUERIES["01 · Top 10 cryptocurrencies by market cap"])
                st.dataframe(top_coins, use_container_width=True, hide_index=True)
                if not top_coins.empty and "market_cap" in top_coins:
                    chart_df = top_coins.sort_values("market_cap", ascending=True)
                    st.bar_chart(chart_df.set_index("name")["market_cap"])
            with right:
                st.markdown("#### 📈 Latest stock market values")
                latest_stocks = read_sql(QUERIES["09 · Latest stock market prices (all tickers)"])
                st.dataframe(latest_stocks, use_container_width=True, hide_index=True)
                st.markdown("#### 🛢️ Latest WTI oil prices")
                oil_latest = read_sql(QUERIES["08 · Recent crude oil prices (WTI)"])
                st.dataframe(oil_latest.head(10), use_container_width=True, hide_index=True)
        except Exception as exc:
            st.error(f"Could not load dashboard data: {exc}")
    else:
        st.info("Start MySQL and make sure the four project tables have been created and populated.")

# ============================================================
# SQL QUERY EXPLORER
# ============================================================
elif page == "🔎 SQL Query Explorer":
    st.markdown('<div class="section-title">🔎 Explore your four MySQL datasets</div>', unsafe_allow_html=True)
    selected_query = st.selectbox("Choose one of the 10 analysis queries", list(QUERIES.keys()))
    query = QUERIES[selected_query]
    params = None

    if selected_query.startswith("06") or selected_query.startswith("07"):
        if connected:
            try:
                coins = read_sql("SELECT id, name, UPPER(symbol) AS symbol FROM cryptocurrencies ORDER BY name")
                if not coins.empty:
                    coin_options = {f"{r['name']} ({r['symbol']})": r["id"] for _, r in coins.iterrows()}
                    chosen_coin = st.selectbox("Select cryptocurrency", list(coin_options.keys()))
                    params = (coin_options[chosen_coin],)
                else:
                    st.warning("No cryptocurrencies found in the cryptocurrencies table.")
            except Exception as exc:
                st.error(f"Could not load coin list: {exc}")

    with st.expander("View SQL statement", expanded=False):
        st.code(query, language="sql")
    run = st.button("▶ Run selected SQL query", type="primary", disabled=not connected)
    if run:
        try:
            result = read_sql(query, params=params)
            st.success(f"Query completed · {len(result):,} rows returned")
            st.dataframe(result, use_container_width=True, hide_index=True)
            if not result.empty:
                csv = result.to_csv(index=False).encode("utf-8")
                st.download_button("⬇ Download results as CSV", csv, "market_query_results.csv", "text/csv")
                numeric_cols = result.select_dtypes(include="number").columns.tolist()
                if numeric_cols and len(result) > 1:
                    possible_x = "date" if "date" in result.columns else ("month" if "month" in result.columns else None)
                    if possible_x:
                        st.markdown("#### 📉 Result trend")
                        st.line_chart(result.set_index(possible_x)[numeric_cols])
        except Exception as exc:
            st.error(f"SQL query failed: {exc}")

# ============================================================
# TABLE OVERVIEW
# ============================================================
elif page == "🗃️ Database Tables":
    st.markdown('<div class="section-title">🗃️ Database table browser</div>', unsafe_allow_html=True)
    tables = ["cryptocurrencies", "crypto_prices", "oil_prices", "stock_prices"]
    chosen_table = st.selectbox("Select a table", tables)
    if connected:
        try:
            count_df = read_sql(f"SELECT COUNT(*) AS total_rows FROM `{chosen_table}`")
            st.metric("Total records", f"{int(count_df.iloc[0]['total_rows']):,}")
            preview = read_sql(f"SELECT * FROM `{chosen_table}` LIMIT 100")
            st.dataframe(preview, use_container_width=True, hide_index=True)
            st.caption("Showing up to the first 100 rows.")
        except Exception as exc:
            st.error(f"Unable to read table {chosen_table}: {exc}")

# ============================================================
# PROJECT GUIDE
# ============================================================
elif page == "ℹ️ Project Guide":
    st.markdown('<div class="section-title">ℹ️ About this project</div>', unsafe_allow_html=True)
    st.write("""
    This dashboard is built around the four MySQL tables in your Project-2 notebook.

    - **cryptocurrencies** — current coin details, INR price, market cap, rank and supply.
    - **crypto_prices** — historical cryptocurrency prices in INR.
    - **oil_prices** — WTI crude oil prices in USD.
    - **stock_prices** — daily stock-index OHLC and volume data for the tickers stored in your database.

    Use **SQL Query Explorer** to run the 10 prepared analysis queries and download results as CSV.
    """)
    st.warning("The notebook's historical crypto API request uses INR. The dashboard labels these values as INR.")

# ============================================================
# CREATOR INFO
# ============================================================
elif page == "Creator Info":
    st.markdown('<div class="section-title">👤 Creator Information</div>', unsafe_allow_html=True)

    profile_col, details_col = st.columns([1, 2])

    with profile_col:
        st.markdown("### Farith Ahamed")
        st.caption("Data Analytics Developer")
        st.markdown("**Email**")
        st.write("farithahamed736@gmail.com")
        st.markdown("**LinkedIn**")
        st.write("linkedin.com/in/farith")
        st.markdown("**GitHub**")
        st.write("github.com/farith")

    with details_col:
        st.markdown("### About")
        st.write("Developer of this cross-market analytics dashboard, combining cryptocurrency, crude oil, and stock-market data with SQL-backed reporting.")

        st.markdown("### Skills")
        skill_cols = st.columns(3)
        with skill_cols[0]:
            st.markdown("- Python\n- Pandas & NumPy")
        with skill_cols[1]:
            st.markdown("- SQL / MySQL\n- Streamlit")
        with skill_cols[2]:
            st.markdown("- Data Visualization\n- Matplotlib & Seaborn")

    st.markdown("---")
    st.markdown("### 🛠️ Technologies Used")

    tech_cols = st.columns(4)
    with tech_cols[0]:
        st.markdown("**Frontend**\n- Streamlit\n- HTML/CSS")
    with tech_cols[1]:
        st.markdown("**Backend**\n- Python\n- MySQL")
    with tech_cols[2]:
        st.markdown("**Data Processing**\n- Pandas\n- NumPy")
    with tech_cols[3]:
        st.markdown("**Visualization**\n- Matplotlib\n- Seaborn")

    st.markdown("---")
    st.markdown("### 📝 Project Details")
    project_details = pd.DataFrame({
        "Item": ["Database", "Core tables", "Record count", "Last updated"],
        "Details": [
            "MySQL (Crypto_data)",
            "cryptocurrencies, crypto_prices, oil_prices, stock_prices",
            "Dynamic",
            "2026"
        ]
    })
    st.dataframe(project_details, use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("<p class='hint'>Built with Streamlit + MySQL + Pandas · Cross Market Intelligence Project</p>", unsafe_allow_html=True)
