# Cross Market Overview — Streamlit

## Files
- `app.py` — Streamlit dashboard.
- `requirements.txt` — packages installed by Streamlit Community Cloud.
- `.streamlit/secrets.toml.example` — example database settings (not real credentials).

## Run locally
1. Create and activate a Python virtual environment.
2. Install packages: `pip install -r requirements.txt`
3. Create `.streamlit/secrets.toml` using the example file and enter your database connection details.
4. Run: `streamlit run app.py`

## Deploy to Streamlit Community Cloud
1. Push this folder's files to a GitHub repository.
2. In Streamlit Community Cloud, choose **New app** and select the repository, branch, and `app.py`.
3. Open **Manage app → Settings → Secrets**.
4. Paste the TOML structure from `.streamlit/secrets.toml.example`, replacing placeholders with your remote MySQL host, username, password, database, and port.
5. Save and reboot the app.

## Important database note
`localhost` means the Streamlit Cloud server when deployed, not your Windows computer. A MySQL database running only on your computer cannot be reached by the deployed app. Use a managed/hosted MySQL database and ensure its network/firewall settings allow connections from Streamlit Community Cloud. Create/import the four project tables there:
`cryptocurrencies`, `crypto_prices`, `oil_prices`, and `stock_prices`.

Never commit your actual `.streamlit/secrets.toml`, `.env`, or database password to GitHub. The `.gitignore` excludes these files.
