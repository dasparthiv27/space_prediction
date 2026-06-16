import pandas as pd

df = pd.read_excel("mission_data_cleaned.xlsx")

print(df.info())

print("\nSummary Statistics")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())