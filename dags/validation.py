from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "ID_TEAM",
    "EQUIPO",
    "J",
    "G",
    "E",
    "P",
    "GF",
    "GC",
    "DIF",
    "PTS",
    "LIGA",
    "CREATED_AT",
}
NUMERIC_COLUMNS = ["J", "G", "E", "P", "GF", "GC", "DIF", "PTS"]


def validate_positions(df: pd.DataFrame) -> list[str]:
    errors: list[str] = []
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        errors.append(f"Missing required columns: {', '.join(sorted(missing))}")
        return errors

    null_counts = df[list(REQUIRED_COLUMNS)].isna().sum()
    null_columns = [f"{column}={count}" for column, count in null_counts.items() if count > 0]
    if null_columns:
        errors.append(f"Null values found: {', '.join(null_columns)}")

    duplicate_count = df.duplicated(subset=["LIGA", "EQUIPO"]).sum()
    if duplicate_count:
        errors.append(f"Duplicate team rows found: {duplicate_count}")

    for column in NUMERIC_COLUMNS:
        values = pd.to_numeric(df[column], errors="coerce")
        if values.isna().any():
            errors.append(f"Non-numeric values found in {column}")
        if (values < 0).any():
            errors.append(f"Negative values found in {column}")

    if (pd.to_numeric(df["PTS"], errors="coerce") > 120).any():
        errors.append("PTS contains values above expected season range")

    return errors


def validate_csv(path: str) -> None:
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Expected data file does not exist: {csv_path}")

    errors = validate_positions(pd.read_csv(csv_path))
    if errors:
        raise ValueError("Football positions validation failed: " + "; ".join(errors))
