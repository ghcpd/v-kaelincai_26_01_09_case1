"""
Test Suite for Chart Generator Module

This test suite verifies the functionality of the chart generator.

IMPORTANT: These tests are designed to FAIL with outdated dependencies
and PASS with upgraded versions:
- matplotlib >= 3.7.0
- numpy >= 1.24.0  
- pandas >= 1.5.0
"""

import pytest
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for testing
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.chart_generator import (
    ChartGenerator,
    calculate_percentiles,
    analyze_time_series
)


class TestHistogramGeneration:
    """
    Test histogram generation using stairs method.
    
    WILL FAIL on matplotlib < 3.7.0 with AttributeError.
    """
    
    def test_histogram_uses_stairs_method(self):
        """
        Test that histogram correctly uses the stairs method.
        
        This test REQUIRES matplotlib >= 3.7.0.
        
        EXPECTED FAILURE on matplotlib 3.5.0:
        AttributeError: 'Axes' object has no attribute 'stairs'
        """
        # Arrange
        generator = ChartGenerator()
        test_data = np.random.normal(100, 15, 1000)
        
        # Act
        fig = generator.generate_histogram(test_data, bins=30, title="Test Histogram")
        
        # Assert
        assert fig is not None, "Figure should be created"
        assert len(fig.axes) == 1, "Figure should have one axes"
        
        ax = fig.axes[0]
        assert ax.get_title() == "Test Histogram", "Title should match"
        assert ax.get_xlabel() == "Value", "X-label should be 'Value'"
        assert ax.get_ylabel() == "Frequency", "Y-label should be 'Frequency'"
        
        # Verify that the plot has content (stairs were drawn)
        assert len(ax.collections) > 0 or len(ax.patches) > 0 or len(ax.lines) > 0, \
            "Plot should contain visual elements from stairs method"
        
        plt.close(fig)
    
    def test_histogram_with_different_bins(self):
        """Test histogram generation with various bin counts."""
        generator = ChartGenerator()
        data = np.random.exponential(scale=50, size=500)
        
        # Test with different bin sizes
        for bins in [10, 20, 50]:
            fig = generator.generate_histogram(data, bins=bins)
            assert fig is not None
            plt.close(fig)
    
    def test_histogram_saves_to_figure_list(self):
        """Test that generated histograms are saved to the figure list."""
        generator = ChartGenerator()
        data = np.random.uniform(0, 100, 200)
        
        initial_count = len(generator.figures)
        generator.generate_histogram(data)
        
        assert len(generator.figures) == initial_count + 1, \
            "Figure list should increase by 1"
        
        # Clean up
        for fig in generator.figures:
            plt.close(fig)


class TestPercentileCalculations:
    """
    Test percentile calculations with method parameter.
    
    WILL FAIL on numpy < 1.24.0 with TypeError.
    """
    
    def test_percentile_calculation_with_method(self):
        """
        Test percentile calculation using the method parameter.
        
        This test REQUIRES numpy >= 1.24.0.
        
        EXPECTED FAILURE on numpy 1.21.0:
        TypeError: percentile() got an unexpected keyword argument 'method'
        """
        # Arrange
        test_data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 
                             11, 12, 13, 14, 15, 16, 17, 18, 19, 20])
        
        # Act
        result = calculate_percentiles(test_data)
        
        # Assert
        assert 'p25' in result, "Result should contain p25"
        assert 'p50' in result, "Result should contain p50"
        assert 'p75' in result, "Result should contain p75"
        assert 'mean' in result, "Result should contain mean"
        assert 'std' in result, "Result should contain std"
        
        # Verify percentile ordering
        assert result['p25'] < result['p50'], "p25 should be less than p50"
        assert result['p50'] < result['p75'], "p50 should be less than p75"
        
        # Verify approximate values for known dataset
        assert 4.0 <= result['p25'] <= 6.0, "p25 should be around 5.25"
        assert 9.0 <= result['p50'] <= 11.0, "p50 should be around 10.5"
        assert 14.0 <= result['p75'] <= 16.0, "p75 should be around 15.75"
    
    def test_percentile_with_real_sales_data(self):
        """Test percentile calculation with realistic sales revenue data."""
        # Simulate sales revenue data
        revenue_data = np.random.lognormal(mean=4.5, sigma=0.8, size=1000)
        
        result = calculate_percentiles(revenue_data)
        
        # All percentiles should be positive
        assert result['p25'] > 0
        assert result['p50'] > 0
        assert result['p75'] > 0
        
        # Mean should be between p25 and p75 for roughly symmetric data
        # (though lognormal skews right, mean is still calculated)
        assert result['mean'] > 0
        assert result['std'] > 0
    
    def test_percentile_edge_cases(self):
        """Test percentile calculation with edge case data."""
        # Single value repeated
        uniform_data = np.array([5.0] * 100)
        result = calculate_percentiles(uniform_data)
        
        assert result['p25'] == 5.0
        assert result['p50'] == 5.0
        assert result['p75'] == 5.0
        assert result['std'] == 0.0


class TestTimeSeriesAnalysis:
    """
    Test time series resampling functionality.
    
    WILL FAIL or produce incorrect results on pandas < 1.5.0.
    """
    
    def test_time_series_resampling(self):
        """
        Test time series resampling with daily aggregation.
        
        This test REQUIRES pandas >= 1.5.0.
        
        EXPECTED FAILURE on pandas 1.3.0:
        Various datetime/resampling errors or incorrect results
        """
        # Arrange - Create hourly data spanning multiple days
        start_date = datetime(2024, 1, 1)
        dates = [start_date + timedelta(hours=i) for i in range(72)]  # 3 days of hourly data
        values = np.random.uniform(100, 500, len(dates))
        
        df = pd.DataFrame({
            'date': dates,
            'value': values
        })
        
        # Act
        result = analyze_time_series(df, 'date', 'value')
        
        # Assert
        assert result is not None, "Result should not be None"
        assert len(result) == 3, "Should have 3 days of data"
        
        # Check that result has expected columns
        assert 'mean' in result.columns, "Result should have 'mean' column"
        assert 'sum' in result.columns, "Result should have 'sum' column"
        assert 'count' in result.columns, "Result should have 'count' column"
        
        # Each day should have 24 hourly records
        assert all(result['count'] == 24), "Each day should have 24 hourly records"
        
        # Mean values should be positive
        assert all(result['mean'] > 0), "All mean values should be positive"
    
    def test_time_series_with_missing_dates(self):
        """Test time series handling with gaps in dates."""
        # Create data with gaps
        dates = [
            datetime(2024, 1, 1),
            datetime(2024, 1, 2),
            datetime(2024, 1, 5),  # Gap: days 3-4 missing
            datetime(2024, 1, 6),
        ]
        values = [100, 150, 200, 250]
        
        df = pd.DataFrame({'date': dates, 'value': values})
        
        result = analyze_time_series(df, 'date', 'value')
        
        # Should create entries for all days including gaps (with NaN or 0 count)
        assert len(result) >= 4, "Should fill in missing dates"
    
    def test_time_series_aggregations(self):
        """Test that time series aggregations calculate correctly."""
        # Create controlled data
        dates = pd.date_range('2024-01-01', periods=48, freq='H')  # 2 days
        values = np.array([10.0] * 24 + [20.0] * 24)  # Day 1: 10, Day 2: 20
        
        df = pd.DataFrame({'date': dates, 'value': values})
        
        result = analyze_time_series(df, 'date', 'value')
        
        # Check aggregations
        assert len(result) == 2, "Should have 2 days"
        assert result.iloc[0]['mean'] == 10.0, "Day 1 mean should be 10"
        assert result.iloc[1]['mean'] == 20.0, "Day 2 mean should be 20"
        assert result.iloc[0]['sum'] == 240.0, "Day 1 sum should be 240 (10*24)"
        assert result.iloc[1]['sum'] == 480.0, "Day 2 sum should be 480 (20*24)"


class TestChartGeneratorIntegration:
    """Integration tests for the complete ChartGenerator class."""
    
    def test_multiple_chart_generation(self):
        """Test generating multiple charts in sequence."""
        generator = ChartGenerator()
        
        # Generate multiple charts
        data1 = np.random.normal(50, 10, 500)
        data2 = np.random.normal(100, 20, 500)
        
        fig1 = generator.generate_histogram(data1, bins=20)
        fig2 = generator.generate_histogram(data2, bins=25)
        
        assert len(generator.figures) == 2, "Should have 2 figures"
        
        # Clean up
        for fig in [fig1, fig2]:
            plt.close(fig)
    
    def test_scatter_plot_generation(self):
        """Test scatter plot with regression generation."""
        generator = ChartGenerator()
        
        # Create linear relationship data
        x = np.linspace(0, 10, 50)
        y = 2 * x + 5 + np.random.normal(0, 1, 50)
        
        fig = generator.generate_scatter_with_regression(x, y, "Sales vs Units")
        
        assert fig is not None
        assert len(fig.axes) == 1
        
        plt.close(fig)


# Pytest configuration
def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "requires_new_deps: mark test as requiring upgraded dependencies"
    )


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
