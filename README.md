# EZ Coin Laundry App

Deployment bundle for the Streamlit laundromat app.

## Files
- `app.py` — main application
- `requirements.txt` — Python dependencies

## Demo logins
- `admin` / `admin123`
- `editor` / `editor123`
- `viewer` / `viewer123`

## Deploy to Streamlit Cloud
1. Create a new GitHub repository.
2. Upload `app.py` and `requirements.txt` to the repository root.
3. In Streamlit Cloud, choose **Create app**.
4. Connect your GitHub account and select the repository.
5. Set:
   - **Branch:** `main`
   - **Main file path:** `app.py`
6. Deploy.

## Notes
- The app creates its SQLite database automatically on first run.
- Do **not** upload live data unless you want it included in the deployment.
- Timestamps use Pacific Time.
- Reopen-day logic restores edit access to the day and refreshes the daily close record on re-close instead of duplicating totals.
