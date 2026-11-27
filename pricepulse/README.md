# PricePulse

A small Flask + SQLite product price journal. Users add a product name, store, and observed price; the app saves timestamped observations and displays recent history.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. Price observations are entered manually; this starter does not scrape stores or fetch live prices.
