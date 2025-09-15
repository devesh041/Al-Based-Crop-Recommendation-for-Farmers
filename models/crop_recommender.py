import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib
import os

class CropRecommender:
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.crops_data = self.load_crops_data()
        self.feature_columns = ['ph', 'temperature', 'rainfall', 'humidity', 
                                'nitrogen', 'phosphorus', 'potassium']
        
    def load_crops_data(self):
        """Load crop data from JSON file"""
        data_path = os.path.join(os.path.dirname(__file__), '../data/crops_data.json')
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)['crops']
    
    def prepare_training_data(self):
        """Prepare synthetic training data based on crop requirements"""
        X_train = []
        y_train = []
        
        # Generate synthetic training samples for each crop
        for crop in self.crops_data:
            # Generate 100 samples per crop
            for _ in range(100):
                sample = [
                    np.random.uniform(crop['min_ph'], crop['max_ph']),
                    np.random.uniform(crop['min_temp'], crop['max_temp']),
                    np.random.uniform(crop['min_rainfall'], crop['max_rainfall']),
                    np.random.uniform(crop['min_humidity'], crop['max_humidity']),
                    crop['fertilizer_requirement']['nitrogen'] + np.random.normal(0, 10),
                    crop['fertilizer_requirement']['phosphorus'] + np.random.normal(0, 5),
                    crop['fertilizer_requirement']['potassium'] + np.random.normal(0, 5)
                ]
                X_train.append(sample)
                y_train.append(crop['id'])
        
        return np.array(X_train), np.array(y_train)
    
    def train_model(self):
        """Train the crop recommendation model"""
        X_train, y_train = self.prepare_training_data()
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train Random Forest model
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.model.fit(X_train_scaled, y_train)
        
        # Save model and scaler
        self.save_model()
        
        return "Model trained successfully"
    
    def save_model(self):
        """Save trained model and scaler"""
        model_dir = os.path.dirname(__file__)
        joblib.dump(self.model, os.path.join(model_dir, 'crop_model.pkl'))
        joblib.dump(self.scaler, os.path.join(model_dir, 'scaler.pkl'))
    
    def load_model(self):
        """Load saved model and scaler"""
        model_dir = os.path.dirname(__file__)
        model_path = os.path.join(model_dir, 'crop_model.pkl')
        scaler_path = os.path.join(model_dir, 'scaler.pkl')
        
        if os.path.exists(model_path) and os.path.exists(scaler_path):
            self.model = joblib.load(model_path)
            self.scaler = joblib.load(scaler_path)
            return True
        return False
    
    def recommend_crops(self, soil_params):
        """
        Recommend suitable crops based on soil and environmental parameters
        
        Parameters:
        soil_params: dict with keys - ph, temperature, rainfall, humidity, 
                    nitrogen, phosphorus, potassium
        """
        # Load model if not already loaded
        if self.model is None:
            if not self.load_model():
                self.train_model()
        
        # Prepare input data
        input_features = np.array([[
            soil_params.get('ph', 6.5),
            soil_params.get('temperature', 25),
            soil_params.get('rainfall', 800),
            soil_params.get('humidity', 60),
            soil_params.get('nitrogen', 50),
            soil_params.get('phosphorus', 40),
            soil_params.get('potassium', 30)
        ]])
        
        # Scale features
        input_scaled = self.scaler.transform(input_features)
        
        # Get predictions with probabilities
        probabilities = self.model.predict_proba(input_scaled)[0]
        crop_ids = self.model.classes_
        
        # Get top 3 recommendations
        top_indices = np.argsort(probabilities)[-3:][::-1]
        recommendations = []
        
        for idx in top_indices:
            crop_id = crop_ids[idx]
            confidence = probabilities[idx]
            
            # Find crop details
            crop_detail = next((c for c in self.crops_data if c['id'] == crop_id), None)
            
            if crop_detail:
                recommendations.append({
                    'crop_name': crop_detail['name'],
                    'crop_name_hi': crop_detail['name_hi'],
                    'confidence': float(confidence),
                    'season': crop_detail['season'],
                    'duration_days': crop_detail['duration_days'],
                    'expected_yield': crop_detail['avg_yield_per_hectare'],
                    'market_price': crop_detail['market_price_per_quintal'],
                    'water_requirement': crop_detail['water_requirement'],
                    'sustainability_score': crop_detail['sustainability_score'],
                    'profit_margin': crop_detail['profit_margin'],
                    'fertilizer_needs': crop_detail['fertilizer_requirement']
                })
        
        return recommendations
    
    def get_crop_details(self, crop_name):
        """Get detailed information about a specific crop"""
        for crop in self.crops_data:
            if crop['name'].lower() == crop_name.lower() or \
               crop['name_hi'] == crop_name:
                return crop
        return None

# Initialize and train model when module is imported
recommender = CropRecommender()
if not recommender.load_model():
    recommender.train_model()
