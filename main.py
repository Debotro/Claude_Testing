"""
Main data analysis script - demonstrates loading, analyzing, and visualizing data.

Usage:
    python main.py
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from data_loader import load_csv, validate_data
from analyzer import print_analysis_report, get_top_performers
from visualizer import (
    create_distribution_plots,
    create_groupby_bar_chart,
    create_correlation_heatmap,
    create_scatter_plot
)


def main():
    """Run the complete data analysis pipeline."""
    print("\n📊 Starting Data Analysis Pipeline...\n")

    # Load data
    df = load_csv('data/sales_data.csv')

    # Validate data
    validate_data(df)

    # Print analysis report
    print_analysis_report(df)

    # Generate visualizations
    print("\n" + "="*60)
    print("GENERATING VISUALIZATIONS")
    print("="*60 + "\n")

    create_distribution_plots(df, ['Sales', 'Quantity', 'Customer_Satisfaction'])
    create_groupby_bar_chart(df, 'Region', 'Sales')
    create_groupby_bar_chart(df, 'Product', 'Sales')
    create_correlation_heatmap(df)
    create_scatter_plot(df, 'Sales', 'Customer_Satisfaction')

    # Top performers
    print("\n" + "="*60)
    print("TOP 5 SALES")
    print("="*60)
    print(get_top_performers(df, 'Sales', 5))

    print("\n✓ Analysis complete! Check 'output/' directory for visualizations.\n")


if __name__ == '__main__':
    main()
