from flask import Flask, render_template, request, jsonify
import pandas as pd
import pickle
import os
from train_model import train_model_if_needed

app = Flask(__name__)

# Train model if it doesn't exist
MODEL_PATH = 'fertilizer_model.pkl'
ENCODER_PATH = 'label_encoders.pkl'

if not os.path.exists(MODEL_PATH) or not os.path.exists(ENCODER_PATH):
    print("Training model...")
    train_model_if_needed()
    print("Model trained successfully!")

# Load model and encoders
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

with open(ENCODER_PATH, 'rb') as f:
    encoders = pickle.load(f)

# Load dataset to get unique values for dropdowns
df = pd.read_csv('Crop and fertilizer dataset.csv')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/districts', methods=['GET'])
def get_districts():
    districts = sorted(df['District_Name'].unique().tolist())
    return jsonify(districts)

@app.route('/api/crops', methods=['GET'])
def get_crops():
    crops = sorted(df['Crop'].unique().tolist())
    return jsonify(crops)

@app.route('/api/soil-colors', methods=['GET'])
def get_soil_colors():
    soil_colors = sorted(df['Soil_color'].unique().tolist())
    return jsonify(soil_colors)

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Extract features
        district = data['district']
        soil_color = data['soil_color']
        nitrogen = float(data['nitrogen'])
        phosphorus = float(data['phosphorus'])
        potassium = float(data['potassium'])
        ph = float(data['ph'])
        rainfall = float(data['rainfall'])
        temperature = float(data['temperature'])
        crop = data['crop']
        
        # Encode categorical features
        district_encoded = encoders['District_Name'].transform([district])[0]
        soil_color_encoded = encoders['Soil_color'].transform([soil_color])[0]
        crop_encoded = encoders['Crop'].transform([crop])[0]
        
        # Prepare feature array (order must match training: District_Name, Soil_color, Crop, Nitrogen, Phosphorus, Potassium, pH, Rainfall, Temperature)
        features = [[district_encoded, soil_color_encoded, crop_encoded, nitrogen, phosphorus, 
                    potassium, ph, rainfall, temperature]]
        
        # Make prediction
        prediction = model.predict(features)[0]
        fertilizer = encoders['fertilizer'].inverse_transform([prediction])[0]
        
        # Get additional info from dataset
        matching_rows = df[
            (df['District_Name'] == district) &
            (df['Soil_color'] == soil_color) &
            (df['Crop'] == crop) &
            (df['Fertilizer'] == fertilizer)
        ]
        
        link = None
        if not matching_rows.empty:
            link = matching_rows.iloc[0]['Link']
        
        return jsonify({
            'success': True,
            'fertilizer': fertilizer,
            'link': link,
            'confidence': 'High'  # You can add probability scores if needed
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug, host='0.0.0.0', port=port)

