import sqlite3

SERIES = [
    "FXUSDCAD",
    "V39079",
    "BD.CDN.2YR.DQ.YLD",
    "BD.CDN.10YR.DQ.YLD",
    "CPI",
    "CPI_YOY",
]


def build_dashboard_data(db_path):
    conn = sqlite3.connect(db_path)
    try:
        data = {}
        for series_id in SERIES:
            rows = conn.execute(
                "SELECT date, value FROM observations WHERE series_id = ? ORDER BY date",
                (series_id,),
            ).fetchall()
            data[series_id] = [{"date": d, "value": v} for d, v in rows]
        return data
    finally:
        conn.close()
