"""
Chart Generator Module - Sales Data Visualization Tool

This module provides functionality for generating statistical charts
and analyzing sales data from CSV files.

WARNING: This code requires modern library versions:
- matplotlib >= 3.7.0 (for stairs() method)
- numpy >= 1.24.0 (for percentile method parameter)
- pandas >= 1.5.0 (for proper datetime resampling)
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict, Any, List
import os


class ChartGenerator:
    """
    Generates various types of charts for data visualization.
    
    This class creates statistical visualizations including histograms,
    scatter plots, and line charts using matplotlib.
    """
    
    def __init__(self):
        """Initialize the chart generator with an empty figure list."""
        self.figures = []
        plt.style.use('default')
    
    def generate_histogram(self, data: np.ndarray, bins: int = 30, title: str = "Distribution") -> plt.Figure:
        """
        Generate a histogram using the modern stairs method.
        
        REQUIRES: matplotlib >= 3.7.0
        The stairs() method was introduced in matplotlib 3.7.0.
        Will fail with AttributeError on older versions.
        
        Args:
            data: Numerical data array to visualize
            bins: Number of histogram bins
            title: Chart title
            
        Returns:
            matplotlib Figure object
            
        Raises:
            AttributeError: If matplotlib < 3.7.0 (stairs method missing)
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Calculate histogram data
        counts, edges = np.histogram(data, bins=bins)
        
        # Use stairs method - REQUIRES matplotlib >= 3.7.0
        # This will FAIL on matplotlib 3.5.0 with:
        # AttributeError: 'Axes' object has no attribute 'stairs'
        ax.stairs(counts, edges, fill=True, alpha=0.7, color='steelblue', label='Frequency')
        
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('Value', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        self.figures.append(fig)
        return fig
    
    def generate_scatter_with_regression(self, x_data: np.ndarray, y_data: np.ndarray, 
                                        title: str = "Scatter with Regression") -> plt.Figure:
        """
        Generate scatter plot with polynomial regression line.
        
        Args:
            x_data: X-axis data points
            y_data: Y-axis data points
            title: Chart title
            
        Returns:
            matplotlib Figure object
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Scatter plot
        ax.scatter(x_data, y_data, alpha=0.6, s=50, color='navy', label='Data Points')
        
        # Polynomial regression using numpy
        coefficients = np.polynomial.polynomial.polyfit(x_data, y_data, 1)
        polynomial = np.polynomial.Polynomial(coefficients)
        x_fit = np.linspace(min(x_data), max(x_data), 100)
        y_fit = polynomial(x_fit)
        
        ax.plot(x_fit, y_fit, 'r-', linewidth=2, label='Regression Line')
        ax.legend()
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('X Values', fontsize=12)
        ax.set_ylabel('Y Values', fontsize=12)
        ax.grid(True, alpha=0.3)
        
        self.figures.append(fig)
        return fig
    
    def save_all_charts(self, output_dir: str = 'output') -> int:
        """
        Save all generated charts to files.
        
        Args:
            output_dir: Directory to save charts
            
        Returns:
            Number of charts saved
        """
        os.makedirs(output_dir, exist_ok=True)
        
        for i, fig in enumerate(self.figures):
            filename = f"{output_dir}/chart_{i}.png"
            fig.savefig(filename, dpi=300, bbox_inches='tight')
            plt.close(fig)
        
        saved_count = len(self.figures)
        self.figures = []  # Clear after saving
        return saved_count


def calculate_percentiles(data: np.ndarray) -> Dict[str, float]:
    """
    Calculate statistical percentiles using linear interpolation method.
    
    REQUIRES: numpy >= 1.24.0
    The 'method' parameter was added in numpy 1.24.0.
    Will fail with TypeError on older versions.
    
    Args:
        data: Numerical data array
        
    Returns:
        Dictionary containing p25, p50, p75 percentiles
        
    Raises:
        TypeError: If numpy < 1.24.0 (method parameter not supported)
    """
    data_array = np.array(data)
    
    # Use method='linear' for more accurate interpolation
    # REQUIRES numpy >= 1.24.0
    # This will FAIL on numpy 1.21.0 with:
    # TypeError: percentile() got an unexpected keyword argument 'method'
    percentiles = {
        'p25': float(np.percentile(data_array, 25, method='linear')),
        'p50': float(np.percentile(data_array, 50, method='linear')),
        'p75': float(np.percentile(data_array, 75, method='linear')),
        'mean': float(np.mean(data_array)),
        'std': float(np.std(data_array))
    }
    
    return percentiles


def analyze_time_series(df: pd.DataFrame, date_column: str = 'date', 
                        value_column: str = 'value') -> pd.DataFrame:
    """
    Analyze time series data with daily resampling.
    
    REQUIRES: pandas >= 1.5.0
    Modern datetime operations and resampling require pandas 1.5.0+.
    May fail or produce incorrect results on older versions.
    
    Args:
        df: DataFrame containing time series data
        date_column: Name of the date column
        value_column: Name of the value column
        
    Returns:
        Resampled DataFrame with daily aggregations
        
    Raises:
        Various errors if pandas < 1.5.0 (datetime handling issues)
    """
    # Ensure date column is datetime
    df = df.copy()
    df[date_column] = pd.to_datetime(df[date_column])
    
    # Set date as index for resampling
    df_indexed = df.set_index(date_column)
    
    # Resample to daily frequency and calculate mean
    # REQUIRES pandas >= 1.5.0 for proper datetime handling
    # May fail or give incorrect results on pandas 1.3.0
    resampled = df_indexed[value_column].resample('D').agg(['mean', 'sum', 'count'])
    
    return resampled


def load_sales_data(filepath: str) -> pd.DataFrame:
    """
    Load sales data from CSV file.
    
    Args:
        filepath: Path to CSV file
        
    Returns:
        DataFrame containing sales data
    """
    return pd.read_csv(filepath)


if __name__ == "__main__":
    # Example usage
    print("Sales Data Visualization Tool")
    print("=" * 50)
    
    # Check if sample data exists
    data_path = os.path.join('data', 'sample_sales.csv')
    if os.path.exists(data_path):
        # Load and analyze data
        df = load_sales_data(data_path)
        print(f"Loaded {len(df)} sales records")
        
        # Generate visualizations
        generator = ChartGenerator()
        
        # Create histogram of revenue
        generator.generate_histogram(df['revenue'].values, bins=20, title="Revenue Distribution")
        
        # Calculate percentiles
        stats = calculate_percentiles(df['revenue'].values)
        print("\nRevenue Statistics:")
        for key, value in stats.items():
            print(f"  {key}: {value:.2f}")
        
        # Time series analysis
        ts_analysis = analyze_time_series(df, 'date', 'revenue')
        print(f"\nTime series analysis complete: {len(ts_analysis)} daily records")
        
        # Save charts
        saved = generator.save_all_charts('output')
        print(f"\nSaved {saved} charts to 'output/' directory")
    else:
        print(f"Sample data not found at: {data_path}")
        print("Please ensure data/sample_sales.csv exists")
