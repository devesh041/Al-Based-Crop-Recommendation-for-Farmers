from flask import Flask, request, jsonify, render_template, session
from flask_cors import CORS
import os
import sys
import json
from datetime import datetime

# Add models directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'models'))
from crop_recommender import CropRecommender

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'
CORS(app)

# Initialize crop recommender
recommender = CropRecommender()

# Language translations
translations = {
    'en': {
        'title': 'AI Crop Advisor',
        'subtitle': 'Smart Farming Recommendations for Jharkhand',
        'ph_label': 'Soil pH',
        'temp_label': 'Temperature (°C)',
        'rainfall_label': 'Annual Rainfall (mm)',
        'humidity_label': 'Humidity (%)',
        'nitrogen_label': 'Nitrogen (kg/ha)',
        'phosphorus_label': 'Phosphorus (kg/ha)',
        'potassium_label': 'Potassium (kg/ha)',
        'submit': 'Get Recommendations',
        'recommended_crops': 'Recommended Crops',
        'confidence': 'Confidence',
        'season': 'Season',
        'duration': 'Duration',
        'yield': 'Expected Yield',
        'price': 'Market Price',
        'water': 'Water Requirement',
        'sustainability': 'Sustainability Score',
        'profit': 'Profit Margin'
    },
    'hi': {
        'title': 'एआई फसल सलाहकार',
        'subtitle': 'झारखंड के लिए स्मार्ट खेती की सिफारिशें',
        'ph_label': 'मिट्टी पीएच',
        'temp_label': 'तापमान (°C)',
        'rainfall_label': 'वार्षिक वर्षा (मिमी)',
        'humidity_label': 'नमी (%)',
        'nitrogen_label': 'नाइट्रोजन (किग्रा/हेक्टेयर)',
        'phosphorus_label': 'फास्फोरस (किग्रा/हेक्टेयर)',
        'potassium_label': 'पोटेशियम (किग्रा/हेक्टेयर)',
        'submit': 'सिफारिशें प्राप्त करें',
        'recommended_crops': 'अनुशंसित फसलें',
        'confidence': 'विश्वसनीयता',
        'season': 'मौसम',
        'duration': 'अवधि',
        'yield': 'अपेक्षित उपज',
        'price': 'बाजार मूल्य',
        'water': 'पानी की आवश्यकता',
        'sustainability': 'स्थिरता स्कोर',
        'profit': 'लाभ मार्जिन'
    }
}

@app.route('/')
def index():
    """Render the main page"""
    lang = request.args.get('lang', 'en')
    return render_template('index.html', translations=translations[lang], lang=lang)

@app.route('/api/recommend', methods=['POST'])
def recommend():
    """API endpoint for crop recommendations"""
    try:
        data = request.json
        
        # Validate input
        required_fields = ['ph', 'temperature', 'rainfall', 'humidity', 
                          'nitrogen', 'phosphorus', 'potassium']
        
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400
        
        # Get recommendations
        recommendations = recommender.recommend_crops(data)
        
        # Log the recommendation request
        log_recommendation(data, recommendations)
        
        return jsonify({
            'status': 'success',
            'recommendations': recommendations,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/crop/<crop_name>')
def get_crop_details(crop_name):
    """Get detailed information about a specific crop"""
    try:
        details = recommender.get_crop_details(crop_name)
        if details:
            return jsonify({
                'status': 'success',
                'data': details
            })
        else:
            return jsonify({'error': 'Crop not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/weather/mock')
def get_mock_weather():
    """Mock weather API for demonstration"""
    # In production, this would call actual weather APIs
    mock_weather = {
        'location': 'Ranchi, Jharkhand',
        'temperature': 28,
        'humidity': 65,
        'rainfall_forecast': 850,
        'season': 'Monsoon',
        'last_updated': datetime.now().isoformat()
    }
    return jsonify(mock_weather)

@app.route('/api/soil/mock')
def get_mock_soil():
    """Mock soil data API for demonstration"""
    # In production, this would integrate with Soil Grids or Bhuvan APIs
    mock_soil = {
        'location': 'Ranchi District',
        'ph': 6.2,
        'nitrogen': 280,
        'phosphorus': 15,
        'potassium': 145,
        'organic_carbon': 0.75,
        'soil_type': 'Red and yellow soil',
        'last_tested': '2024-01-15'
    }
    return jsonify(mock_soil)

@app.route('/api/market/mock')
def get_mock_market():
    """Mock market prices API for demonstration"""
    # In production, this would scrape or call actual market APIs
    mock_market = {
        'location': 'Ranchi Market',
        'date': datetime.now().strftime('%Y-%m-%d'),
        'prices': [
            {'crop': 'Rice', 'price_per_quintal': 2050, 'trend': 'stable'},
            {'crop': 'Wheat', 'price_per_quintal': 2275, 'trend': 'rising'},
            {'crop': 'Maize', 'price_per_quintal': 1850, 'trend': 'falling'},
            {'crop': 'Arhar', 'price_per_quintal': 6600, 'trend': 'rising'},
            {'crop': 'Tomato', 'price_per_quintal': 2200, 'trend': 'volatile'},
            {'crop': 'Potato', 'price_per_quintal': 1400, 'trend': 'stable'}
        ]
    }
    return jsonify(mock_market)

@app.route('/api/language/<lang>')
def set_language(lang):
    """Set user's preferred language"""
    if lang in ['en', 'hi']:
        session['language'] = lang
        return jsonify({'status': 'success', 'language': lang})
    else:
        return jsonify({'error': 'Unsupported language'}), 400

def log_recommendation(input_data, recommendations):
    """Log recommendations for analytics"""
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'input': input_data,
        'recommendations': recommendations
    }
    
    # Create logs directory if it doesn't exist
    os.makedirs('logs', exist_ok=True)
    
    # Append to log file
    log_file = f"logs/recommendations_{datetime.now().strftime('%Y%m%d')}.json"
    
    try:
        with open(log_file, 'a') as f:
            json.dump(log_entry, f)
            f.write('\n')
    except Exception as e:
        print(f"Error logging recommendation: {e}")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
