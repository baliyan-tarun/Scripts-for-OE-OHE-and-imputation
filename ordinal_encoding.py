import pandas as pd

data = {
    'Name': ['Tarun', 'Palak', 'Siya', 'Vibhor', 'Shubham'],
    'Education': ['Bachelor', 'Master', '12th', 'PhD', 'Bachelor'],
    'Performance': ['Good', 'Excellent', 'Average', 'Good', 'Excellent']
}

df = pd.DataFrame(data)

print("\nOriginal DataFrame:")
print(df)
print("Column names:", df.columns.tolist())

education_order = {
    '12th': 0,
    'Bachelor': 1,
    'Master': 2,
    'PhD': 3
}

performance_order = {
    'Average': 0,
    'Good': 1,
    'Excellent': 2
}

def ordinal_encode(dataframe, column_name, mapping_dict):

    df_encoded = dataframe.copy()
    column_data = df_encoded[column_name]

    print(f"\nEncoding colum: '{column_name}'")
    print(f"Original values: {column_data.tolist()}")

    encoded_values = []

    for value in column_data:
        if value in mapping_dict:
            encoded_value = mapping_dict[value]
            encoded_values.append(encoded_value)
            print(f"'{value}' -> {encoded_value}")
        else:
            print(f"'{value}' not in mapping!")
            encoded_values.append(-1)

    df_encoded[column_name] = encoded_values

    return df_encoded

df = ordinal_encode(df, 'Education', education_order)
df = ordinal_encode(df, 'Performance', performance_order)

print("\n\nFinal Encoded DataFrame:")
print(df)