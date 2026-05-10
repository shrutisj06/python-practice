# import pandas as pd
# ds1 = pd.Series([2, 4, 6, 8, 10])
# ds2 = pd.Series([1, 3, 5, 7, 9])
# ds = ds1 + ds2
# print("Add two Series:")
# print(ds)
# print("Subtract two Series:")
# ds = ds1 - ds2
# print(ds)
# print("Multiply two Series:")
# ds = ds1 * ds2
# print(ds)
# print("Divide Series1 by Series2:")
# ds = ds1 / ds2
# print(ds)

import numpy as np
import pandas as pd
np_array = np.array([10, 20, 30, 40, 50])
print("NumPy array:")
print(np_array)
new_series = pd.Series(np_array)
print("Converted Pandas series:")
print(new_series)