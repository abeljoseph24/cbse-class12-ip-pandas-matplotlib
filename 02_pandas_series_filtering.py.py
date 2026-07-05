import pandas as pd
stumarks = []
for i in range(1,6):
    m = int(input("Enter the percentile (%ile): "))
    stumarks.append(m)
s=pd.Series(stumarks,index=range(1,6))
print("Percentiles above 75 are: ")
print(s[s>=75])