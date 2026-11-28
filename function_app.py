import json
import logging
import os

os.environ.setdefault("MACRO_DB_PATH", "/tmp/macro.db")

import azure.functions as func

from dashboard_data import build_dashboard_data
from run_pipeline import run
from storage import download_db, upload_db

app = func.FunctionApp()


@app.timer_trigger(
    schedule="0 0 6 * * *",
    arg_name="timer",
    run_on_startup=False,
    use_monitor=False,
)
def daily_macro_refresh(timer: func.TimerRequest) -> None:
    db_path = os.environ["MACRO_DB_PATH"]
    logging.info("Downloading database")
    download_db(db_path)
    run()
    upload_db(db_path)
    logging.info("Macro data refresh finished")


@app.route(route="macro", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def macro_data(req: func.HttpRequest) -> func.HttpResponse:
    db_path = os.environ["MACRO_DB_PATH"]
    download_db(db_path)
    data = build_dashboard_data(db_path)
    return func.HttpResponse(json.dumps(data), mimetype="application/json")
