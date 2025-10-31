#!/usr/bin/env python3
"""
Test script to verify the EXISTR function optimization
"""

import pandas as pd
import numpy as np
import sys
sys.path.insert(0, '/home/engine/project/umychart_python')

from umychart_complier_jsalgorithm import JSAlgorithm

def test_existr_with_series():
    """Test EXISTR with pandas Series"""
    
    # Create a mock error handler and symbol data
    class MockErrorHandler:
        pass
    
    class MockSymbolData:
        pass
    
    algo = JSAlgorithm(MockErrorHandler(), MockSymbolData())
    
    # Test case 1: Simple case with some truthy values
    print("Test 1: Simple case with truthy values")
    data = pd.Series([0, 1, 0, 0, 1, 0, 0, 0, 1, 0])
    result = algo.EXISTR(data, 5, 2)
    print(f"Input: {data.tolist()}")
    print(f"Result (n=5, n2=2): {result.tolist()}")
    print()
    
    # Test case 2: All zeros
    print("Test 2: All zeros")
    data = pd.Series([0, 0, 0, 0, 0, 0, 0, 0])
    result = algo.EXISTR(data, 3, 1)
    print(f"Input: {data.tolist()}")
    print(f"Result (n=3, n2=1): {result.tolist()}")
    print()
    
    # Test case 3: With NaN values
    print("Test 3: With NaN values")
    data = pd.Series([1, np.nan, 0, 1, 0, np.nan, 1])
    result = algo.EXISTR(data, 3, 1)
    print(f"Input: {data.tolist()}")
    print(f"Result (n=3, n2=1): {result.tolist()}")
    print()
    
    # Test case 4: Edge case with n2 > n
    print("Test 4: Edge case with n2 > n")
    data = pd.Series([1, 0, 1, 0, 1])
    result = algo.EXISTR(data, 2, 5)
    print(f"Input: {data.tolist()}")
    print(f"Result (n=2, n2=5): {result.tolist()}")
    print()
    
    # Test case 5: With floating point values
    print("Test 5: With floating point values")
    data = pd.Series([0.0, 1.5, 0.0, 2.3, 0.0, 0.0, 1.1])
    result = algo.EXISTR(data, 3, 1)
    print(f"Input: {data.tolist()}")
    print(f"Result (n=3, n2=1): {result.tolist()}")
    print()

def test_existr_with_list():
    """Test EXISTR with list (original implementation)"""
    
    class MockErrorHandler:
        pass
    
    class MockSymbolData:
        pass
    
    algo = JSAlgorithm(MockErrorHandler(), MockSymbolData())
    
    print("Test 6: List input (backward compatibility)")
    data = [0, 1, 0, 0, 1, 0, 0, 0, 1, 0]
    result = algo.EXISTR(data, 5, 2)
    print(f"Input: {data}")
    print(f"Result (n=5, n2=2): {result}")
    print()

if __name__ == "__main__":
    print("Testing EXISTR function optimization")
    print("=" * 60)
    print()
    
    test_existr_with_series()
    test_existr_with_list()
    
    print("=" * 60)
    print("All tests completed!")
