# 🌾 SmartFarmingAI

An AI-powered agricultural platform featuring crop disease detection, smart irrigation insights, yield prediction, soil health advisory, and market price forecasting.

## 🚀 Features

### 1. **AI Crop Disease Detection**
- Upload plant leaf images for disease identification
- CNN-based classification using PyTorch
- Severity estimation and affected area analysis
- AI-generated treatment recommendations
- Support for 25+ crop diseases

### 2. **Smart Irrigation Insight**
- Real-time soil moisture monitoring
- Weather-aware irrigation recommendations
- Water usage optimization
- Crop-specific watering schedules
- Urgency-based alerts

### 3. **AI Yield Prediction**
- ML-based crop yield forecasting
- Historical data analysis
- Factor impact assessment
- Scenario comparison
- Quality grade prediction

### 4. **Soil Health & Fertilizer Advisory**
- NPK level analysis
- pH assessment and recommendations
- Fertilizer dosage calculations
- Soil health scoring (0-100)
- Long-term improvement strategies

### 5. **Market Price Forecasting**
- Price trend analysis
- Demand-supply assessment
- Best selling time recommendations
- Regional price comparison
- Market volatility tracking

### 6. **IoT Integration**
- Real-time sensor data processing
- Soil moisture, temperature, humidity monitoring
- Historical data aggregation
- Anomaly detection

## 📁 Project Structure

```
SmartFarmingAI/
├── backend/
│   ├── main.py                      # FastAPI application entry point
│   ├── config.py                    # Configuration management
│   ├── api/
│   │   └── routes/
│   │       ├── disease_routes.py    # Disease detection endpoints
│   │       ├── soil_routes.py       # Soil health endpoints
│   │       ├── irrigation_routes.py # Irrigation endpoints
│   │       ├── yield_routes.py      # Yield prediction endpoints
│   │       └── market_routes.py     # Market insights endpoints
│   ├── services/
│   │   ├── disease_service.py       # Disease detection logic
│   │   ├── soil_service.py          # Soil analysis logic
│   │   ├── irrigation_service.py    # Irrigation calculations
│   │   ├── yield_service.py         # Yield prediction logic
│   │   ├── market_service.py        # Market analysis logic
│   │   └── llm_advisory.py          # LLM-powered recommendations
│   ├── ml_models/
│   │   ├── disease_model.py         # CNN disease classifier
│   │   ├── yield_model.py           # Yield regression model
│   │   └── soil_analyzer.py         # Soil health analyzer
│   ├── data_processing/
│   │   ├── image_preprocessor.py    # Image preprocessing
│   │   ├── sensor_processor.py      # IoT data processing
│   │   └── time_series_processor.py # Time series utilities
│   ├── iot/
│   │   ├── iot_handler.py           # IoT data handler
│   │   └── sensor_models.py         # Sensor data models
│   └── utils/
│       ├── severity_estimator.py    # Disease severity estimation
│       ├── risk_scorer.py           # Risk scoring utilities
│       └── helpers.py               # Common utilities
├── ml_notebooks/
│   ├── disease_detection_training.md # Disease model training
│   ├── yield_prediction_training.md  # Yield model training
│   └── soil_health_training.md       # Soil model training
├── frontend/
│   └── README.md                     # Frontend placeholder
├── requirements.txt                  # Python dependencies
├── .env.example                      # Environment variables template
├── .gitignore                        # Git ignore file
└── README.md                         # This file
```

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI
- **Server**: Uvicorn
- **Deep Learning**: PyTorch, TorchVision
- **Machine Learning**: Scikit-learn
- **Computer Vision**: OpenCV
- **Data Processing**: NumPy, Pandas
- **LLM Integration**: OpenAI GPT API

### ML Models
- **Disease Detection**: ResNet18 CNN (PyTorch)
- **Yield Prediction**: Random Forest Regressor
- **Soil Analysis**: Gradient Boosting Classifier

## 📦 Installation

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd SmartFarmingAI
```

2. **Create virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
# Copy example env file
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac

# Edit .env and add your API keys
# OPENAI_API_KEY=your_openai_api_key_here
```

5. **Create model directories**
```bash
mkdir -p backend/ml_models/saved_models
```

## 🚀 Running the Application

### Start the Backend Server

```bash
uvicorn backend.main:app --reload
```

The API will be available at: `http://localhost:8000`

### API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 API Endpoints

### Health Check
- `GET /health` - Server health status
- `GET /` - API information

### Disease Detection
- `POST /api/predict-disease` - Upload image for disease detection
- `GET /api/disease-info/{disease_name}` - Get disease information

### Soil Health
- `POST /api/soil-advice` - Get soil health analysis and recommendations
- `POST /api/soil-health-score` - Calculate soil health score

### Irrigation
- `POST /api/water-alert` - Get irrigation recommendations
- `GET /api/irrigation-schedule/{crop_type}` - Get irrigation schedule

### Yield Prediction
- `POST /api/yield-predict` - Predict crop yield
- `GET /api/yield-history/{crop_type}` - Get historical yield data
- `POST /api/yield-compare` - Compare multiple scenarios

### Market Insights
- `POST /api/market-insights` - Get market analysis and price forecast
- `GET /api/market-trends/{crop_type}` - Get price trends
- `GET /api/market-comparison` - Compare regional prices

## 📝 Example API Usage

### Disease Detection
```bash
curl -X POST "http://localhost:8000/api/predict-disease" \
  -H "Content-Type: multipart/form-data" \
  -F "image=@plant_leaf.jpg"
```

### Soil Analysis
```bash
curl -X POST "http://localhost:8000/api/soil-advice" \
  -H "Content-Type: application/json" \
  -d '{
    "nitrogen": 280,
    "phosphorus": 45,
    "potassium": 220,
    "ph": 6.5,
    "crop_type": "tomato",
    "field_size": 2.5
  }'
```

### Irrigation Recommendation
```bash
curl -X POST "http://localhost:8000/api/water-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "soil_moisture": 45,
    "temperature": 28,
    "humidity": 65,
    "crop_type": "tomato",
    "crop_stage": "flowering",
    "field_size": 2.5
  }'
```

## 🤖 ML Model Training

### Disease Detection Model
See `ml_notebooks/disease_detection_training.md` for:
- PlantVillage dataset setup
- Model architecture (ResNet18)
- Training procedure
- Evaluation metrics

### Yield Prediction Model
See `ml_notebooks/yield_prediction_training.md` for:
- Data collection and preprocessing
- Feature engineering
- Model training (Random Forest)
- Performance evaluation

### Soil Health Model
See `ml_notebooks/soil_health_training.md` for:
- Soil data preparation
- Classification model training
- NPK analysis implementation

## 🔑 Environment Variables

```env
# API Keys
OPENAI_API_KEY=your_openai_api_key_here

# Model Paths
DISEASE_MODEL_PATH=backend/ml_models/saved_models/disease_model.pth
YIELD_MODEL_PATH=backend/ml_models/saved_models/yield_model.pkl
SOIL_MODEL_PATH=backend/ml_models/saved_models/soil_model.pkl

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# ML Configuration
IMAGE_SIZE=224
CONFIDENCE_THRESHOLD=0.7

# LLM Configuration
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.7
LLM_MAX_TOKENS=500
```

## 🧪 Testing

### Test Disease Detection
```python
import requests

url = "http://localhost:8000/api/predict-disease"
files = {"image": open("test_leaf.jpg", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

### Test Soil Analysis
```python
import requests

url = "http://localhost:8000/api/soil-advice"
data = {
    "nitrogen": 280,
    "phosphorus": 45,
    "potassium": 220,
    "ph": 6.5,
    "crop_type": "tomato",
    "field_size": 2.5
}
response = requests.post(url, json=data)
print(response.json())
```

## 📊 Features in Detail

### LLM-Powered Advisory
The system uses OpenAI GPT to generate:
- Treatment recommendations for detected diseases
- Fertilizer application schedules
- Irrigation best practices
- Market selling strategies
- Risk mitigation advice

### IoT Integration
Supports multiple sensor types:
- Soil sensors (moisture, NPK, pH, temperature)
- Weather stations (temperature, humidity, rainfall)
- Irrigation systems (flow rate, pressure)
- Crop monitors (height, NDVI, leaf temperature)

### Risk Scoring
Comprehensive risk assessment for:
- Crop health risks
- Irrigation risks
- Yield shortfall risks
- Market volatility risks

## 🔮 Future Enhancements

- [ ] Mobile app (React Native/Flutter)
- [ ] Web dashboard (React/Next.js)
- [ ] Real-time IoT data streaming
- [ ] Drone imagery integration
- [ ] Multi-language support
- [ ] Offline mode
- [ ] Weather API integration
- [ ] Blockchain for supply chain tracking
- [ ] Community features (farmer forums)
- [ ] Government scheme integration

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- PlantVillage dataset for disease images
- OpenAI for GPT API
- PyTorch and Scikit-learn communities
- FastAPI framework

## 📞 Support

For issues and questions:
- Create an issue on GitHub
- Email: support@smartfarmingai.com

## 🌟 Star History

If you find this project useful, please consider giving it a star ⭐

---

**Built with ❤️ for farmers worldwide**
