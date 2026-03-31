# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python data analysis project that provides tools for loading CSV data, performing statistical analysis, and creating visualizations. The project demonstrates best practices in Python project organization with modular code, clear separation of concerns, and extensible design.

## Setup & Dependencies

### Installation
```bash
pip install -r requirements.txt
```

### Key Dependencies
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Static data visualization
- **seaborn** - Statistical visualization

## Common Commands

### Run Main Analysis
```bash
python main.py
```

Executes the complete analysis pipeline: loads data, validates it, prints statistical reports, and generates visualizations.

### Run Interactive Analysis
```bash
python -i main.py
```

Load the modules and data, then interact in the Python REPL for custom analysis.

### View Output
Visualizations are saved to `output/` directory as PNG files.

## Architecture

### Core Modules

**src/data_loader.py** - Data input and validation
- `load_csv(filepath)` - Load CSV files with error handling
- `validate_data(df)` - Check for data quality issues (missing values, etc.)

**src/analyzer.py** - Statistical analysis functions
- `get_summary_statistics(df)` - Numeric column statistics (mean, std, min, max)
- `analyze_by_group(groupby_col, agg_col)` - Group data and aggregate
- `correlation_analysis(df)` - Correlation matrix for numeric columns
- `get_top_performers(df, value_col, n)` - Get top N rows by value
- `print_analysis_report(df)` - Generate complete analysis report with all statistics

**src/visualizer.py** - Data visualization
- `create_distribution_plots()` - Histograms for numeric columns
- `create_groupby_bar_chart()` - Bar charts for grouped categorical data
- `create_correlation_heatmap()` - Seaborn heatmap of correlations
- `create_scatter_plot()` - Scatter plots for relationship analysis

### Data Structure

The project expects CSV files with columns of mixed types:
- **Date/Time columns** - Used for temporal analysis
- **Categorical columns** (strings) - Used for grouping and aggregation
- **Numeric columns** (int, float) - Used for statistical analysis and visualization

All visualizations are saved to `output/` directory with descriptive filenames.

### Extension Pattern

To add new analysis functions:

1. Add the function to the appropriate module (`analyzer.py` or `visualizer.py`)
2. Import and call it from `main.py`
3. Follow the existing naming convention and docstring style

Example:
```python
# In analyzer.py
def new_analysis_function(df):
    """Description of what it does."""
    return result

# In main.py
from src.analyzer import new_analysis_function
result = new_analysis_function(df)
```

## Project Layout

```
.
├── main.py                 # Entry point - orchestrates the analysis pipeline
├── requirements.txt        # Pip dependencies
├── README.md              # User-facing documentation
├── .gitignore             # Git ignore patterns
├── data/                  # Input data directory
│   └── sales_data.csv     # Sample dataset (CSV format)
├── src/                   # Core analysis modules
│   ├── data_loader.py     # CSV loading and validation
│   ├── analyzer.py        # Statistical analysis functions
│   └── visualizer.py      # Plotting and visualization functions
└── output/                # Generated output directory (not in git)
    └── *.png              # Generated visualization files
```

## Data Format

The project expects CSV files with:
- Headers in the first row
- Consistent column types throughout
- No required index column (row number used as index)

Example columns: `Date, Product, Region, Sales, Quantity, Customer_Satisfaction`

## Adding New Data

To analyze different CSV files:

1. Place CSV file in the `data/` directory
2. Update `main.py` to load the new file
3. Add analysis calls for the new columns as needed

```python
df = load_csv('data/your_file.csv')
analyze_by_group(df, 'your_category_column', 'your_numeric_column')
create_groupby_bar_chart(df, 'your_category_column', 'your_numeric_column')
```

## Design Principles

- **Modularity** - Separate concerns into focused modules
- **Reusability** - Functions work with any appropriately-formatted DataFrame
- **Clarity** - Clear function names and docstrings
- **Extensibility** - Easy to add new analysis and visualization functions
