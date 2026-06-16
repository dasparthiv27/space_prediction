from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

app = Flask(__name__)
CORS(app)

# Load the trained model
with open("mission_model.pkl", "rb") as f:
    model = pickle.load(f)

# Cache for metrics
metrics_cache = None

def calculate_metrics():
    """Calculate model metrics on test set"""
    global metrics_cache
    if metrics_cache:
        return metrics_cache
    
    try:
        # Load and prepare data
        df = pd.read_excel("mission_data.xlsx")
        df["Mission_Success"] = df["Mission_Success"].map({"Yes": 1, "No": 0})
        
        X = df[[
            "Rocket_Reliability",
            "Weather_Score",
            "Payload_Weight",
            "Success_Rate",
            "Fuel_Margin"
        ]]
        y = df["Mission_Success"]
        
        # Split with same parameters as training
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Get predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        metrics_cache = {
            "accuracy": float(accuracy_score(y_test, y_pred)),
            "precision": float(precision_score(y_test, y_pred)),
            "recall": float(recall_score(y_test, y_pred)),
            "f1_score": float(f1_score(y_test, y_pred)),
            "total_test_samples": int(len(y_test))
        }
        return metrics_cache
    except Exception as e:
        return {"error": str(e)}

@app.route('/metrics', methods=['GET'])
def get_metrics():
    try:
        metrics = calculate_metrics()
        if "error" in metrics:
            return jsonify(metrics), 500
        return jsonify(metrics)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Extract input values
        reliability = float(data['reliability'])
        weather = float(data['weather'])
        payload = float(data['payload'])
        success_rate = float(data['success_rate'])
        fuel = float(data['fuel'])
        
        # Validate inputs
        if not (0 <= reliability <= 100):
            return jsonify({"error": "Rocket Reliability must be between 0 and 100"}), 400
        if not (0 <= weather <= 100):
            return jsonify({"error": "Weather Score must be between 0 and 100"}), 400
        if payload < 0:
            return jsonify({"error": "Payload Weight must be positive"}), 400
        if not (0 <= success_rate <= 100):
            return jsonify({"error": "Previous Success Rate must be between 0 and 100"}), 400
        if not (0 <= fuel <= 20):
            return jsonify({"error": "Fuel Margin must be between 0 and 20"}), 400
        
        # Create DataFrame for prediction
        new_data = pd.DataFrame({
            "Rocket_Reliability": [reliability],
            "Weather_Score": [weather],
            "Payload_Weight": [payload],
            "Success_Rate": [success_rate],
            "Fuel_Margin": [fuel]
        })
        
        # Make prediction
        prediction = model.predict(new_data)[0]
        probability = model.predict_proba(new_data)[0]
        
        # Convert numpy types to native Python types
        is_success = bool(prediction == 1)
        confidence = float(max(probability) * 100)
        
        result = {
            "success": is_success,
            "success_label": "YES" if is_success else "NO",
            "confidence": confidence
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/')
def index():
    return "Flask API is running! Use POST /predict to make predictions."

if __name__ == '__main__':
    app.run(debug=True, port=5000)
