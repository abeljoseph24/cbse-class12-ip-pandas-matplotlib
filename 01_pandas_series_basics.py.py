import pandas as pd
import numpy as np
dict1 = {'A':10,'B':20,'C':30}
s1 = pd.Series(dict1)
print(s1)

s2 = pd.Series(np.array([1,2,3,4,5]))
print(s2)
