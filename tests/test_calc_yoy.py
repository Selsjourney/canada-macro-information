from fetch_data import calc_yoy


def test_yoy_matches_hand_calculation():
    # 12 months at 100, then month 13 at 110 -> 10% year-over-year.
    rows = [(f"2024-{m:02d}", 100.0) for m in range(1, 13)]
    rows.append(("2025-01", 110.0))

    result = calc_yoy(rows)

    assert result == [("2025-01", 10.0)]


def test_first_twelve_months_are_skipped():
    rows = [(f"2024-{m:02d}", 100.0) for m in range(1, 13)]

    assert calc_yoy(rows) == []


def test_unsorted_input_gives_same_result():
    rows = [(f"2024-{m:02d}", float(100 + m)) for m in range(1, 14)]
    shuffled = list(reversed(rows))

    assert calc_yoy(shuffled) == calc_yoy(rows)


def test_rounds_to_one_decimal():
    rows = [(f"2024-{m:02d}", 100.0) for m in range(1, 13)]
    rows.append(("2025-01", 102.345))  # 2.345% rounds to 2.3

    assert calc_yoy(rows) == [("2025-01", 2.3)]
