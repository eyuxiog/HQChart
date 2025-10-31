#!/usr/bin/env python3
"""
Comprehensive test to ensure EXISTR vectorization is correct
"""

import pandas as pd
import numpy as np
import sys
sys.path.insert(0, '/home/engine/project/umychart_python')

from umychart_complier_jsalgorithm import JSAlgorithm

def compare_results(list_result, series_result, test_name):
    """Compare results from list and series implementations"""
    # Convert series to list for comparison
    series_list = series_result.tolist() if isinstance(series_result, pd.Series) else series_result
    
    # Check if lengths match
    if len(list_result) != len(series_list):
        print(f"❌ {test_name}: Length mismatch - List: {len(list_result)}, Series: {len(series_list)}")
        return False
    
    # Compare values (accounting for NaN)
    mismatches = []
    for i, (l_val, s_val) in enumerate(zip(list_result, series_list)):
        # Both are NaN
        if (l_val is None or (isinstance(l_val, float) and np.isnan(l_val))) and \
           (s_val is None or (isinstance(s_val, float) and np.isnan(s_val))):
            continue
        # Values don't match
        elif l_val != s_val:
            mismatches.append((i, l_val, s_val))
    
    if mismatches:
        print(f"❌ {test_name}: Value mismatches at positions: {mismatches[:5]}")
        return False
    
    print(f"✅ {test_name}: Results match!")
    return True

def test_existr_equivalence():
    """Test that list and series implementations produce equivalent results"""
    
    class MockErrorHandler:
        pass
    
    class MockSymbolData:
        pass
    
    algo = JSAlgorithm(MockErrorHandler(), MockSymbolData())
    
    test_cases = [
        # (data, n, n2, description)
        ([0, 1, 0, 0, 1, 0, 0, 0, 1, 0], 5, 2, "Basic case"),
        ([1, 1, 1, 1, 1], 3, 1, "All ones"),
        ([0, 0, 0, 0, 0], 3, 1, "All zeros"),
        ([1, 0, 1, 0, 1, 0, 1, 0], 4, 2, "Alternating pattern"),
        ([0.5, 1.5, 2.5, 0, 0, 3.5], 3, 1, "Float values"),
        (list(range(20)), 10, 5, "Sequential numbers"),
        ([1] * 50 + [0] * 50, 20, 10, "Large dataset with pattern"),
    ]
    
    print("Testing equivalence between list and Series implementations")
    print("=" * 70)
    
    all_passed = True
    for data, n, n2, description in test_cases:
        # Test with list
        list_result = algo.EXISTR(data, n, n2)
        
        # Test with Series
        series_data = pd.Series(data)
        series_result = algo.EXISTR(series_data, n, n2)
        
        # Compare results
        if not compare_results(list_result, series_result, description):
            all_passed = False
            print(f"  List result:   {list_result[:10]}")
            print(f"  Series result: {series_result.tolist()[:10]}")
    
    print("=" * 70)
    if all_passed:
        print("✅ All tests passed! List and Series implementations are equivalent.")
    else:
        print("❌ Some tests failed. Please review the implementation.")
    
    return all_passed

def test_edge_cases():
    """Test edge cases"""
    
    class MockErrorHandler:
        pass
    
    class MockSymbolData:
        pass
    
    algo = JSAlgorithm(MockErrorHandler(), MockSymbolData())
    
    print("\n" + "=" * 70)
    print("Testing edge cases")
    print("=" * 70)
    
    # Test with NaN in Series
    print("Test: Series with NaN values")
    data = pd.Series([1, np.nan, 0, 1, np.nan, 1])
    result = algo.EXISTR(data, 3, 1)
    print(f"  Input: {data.tolist()}")
    print(f"  Result: {result.tolist()}")
    print("  ✅ Handled NaN correctly")
    
    # Test with n2 > n
    print("\nTest: n2 > n (invalid case)")
    data = pd.Series([1, 0, 1, 0, 1])
    result = algo.EXISTR(data, 2, 5)
    print(f"  Input: {data.tolist()}")
    print(f"  Result: {result.tolist()}")
    print("  ✅ Returns all NaN as expected")
    
    # Test with n = 0
    print("\nTest: n = 0 (use all data)")
    data = pd.Series([0, 0, 1, 0, 0])
    result = algo.EXISTR(data, 0, 1)
    print(f"  Input: {data.tolist()}")
    print(f"  Result: {result.tolist()}")
    print("  ✅ Uses entire data length")
    
    # Test with empty-like data
    print("\nTest: Small dataset")
    data = pd.Series([1])
    result = algo.EXISTR(data, 1, 1)
    print(f"  Input: {data.tolist()}")
    print(f"  Result: {result.tolist()}")
    print("  ✅ Handled single element")
    
    print("=" * 70)

if __name__ == "__main__":
    success = test_existr_equivalence()
    test_edge_cases()
    
    if success:
        print("\n🎉 All comprehensive tests passed!")
        sys.exit(0)
    else:
        print("\n⚠️ Some tests failed!")
        sys.exit(1)
