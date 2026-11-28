
# Canada Macro Dashboard

Live dashboard: https://macrodatasel26.z9.web.core.windows.net/

A small data pipeline and dashboard for Canadian macro data. It pulls daily exchange and interest rates from the Bank of Canada, monthly CPI from Statistics Canada, computes year over year inflation, and shows the results on a public page.

## What it does

- A timer triggered Azure Function runs every day at 06:00 UTC, fetches the latest data, and saves it to a SQLite database.
- The database is stored in Azure Blob Storage between runs.
- A public HTTP endpoint (`/api/macro`) returns the data as JSON.
- A static page draws four charts from that endpoint.

## Data

- USD/CAD exchange rate (`FXUSDCAD`)
- Overnight rate (`V39079`)
- 2 year and 10 year government bond yields
- CPI, with year over year change calculated in the pipeline

## Architecture

Bank of Canada and Statistics Canada APIs → timer function (Azure Functions, Python) → SQLite database in Blob Storage → HTTP function (`/api/macro`) → static page (Chart.js) on Azure Storage static website hosting.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_pipeline.py   
python -m pytest         
```