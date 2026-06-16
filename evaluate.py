import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    
)

# Load dataset
df = pd.read_excel("mission_data.xlsx")

# Convert target column
df["Mission_Success"] = df["Mission_Success"].map({
    "Yes": 1,
    "No": 0
})

# Features
X = df[[
    "Rocket_Reliability",
    "Weather_Score",
    "Payload_Weight",
    "Success_Rate",
    "Fuel_Margin"
]]

# Target
y = df["Mission_Success"]

# Same split used during training
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Load trained model
with open("mission_model.pkl", "rb") as f:
    model = pickle.load(f)

# Predictions
y_pred = model.predict(X_test)

# Metrics
print("Accuracy :", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall   :", recall_score(y_test, y_pred))
print("F1 Score :", f1_score(y_test, y_pred))

