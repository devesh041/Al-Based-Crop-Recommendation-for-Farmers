# 🌾 AI Crop Advisor for Jharkhand Farmers

An AI-powered crop recommendation system designed to help farmers in Jharkhand make data-driven decisions for better agricultural yields. The system provides personalized crop recommendations based on soil conditions, weather patterns, and market trends.

## 🎯 Features

- **Smart Crop Recommendations**: ML-based suggestions using soil pH, nutrients, temperature, and rainfall data
- **Multilingual Support**: Interface available in English and Hindi (हिंदी)
- **Offline Capability**: Works without internet connection using Progressive Web App technology
- **Market Integration**: Mock APIs for real-time market prices and trends
- **Weather & Soil Data**: Integration points for weather forecasts and soil analysis
- **Sustainability Scoring**: Environmental impact assessment for each crop
- **Mobile-Friendly**: Responsive design optimized for smartphones and tablets

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- python3-venv (for virtual environment)

### Installation

1. **Clone the repository** (or navigate to the project directory):
```bash
cd ~/ai-crop-advisor
```

2. **Install system dependencies** (if needed):
```bash
sudo apt update
sudo apt install python3-venv python3-pip
```

3. **Run the setup script**:
```bash
chmod +x setup.sh
./setup.sh
```

Or manually set up:
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

4. **Run the application**:
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Start the Flask server
python app.py
```

5. **Access the application**:
Open your browser and navigate to: `http://localhost:5000`

## 📱 Usage

### Web Interface

1. **Enter Soil Parameters**:
   - pH level (4.0 - 9.0)
   - Temperature (°C)
   - Annual Rainfall (mm)
   - Humidity (%)
   - Nitrogen content (kg/ha)
   - Phosphorus content (kg/ha)
   - Potassium content (kg/ha)

2. **Get Recommendations**:
   - Click "Get Recommendations" to receive top 3 crop suggestions
   - View confidence scores, expected yields, and profitability

3. **Quick Actions**:
   - **Get Local Weather**: Fetch current weather conditions
   - **Get Soil Data**: Load sample soil test results
   - **Market Prices**: View current crop prices and trends

4. **Language Switch**:
   - Toggle between English and Hindi using the language buttons

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main web interface |
| `/api/recommend` | POST | Get crop recommendations |
| `/api/crop/<name>` | GET | Get specific crop details |
| `/api/weather/mock` | GET | Mock weather data |
| `/api/soil/mock` | GET | Mock soil data |
| `/api/market/mock` | GET | Mock market prices |
| `/api/language/<lang>` | GET | Set interface language |

### Example API Request

```bash
curl -X POST http://localhost:5000/api/recommend \
  -H "Content-Type: application/json" \
  -d '{
    "ph": 6.5,
    "temperature": 25,
    "rainfall": 800,
    "humidity": 60,
    "nitrogen": 50,
    "phosphorus": 40,
    "potassium": 30
  }'
```

## 🏗️ Project Structure

```
ai-crop-advisor/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── setup.sh              # Setup script
├── README.md             # Documentation
│
├── models/               # ML models
│   └── crop_recommender.py
│
├── data/                 # Data files
│   └── crops_data.json   # Crop characteristics database
│
├── templates/            # HTML templates
│   └── index.html        # Main web interface
│
├── static/               # Static assets
│   ├── css/
│   │   └── style.css     # Styling
│   ├── js/
│   │   └── app.js        # Frontend JavaScript
│   ├── sw.js             # Service Worker for offline
│   └── manifest.json     # PWA manifest
│
└── logs/                 # Application logs (auto-created)
```

## 🌱 Supported Crops

The system currently includes recommendations for:
- **Rice (धान)** - Kharif season staple
- **Wheat (गेहूं)** - Rabi season crop
- **Maize (मक्का)** - Versatile cereal
- **Arhar Dal (अरहर दाल)** - High-value pulse
- **Tomato (टमाटर)** - High-yield vegetable
- **Potato (आलू)** - Popular tuber crop

## 🔧 Technical Details

### Machine Learning Model
- **Algorithm**: Random Forest Classifier
- **Features**: 7 input parameters (soil & environmental)
- **Training**: Synthetic data based on crop requirements
- **Output**: Top 3 recommendations with confidence scores

### Technology Stack
- **Backend**: Python, Flask, scikit-learn
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **ML/Data**: pandas, numpy, joblib
- **PWA**: Service Workers, Web App Manifest

## 📈 Future Enhancements

- [ ] Integration with real weather APIs (OpenWeather, IMD)
- [ ] Satellite data integration (Soil Grids, Bhuvan)
- [ ] Voice input/output in local languages
- [ ] Crop disease detection using image recognition
- [ ] Historical yield tracking and analytics
- [ ] SMS/WhatsApp integration for alerts
- [ ] Farmer community features and knowledge sharing
- [ ] Integration with government schemes and subsidies

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is developed for the Government of Jharkhand, Department of Higher and Technical Education.

## 🙏 Acknowledgments

- Government of Jharkhand for the initiative
- Department of Higher and Technical Education
- Agricultural experts and farmers of Jharkhand

## 📞 Support

For questions or support, please open an issue in the repository or contact the development team.

---

**Note**: This is an MVP (Minimum Viable Product) version. For production deployment, additional security measures, real API integrations, and extensive testing are recommended.
