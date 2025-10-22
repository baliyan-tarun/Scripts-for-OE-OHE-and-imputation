import pandas as pd
import numpy as np

data = {'Numbers': [64, 77, np.nan, 58, 80, np.nan, 65, 64, 75, np.nan]}
df = pd.DataFrame(data)
print(df)

values = [val for val in df['Numbers'] if not np.isnan(val)]

mean = sum(values) / len(values)
print(f"Mean = {mean}")

impute_value = mean

def imputed_column(column, value):

    filled = []
    for idx, v in enumerate(column):
        if np.isnan(v):
            filled.append(value)
        else:
            filled.append(v)
    return filled

df['Numbers'] = imputed_column(df['Numbers'], impute_value)

print("\nData after imputation:")
print(df)