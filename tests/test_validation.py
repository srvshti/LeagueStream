import pandas as pd

from dags.validation import validate_positions


def valid_frame():
    return pd.DataFrame(
        [
            {
                "ID_TEAM": "abc123",
                "EQUIPO": "Arsenal",
                "J": 38,
                "G": 26,
                "E": 8,
                "P": 4,
                "GF": 91,
                "GC": 29,
                "DIF": 62,
                "PTS": 86,
                "LIGA": "INGLATERRA",
                "CREATED_AT": "2026-06-09",
            }
        ]
    )


def test_validate_positions_accepts_valid_data():
    assert validate_positions(valid_frame()) == []


def test_validate_positions_rejects_missing_required_column():
    df = valid_frame().drop(columns=["PTS"])

    errors = validate_positions(df)

    assert "Missing required columns: PTS" in errors


def test_validate_positions_rejects_duplicate_team_in_league():
    df = pd.concat([valid_frame(), valid_frame()], ignore_index=True)

    errors = validate_positions(df)

    assert "Duplicate team rows found: 1" in errors
