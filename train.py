import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression


df = pd.read_excel("mission_data.xlsx")

# Convert Yes/No to 1/0
df["Mission_Success"] = df["Mission_Success"].map({
    "Yes": 1,
    "No": 0
})


X = df[[
    "Rocket_Reliability",
    "Weather_Score",
    "Payload_Weight",
    "Success_Rate",
    "Fuel_Margin"
]]


y = df["Mission_Success"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Create and train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Save model
with open("mission_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained successfully!")
print("Model saved as mission_model.pkl")