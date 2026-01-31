import pandas as pd
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

def train_model_if_needed():
    """Train the fertilizer recommendation model"""
    
    # Load dataset
    df = pd.read_csv('Crop and fertilizer dataset.csv')
    
    # Prepare features and target
    categorical_features = ['District_Name', 'Soil_color', 'Crop']
    numerical_features = ['Nitrogen', 'Phosphorus', 'Potassium', 'pH', 'Rainfall', 'Temperature']
    target = 'Fertilizer'
    
    # Encode categorical variables
    encoders = {}
    df_encoded = df.copy()
    
    for feature in categorical_features:
        le = LabelEncoder()
        df_encoded[feature] = le.fit_transform(df[feature])
        encoders[feature] = le
    
    # Encode target variable
    target_encoder = LabelEncoder()
    df_encoded[target] = target_encoder.fit_transform(df[target])
    encoders['fertilizer'] = target_encoder
    
    # Prepare X and y
    X = df_encoded[categorical_features + numerical_features]
    y = df_encoded[target]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Train model
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=20,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Model Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, 
                                target_names=target_encoder.classes_))
    
    # Save model and encoders
    with open('fertilizer_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    with open('label_encoders.pkl', 'wb') as f:
        pickle.dump(encoders, f)
    
    print("\nModel and encoders saved successfully!")
    
    return model, encoders

if __name__ == '__main__':
    train_model_if_needed()

