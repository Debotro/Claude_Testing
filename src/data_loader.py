"""Module for loading and validating data."""

import pandas as pd
from pathlib import Path


def load_csv(filepath):
    """Load CSV file and return as DataFrame."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    df = pd.read_csv(filepath)
    print(f"✓ Loaded {len(df)} rows from {path.name}")
    return df


def validate_data(df):
    """Check for missing values and data quality issues."""
    issues = []

    if df.isnull().any().any():
        missing = df.isnull().sum()
        issues.append(f"Missing values:\n{missing[missing > 0]}")

    if len(issues) == 0:
        print("✓ Data validation passed - no missing values")
    else:
        print("⚠ Data quality issues found:")
        for issue in issues:
            print(f"  {issue}")

    return df
