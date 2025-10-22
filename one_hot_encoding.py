import pandas as pd

data = {
    'Name': ['Tarun', 'Palak', 'Siya', 'Shubham', 'Vibhor', 'Ankit'],
    'City': ['Delhi', 'Mumbai', 'Delhi', 'Bangalore', 'Mumbai', 'Delhi'],
    'Branch': ['CSE', 'CSE', 'ECE', 'ME', 'ECE', 'CSE']
}

df = pd.DataFrame(data)
print("\nOriginal DataFrame:")
print(df)

def one_hot_encode(dataframe, column_name):

    df_encoded = dataframe.copy()
    column_data = df_encoded[column_name]

    unique_categories = sorted(column_data.unique())

    for category in unique_categories:
        new_column_name = f"{column_name}_{category}"
        binary_values = []

        for value in column_data:
            if value == category:
                binary_values.append(1)
            else:
                binary_values.append(0)

        df_encoded[new_column_name] = binary_values

    return df_encoded

df_encoded = one_hot_encode(df, 'City')
df_encoded = one_hot_encode(df_encoded, 'Branch')

print("\n\nFinal One-Hot Encoded DataFrame:")
print(df_encoded.columns)
print(df_encoded)