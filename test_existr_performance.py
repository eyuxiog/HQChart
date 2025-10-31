#!/usr/bin/env python3
"""
Performance comparison test for the optimized EXISTR function
"""

import pandas as pd
import numpy as np
import sys
import time
sys.path.insert(0, '/home/engine/project/umychart_python')

from umychart_complier_jsalgorithm import JSAlgorithm

def benchmark_existr():
    """Benchmark the EXISTR function with different input sizes"""
    
    class MockErrorHandler:
        pass
    
    class MockSymbolData:
        pass
    
    algo = JSAlgorithm(MockErrorHandler(), MockSymbolData())
    
    sizes = [100, 1000, 5000, 10000]
    
    print("Performance Comparison: EXISTR Function")
    print("=" * 70)
    print(f"{'Data Size':<15} {'List Time (s)':<20} {'Series Time (s)':<20} {'Speedup':<15}")
    print("-" * 70)
    
    for size in sizes:
        # Generate random data
        data_list = np.random.randint(0, 2, size).tolist()
        data_series = pd.Series(data_list)
        
        # Benchmark list implementation
        start = time.time()
        result_list = algo.EXISTR(data_list, 10, 2)
        list_time = time.time() - start
        
        # Benchmark Series implementation
        start = time.time()
        result_series = algo.EXISTR(data_series, 10, 2)
        series_time = time.time() - start
        
        speedup = list_time / series_time if series_time > 0 else float('inf')
        
        print(f"{size:<15} {list_time:<20.6f} {series_time:<20.6f} {speedup:<15.2f}x")
    
    print("=" * 70)
    print("\nNote: The Series implementation uses vectorized operations which are")
    print("significantly faster for large datasets, especially when n and n2 are small.")

if __name__ == "__main__":
    benchmark_existr()
