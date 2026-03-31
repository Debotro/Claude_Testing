"""Module for data visualization."""

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def create_distribution_plots(df, numeric_cols=None, output_dir='output'):
    """Create distribution plots for numeric columns."""
    if numeric_cols is None:
        numeric_cols = df.select_dtypes(include='number').columns[:3]

    fig, axes = plt.subplots(1, len(numeric_cols), figsize=(15, 4))
    if len(numeric_cols) == 1:
        axes = [axes]

    for idx, col in enumerate(numeric_cols):
        axes[idx].hist(df[col], bins=10, color='steelblue', edgecolor='black')
        axes[idx].set_title(f'Distribution of {col}')
        axes[idx].set_xlabel(col)
        axes[idx].set_ylabel('Frequency')

    plt.tight_layout()
    filepath = Path(output_dir) / 'distribution_plots.png'
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"✓ Saved distribution plots to {filepath}")
    plt.close()


def create_groupby_bar_chart(df, groupby_col, value_col, output_dir='output'):
    """Create bar chart for grouped data."""
    grouped = df.groupby(groupby_col)[value_col].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(10, 6))
    grouped.plot(kind='bar', ax=ax, color='steelblue')
    ax.set_title(f'{value_col} by {groupby_col}')
    ax.set_xlabel(groupby_col)
    ax.set_ylabel(value_col)
    plt.xticks(rotation=45)
    plt.tight_layout()

    filepath = Path(output_dir) / f'{value_col}_by_{groupby_col}.png'
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"✓ Saved bar chart to {filepath}")
    plt.close()


def create_correlation_heatmap(df, output_dir='output'):
    """Create correlation heatmap for numeric columns."""
    numeric_df = df.select_dtypes(include='number')
    correlation = numeric_df.corr()

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
    ax.set_title('Correlation Matrix')
    plt.tight_layout()

    filepath = Path(output_dir) / 'correlation_heatmap.png'
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"✓ Saved correlation heatmap to {filepath}")
    plt.close()


def create_scatter_plot(df, x_col, y_col, output_dir='output'):
    """Create scatter plot for two numeric columns."""
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df[x_col], df[y_col], alpha=0.6, s=100)
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.set_title(f'{y_col} vs {x_col}')
    plt.tight_layout()

    filepath = Path(output_dir) / f'{y_col}_vs_{x_col}.png'
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"✓ Saved scatter plot to {filepath}")
    plt.close()
