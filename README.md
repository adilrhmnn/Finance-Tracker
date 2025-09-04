# FinTracker

CLI app to record income/expenses in CSV and generate charts.

## Overview
- Stores data in `data/transactions.csv`
- Commands: `import`, `add`, `list`, `summary`, `chart`
- Outputs charts to `out/`

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
