# Insurance Premium Prediction API

A FastAPI-based REST API for predicting insurance premiums using machine learning. The API provides real-time predictions based on patient demographics, lifestyle factors, and health metrics.

## 🚀 Features

- **FastAPI Framework**: High-performance async API with automatic OpenAPI documentation
- **Machine Learning Integration**: Scikit-learn pipeline for premium prediction
- **Data Validation**: Pydantic models with comprehensive input validation
- **Computed Fields**: Automatic calculation of BMI, lifestyle risk, age groups, and city tiers
- **Docker Support**: Containerized deployment with Docker
- **Interactive API Docs**: Swagger UI and ReDoc documentation

## 📊 Model Features

The API predicts insurance premiums based on:

- **Demographics**: Age, weight, height
- **Lifestyle**: Smoking status, occupation
- **Financial**: Income level (LPA)
- **Location**: City (with automatic tier classification)
- **Computed Metrics**: BMI, lifestyle risk assessment, age grouping

## 🛠️ Installation & Setup

### Option 1: Docker (Recommended)

```bash
# Pull and run the Docker image
docker pull bsk25/insurance_premium_predictor
docker run -p 8000:8000 bsk25/insurance_premium_predictor
```

### Option 2: Local Development

```bash
# Clone the repository
git clone <your-repo-url>
cd insurance_premium_prediction_api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app:app --host 0.0.0.0 --port 8000
```

## 📚 API Documentation

Once running, access the interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔧 API Usage

### Prediction Endpoint

**POST** `/predict`

#### Request Body Example:

```json
{
  "age": 30,
  "weight": 70.5,
  "height": 175.0,
  "smoker": false,
  "income_lpa": 5.0,
  "occupation": "employed",
  "city": "Mumbai"
}
```

#### Response Example:

```json
{
  "predicted_premium": "high"
}
```

### Input Validation

- **Age**: 0-120 years
- **Weight**: 0-500 kg
- **Height**: 0-300 cm
- **Occupation**: retired, employed, unemployed, freelancer, student, business_owner
- **City**: Any valid city name (automatically classified into tiers)

## 🏗️ Project Structure

```
insurance_premium_prediction_api/
├── app.py                 # FastAPI application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── model/
│   ├── model.pkl         # Trained ML model
│   └── predict.py        # Prediction logic
├── schema/
│   └── user_input.py     # Pydantic models
├── config/
│   └── city_tier.py      # City tier classifications
└── README.md             # Project documentation
```

## 🐳 Docker Information

### Build Image Locally

```bash
# Build the Docker image
docker build -t insurance-premium-api .

# Run the container
docker run -p 8000:8000 insurance-premium-api
```

### Docker Hub

The pre-built image is available on Docker Hub:
- **Repository**: `bsk25/insurance_premium_predictor`
- **Tags**: `latest`

## 🧪 Testing

Test the API using curl:

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 25,
    "weight": 65,
    "height": 170,
    "smoker": false,
    "income_lpa": 4.5,
    "occupation": "employed",
    "city": "Delhi"
  }'
```

## 📋 Requirements

- Python 3.9+
- FastAPI 0.104+
- scikit-learn 1.3+
- pandas 2.1+
- pydantic 2.5+

## 🚀 Deployment

### Local Development
```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --workers 4
```

### Docker Deployment
```bash
docker run -d -p 8000:8000 --name insurance-api bsk25/insurance_premium_predictor
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Contact

- **Author**: Bhakti kulkarni
- **Docker Hub**: [bsk25/insurance_premium_predictor](https://hub.docker.com/r/bsk25/insurance_premium_predictor)
- **GitHub**: https://github.com/bhakti259/

## 🔄 Model Information

- **Algorithm**: Scikit-learn Pipeline with preprocessing
- **Features**: Demographics, lifestyle, financial, and location data
- **Output**: premium prediction
- **Version**: 1.0.0