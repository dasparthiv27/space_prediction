# Space Mission Success Prediction - Setup Guide

## Project Structure
- `train.py` - Trains the ML model
- `predict.py` - Command-line prediction
- `evaluate.py` - Model evaluation
- `app.py` - Flask backend API
- `index.html` - Frontend interface
- `mission_model.pkl` - Trained model (generated after running train.py)
- `mission_data.xlsx` - Training data

## Setup Instructions

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Train the Model (if not already trained)
Make sure `mission_data.xlsx` exists in the project folder, then run:
```bash
python train.py
```
This creates `mission_model.pkl`

### 3. Start the Flask Server
```bash
python app.py
```
The API will be available at `http://localhost:5000`

### 4. Open the Frontend
Open `index.html` in your web browser. You can either:
- Double-click the file to open in your default browser
- Right-click → Open with → Select your preferred browser
- Use VS Code's Live Server extension

## How to Use

1. **Adjust Parameters**: Use the sliders or number inputs to set:
   - Rocket Reliability (0-100)
   - Weather Score (0-100)
   - Payload Weight (kg)
   - Previous Success Rate (0-100)
   - Fuel Margin (0-20)

2. **Make Prediction**: Click "Predict Mission Success"

3. **View Results**: The frontend shows:
   - Mission Success/Risk status
   - Confidence percentage
   - Visual confidence bar

## Features

✓ Real-time validation of inputs
✓ Smooth animations and transitions
✓ Responsive design (works on mobile & desktop)
✓ Error handling with clear messages
✓ Range sliders for easy input adjustment
✓ Connected to Flask API

## Troubleshooting

### Error: "Failed to connect to API"
- Make sure Flask server is running: `python app.py`
- Check that it's running on port 5000
- Look for errors in the Flask terminal

### Error: "mission_model.pkl not found"
- Train the model first: `python train.py`
- Make sure `mission_data.xlsx` exists

### Port 5000 already in use
- Edit `app.py` and change `port=5000` to another port (e.g., 5001)
- Update the API URL in `index.html` accordingly

## API Endpoint

**POST** `http://localhost:5000/predict`

**Request Body:**
```json
{
  "reliability": 85,
  "weather": 90,
  "payload": 5000,
  "success_rate": 95,
  "fuel": 15
}
```

**Response:**
```json
{
  "success": true,
  "success_label": "YES",
  "confidence": 92.45
}
```
