"""Module for statistical analysis of data."""

import pandas as pd
import numpy as np


def get_summary_statistics(df):
    """Calculate summary statistics for numeric columns."""
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    summary = df[numeric_cols].describe()
    return summary


def analyze_by_group(df, groupby_col, agg_col):
    """Group data and aggregate by specified columns."""
    grouped = df.groupby(groupby_col)[agg_col].agg(['sum', 'mean', 'count'])
    return grouped


def correlation_analysis(df):
    """Calculate correlation matrix for numeric columns."""
    numeric_df = df.select_dtypes(include=[np.number])
    correlation = numeric_df.corr()
    return correlation


def get_top_performers(df, value_col, n=5):
    """Get top N rows by value column."""
    return df.nlargest(n, value_col)


def get_bottom_performers(df, value_col, n=5):
    """Get bottom N rows by value column."""
    return df.nsmallest(n, value_col)


def print_analysis_report(df):
    """Print a comprehensive analysis report."""
    print("\n" + "="*60)
    print("DATA ANALYSIS REPORT")
    print("="*60)

    print(f"\nDataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"\nColumns: {', '.join(df.columns)}")

    print("\n" + "-"*60)
    print("SUMMARY STATISTICS")
    print("-"*60)
    print(get_summary_statistics(df))

    if 'Sales' in df.columns and 'Region' in df.columns:
        print("\n" + "-"*60)
        print("SALES BY REGION")
        print("-"*60)
        print(analyze_by_group(df, 'Region', 'Sales'))

    if 'Sales' in df.columns and 'Product' in df.columns:
        print("\n" + "-"*60)
        print("SALES BY PRODUCT")
        print("-"*60)
        print(analyze_by_group(df, 'Product', 'Sales'))

    print("\n" + "-"*60)
    print("CORRELATION MATRIX")
    print("-"*60)
    print(correlation_analysis(df))

    print("\n" + "="*60)
