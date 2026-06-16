import pandas as pd
import pickle


with open("mission_model.pkl", "rb") as f:
    model = pickle.load(f)

print("=== Space Mission Success Prediction ===")

reliability = float(input("Rocket Reliability (out of 100): "))
weather = float(input("Weather Score:(out of 100) "))
payload = float(input("Payload Weight:(in kg) "))
success_rate = float(input("Previous Success Rate:(out of 100) "))
fuel = float(input("Fuel Margin:(out of 20) "))


new_data = pd.DataFrame({
    "Rocket_Reliability": [reliability],
    "Weather_Score": [weather],
    "Payload_Weight": [payload],
    "Success_Rate": [success_rate],
    "Fuel_Margin": [fuel]
})


prediction = model.predict(new_data)


probability = model.predict_proba(new_data)

if prediction[0] == 1:
    print("\nMission Success: YES")
else:
    print("\nMission Success: NO")

print(f"Confidence: {max(probability[0])*100:.2f}%")