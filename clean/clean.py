import pandas as pd
import numpy as np

# Load raw dataset
df = pd.read_excel("dataset1.xlsx")

print("Original Data")
print(df)

# Standardize target labels
df["Mission_Success"] = df["Mission_Success"].str.strip().str.capitalize()

# Convert Payload_Weight to numeric
df["Payload_Weight"] = pd.to_numeric(
    df["Payload_Weight"],
    errors="coerce"
)

# Fill missing numerical values
df["Rocket_Reliability"] = df["Rocket_Reliability"].fillna(
    df["Rocket_Reliability"].mean()
)

df["Weather_Score"] = df["Weather_Score"].fillna(
    df["Weather_Score"].mean()
)

df["Payload_Weight"] = df["Payload_Weight"].fillna(
    df["Payload_Weight"].median()
)

df["Success_Rate"] = df["Success_Rate"].fillna(
    df["Success_Rate"].mean()
)

df["Fuel_Margin"] = df["Fuel_Margin"].fillna(
    df["Fuel_Margin"].mean()
)

# Remove duplicates
df = df.drop_duplicates()

# Remove unrealistic reliability values
df = df[df["Rocket_Reliability"] <= 100]

print("\nCleaned Data")
print(df)

# Save cleaned dataset
df.to_excel("mission_data_cleaned.xlsx", index=False)

print("\nCleaned dataset saved.")