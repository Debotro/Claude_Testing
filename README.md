# Data Analysis Project

A Python project for CSV data analysis, statistical analysis, and visualization using pandas, numpy, and matplotlib.

## Features

- **Data Loading & Validation** - Load CSV files and check data quality
- **Statistical Analysis** - Summary statistics, grouping, correlation analysis
- **Data Visualization** - Distribution plots, bar charts, heatmaps, scatter plots
- **Extensible Design** - Easy to add new analysis and visualization modules

## Project Structure

```
.
├── main.py                 # Main analysis pipeline
├── requirements.txt        # Python dependencies
├── data/                   # Data directory
│   └── sales_data.csv      # Sample dataset
├── src/                    # Source code modules
│   ├── data_loader.py      # Data loading utilities
│   ├── analyzer.py         # Statistical analysis
│   └── visualizer.py       # Visualization functions
└── output/                 # Generated plots and outputs
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the analysis:
```bash
python main.py
```

## Usage

### Basic Analysis
```python
from src.data_loader import load_csv, validate_data
from src.analyzer import print_analysis_report

df = load_csv('data/sales_data.csv')
validate_data(df)
print_analysis_report(df)
```

### Custom Analysis
```python
from src.analyzer import analyze_by_group

# Analyze sales by region
sales_by_region = analyze_by_group(df, 'Region', 'Sales')
print(sales_by_region)
```

### Create Visualizations
```python
from src.visualizer import create_groupby_bar_chart

create_groupby_bar_chart(df, 'Product', 'Sales')
```

## Sample Data

The `data/sales_data.csv` file contains sample sales data with the following columns:
- **Date** - Transaction date
- **Product** - Product name
- **Region** - Geographic region
- **Sales** - Sales amount
- **Quantity** - Units sold
- **Customer_Satisfaction** - Satisfaction rating (1-5)

## Output

Analysis outputs are saved to the `output/` directory:
- `distribution_plots.png` - Distribution of numeric columns
- `Sales_by_Region.png` - Bar chart of sales by region
- `Sales_by_Product.png` - Bar chart of sales by product
- `correlation_heatmap.png` - Correlation matrix visualization
- `Customer_Satisfaction_vs_Sales.png` - Scatter plot

## Dependencies

- **pandas** (2.2.0) - Data manipulation and analysis
- **numpy** (1.24.3) - Numerical computing
- **matplotlib** (3.7.1) - Data visualization
- **seaborn** (0.12.2) - Statistical data visualization

## License

MIT License
