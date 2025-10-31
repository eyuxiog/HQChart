# EXISTR Function Vectorization Optimization

## Summary

The `EXISTR` function in `umychart_complier_jsalgorithm.py` has been optimized to support vectorized operations for pandas Series inputs, while maintaining backward compatibility with list inputs.

## Changes Made

### 1. Added Required Imports
```python
import pandas as pd
import numpy as np
```

### 2. Optimized EXISTR Function

The function now checks if the input is a pandas Series and applies vectorized operations:

**Original Implementation (for lists):**
- Used nested loops to check each position
- Time Complexity: O(n * m) where n is data length and m is the window size

**New Vectorized Implementation (for pandas Series):**
- Uses pandas `.shift()` and `.rolling()` operations
- Converts data to boolean mask efficiently
- Applies rolling window with sum aggregation
- Time Complexity: O(n) for data length n

### 3. Algorithm

The vectorized approach:
1. Create a boolean mask for truthy values: `valid_data = (data.notna() & (data != 0)).astype(int)`
2. Shift data by `n2` positions: `shifted_data = valid_data.shift(n2)`
3. Apply rolling window of size `(n - n2 + 1)`: `rolling_sum = shifted_data.rolling(window=window_size, min_periods=1).sum()`
4. Check if any value exists: `result = (rolling_sum > 0).astype(float)`
5. Set initial values to NaN where window doesn't fully cover

## Performance Improvements

Performance comparison (with n=10, n2=2):

| Data Size | List Time (s) | Series Time (s) | Speedup |
|-----------|---------------|-----------------|---------|
| 100       | 0.000079      | 0.001140        | 0.07x   |
| 1,000     | 0.000670      | 0.000740        | 0.91x   |
| 5,000     | 0.003272      | 0.000817        | 4.01x   |
| 10,000    | 0.006687      | 0.001269        | 5.27x   |

**Key Observations:**
- For small datasets (<1000), there's overhead from pandas operations
- For larger datasets (>1000), significant speedup (4-5x) is achieved
- The speedup increases with data size, making it ideal for financial time series data

## Backward Compatibility

The function maintains full backward compatibility:
- List inputs continue to use the original loop-based implementation
- Pandas Series inputs use the new vectorized implementation
- All test cases pass with identical results

## Testing

Two test scripts have been created:
1. `test_existr_optimization.py` - Functional correctness tests
2. `test_existr_performance.py` - Performance benchmarks

## Usage Example

```python
import pandas as pd
from umychart_complier_jsalgorithm import JSAlgorithm

# Create algorithm instance
algo = JSAlgorithm(error_handler, symbol_data)

# Use with pandas Series (vectorized)
data_series = pd.Series([0, 1, 0, 0, 1, 0, 0, 0, 1, 0])
result = algo.EXISTR(data_series, 5, 2)

# Use with list (original implementation)
data_list = [0, 1, 0, 0, 1, 0, 0, 0, 1, 0]
result = algo.EXISTR(data_list, 5, 2)
```

## Technical Details

### Function Signature
```python
def EXISTR(self, data, n, n2):
    """
    EXISTR(X,A,B): Check if value exists in range (from n days ago to n2 days ago)
    
    Args:
        data: pandas Series or list of values
        n: Start of window (days back)
        n2: End of window (days back)
    
    Returns:
        pandas Series (if input is Series) or list with 1/0 values
    """
```

### Parameters
- `n`: Number of days to look back (start of range)
- `n2`: Number of days to look back (end of range)
- If `n <= 0`, uses entire data length
- If `n2 <= 0`, defaults to 1
- If `n2 > n`, returns empty result or NaN series

## Benefits

1. **Performance**: Up to 5x faster for large datasets
2. **Scalability**: Better performance as data size increases
3. **Memory Efficiency**: Vectorized operations are more memory efficient
4. **Compatibility**: Works with both pandas Series and lists
5. **Maintainability**: Cleaner code using pandas built-in functions
