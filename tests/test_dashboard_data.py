import sqlite3

from dashboard_data import SERIES, build_dashboard_data


def make_db(path):
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE observations (series_id TEXT, date TEXT, value REAL, PRIMARY KEY (series_id, date))"
    )
    conn.executemany(
        "INSERT INTO observations VALUES (?, ?, ?)",
        [
            ("FXUSDCAD", "2026-11-26", 1.38),
            ("FXUSDCAD", "2026-11-27", 1.39),
            ("CPI_YOY", "2026-09", 2.4),
        ],
    )
    conn.commit()
    conn.close()


def test_returns_every_series_key(tmp_path):
    db = tmp_path / "macro.db"
    make_db(db)

    data = build_dashboard_data(str(db))

    assert set(data) == set(SERIES)


def test_points_are_sorted_by_date_and_shaped(tmp_path):
    db = tmp_path / "macro.db"
    make_db(db)

    data = build_dashboard_data(str(db))

    assert data["FXUSDCAD"] == [
        {"date": "2026-11-26", "value": 1.38},
        {"date": "2026-11-27", "value": 1.39},
    ]


def test_missing_series_is_empty_list(tmp_path):
    db = tmp_path / "macro.db"
    make_db(db)

    data = build_dashboard_data(str(db))

    assert data["V39079"] == []
