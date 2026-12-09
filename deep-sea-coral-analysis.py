import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dataset_path = 'deep_sea_corals.csv'  
df = pd.read_csv(dataset_path)

print("First 15 rows of the dataset:")
print(df.head(15))

rows, columns = df.shape
print(f"\nNumber of rows: {rows}, Number of columns: {columns}")

print("\nColumn names:")
print(df.columns.tolist())

categorical_columns = df.select_dtypes(include=['object', 'category']).columns
if len(categorical_columns) > 0:
    target_column = categorical_columns[0]
    value_counts = df[target_column].value_counts()
    print(f"\nCounts of unique values in column '{target_column}':")
    print(value_counts)
else:
    print("\nNo categorical column found.")

numerical_columns = df.select_dtypes(include=['number']).columns
if len(numerical_columns) > 0:
    column_to_plot = numerical_columns[0]
    plt.hist(df[column_to_plot].dropna(), bins=20, color='blue', edgecolor='black')
    plt.title(f"Histogram of {column_to_plot}")
    plt.xlabel(column_to_plot)
    plt.ylabel("Frequency")
    plt.show()
else:
    print("\nNo numerical column available for histogram.")

print("\nData types of all parameters:")
print(df.dtypes)

print("\nStatistical information about the dataset:")
print(df.describe(include='all'))

print("\nMissing data in the dataset:")
missing_data = df.isnull().sum()
print(missing_data)
for column in df.columns:
    if df[column].isnull().sum() > 0:
        if df[column].dtype in ['float64', 'int64']:
            df[column].fillna(df[column].mean(), inplace=True)
        else:
            df[column].fillna(df[column].mode()[0], inplace=True)

print("\nMissing data handled.")

if len(numerical_columns) > 0:
    avg_value = df[numerical_columns[0]].mean()
    print(f"\nAverage of column '{numerical_columns[0]}': {avg_value}")

if len(numerical_columns) > 0:
    max_value = df[numerical_columns[0]].max()
    print(f"\nHighest value in column '{numerical_columns[0]}': {max_value}")

selected_columns = df.iloc[:, :3]
print("\nSelected three columns:")
print(selected_columns)

df_dropped = df.drop(columns=[df.columns[0]])
print("\nFirst column deleted. Updated dataset:")
print(df_dropped.head())

if len(categorical_columns) > 0:
    df_encoded = df.copy()
    for column in categorical_columns:
        df_encoded[column] = df_encoded[column].astype('category').cat.codes
    print("\nCategorical columns converted to numerical values.")
    print(df_encoded.head())
else:
    print("\nNo categorical columns to encode.")
