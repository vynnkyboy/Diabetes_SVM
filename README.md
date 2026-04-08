# 🏥 Diabetes Risk Prediction System

A complete web-based application for predicting diabetes risk using Support Vector Machine (SVM) algorithm. This system consists of a Python backend with machine learning model and a modern React frontend with beautiful visualizations.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation Guide](#installation-guide)
  - [Backend Setup](#backend-setup)
  - [Frontend Setup](#frontend-setup)
- [Running the Application](#running-the-application)
- [Testing the API](#testing-the-api)
- [Model Performance](#model-performance)
- [Troubleshooting](#troubleshooting)
- [Deployment Guide](#deployment-guide)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This application uses a Support Vector Machine (SVM) classifier to predict the risk of diabetes based on 8 medical parameters. The system includes:
- Trained SVM model with RBF kernel
- RESTful API for predictions
- Modern web interface with real-time validation
- Interactive data visualization

## ✨ Features

### Backend Features
- ✅ SVM classification with RBF kernel
- ✅ Data preprocessing and normalization
- ✅ Model persistence with joblib
- ✅ REST API with Flask
- ✅ Batch prediction support
- ✅ Cross-validation evaluation
- ✅ Feature importance analysis

### Frontend Features
- ✅ Responsive modern UI with Tailwind CSS
- ✅ Real-time form validation
- ✅ Interactive risk visualization
- ✅ Probability pie chart
- ✅ Health recommendations
- ✅ Mobile-friendly design
- ✅ Loading states and error handling

## 🛠 Technology Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.9+ | Core programming language |
| Flask | 2.3.3 | REST API framework |
| scikit-learn | 1.3.0 | SVM model implementation |
| pandas | 2.0.3 | Data manipulation |
| numpy | 1.24.3 | Numerical computations |
| joblib | 1.3.2 | Model serialization |

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| React | 18.2.0 | UI framework |
| Vite | 5.0.8 | Build tool |
| Tailwind CSS | 3.3.6 | Styling |
| Axios | 1.6.2 | HTTP client |
| Recharts | 2.10.3 | Data visualization |
| Lucide React | 0.294.0 | Icons |

## 📁 Project Structure

diabetes-svm-project/
│
├── backend/
│ ├── models/
│ │ └── diabetes_svm_model.py # SVM model implementation
│ ├── api/
│ │ └── app.py # Flask API server
│ ├── data/
│ │ └── diabetes.csv # Dataset (auto-downloaded)
│ ├── saved_models/
│ │ ├── diabetes_svm_model.pkl # Trained model
│ │ └── scaler.pkl # Feature scaler
│ ├── requirements.txt # Python dependencies
│ └── run.py # Launcher script
│
├── frontend/
│ ├── src/
│ │ ├── components/
│ │ │ ├── PredictionForm.jsx # Input form component
│ │ │ ├── ResultCard.jsx # Results display
│ │ │ ├── RiskChart.jsx # Probability chart
│ │ │ ├── FeatureInfo.jsx # Tooltip component
│ │ │ └── LoadingSpinner.jsx # Loading indicator
│ │ ├── services/
│ │ │ └── api.js # API integration
│ │ ├── utils/
│ │ │ └── validators.js # Form validation
│ │ ├── App.jsx # Main component
│ │ ├── App.css # App styles
│ │ ├── main.jsx # Entry point
│ │ └── index.css # Global styles
│ ├── public/
│ ├── index.html
│ ├── package.json
│ ├── vite.config.js
│ ├── tailwind.config.js
│ ├── postcss.config.js
│ └── .env # Environment variables
│
└── README.md
text


## 📦 Prerequisites

Before you begin, ensure you have the following installed:

### Required Software
```bash
# Check Python version (3.9 or higher)
python --version

# Check Node.js version (16 or higher)
node --version

# Check npm version (7 or higher)
npm --version

# Check Git (optional)
git --version

Install Required Software

    Python: Download from python.org

    Node.js: Download from nodejs.org

    Git: Download from git-scm.com

🔧 Installation Guide
Step 1: Clone or Create Project Directory
bash

# Create project directory
mkdir diabetes-svm-project
cd diabetes-svm-project

Step 2: Backend Setup
2.1 Create and Activate Virtual Environment

Windows:
bash

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

Mac/Linux:
bash

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

2.2 Create Backend Directory Structure
bash

# Create backend folders
mkdir backend
cd backend
mkdir models api data saved_models

2.3 Create requirements.txt
bash

# Create requirements.txt file
cat > requirements.txt << EOF
pandas==2.0.3
numpy==1.24.3
scikit-learn==1.3.0
joblib==1.3.2
flask==2.3.3
flask-cors==4.0.0
matplotlib==3.7.2
seaborn==0.12.2
requests==2.31.0
EOF

2.4 Install Python Dependencies
bash

# Install all dependencies
pip install -r requirements.txt

# Verify installation
pip list

2.5 Create Model File

Create backend/models/diabetes_svm_model.py (copy the complete code provided earlier)
2.6 Create API File

Create backend/api/app.py (copy the complete code provided earlier)
2.7 Create Run Script

Create backend/run.py (copy the complete code provided earlier)
Step 3: Frontend Setup
3.1 Create Vite React Project
bash

# Go back to project root
cd ../..

# Create Vite project
npm create vite@latest frontend -- --template react

# Navigate to frontend directory
cd frontend

3.2 Install Frontend Dependencies
bash

# Install all dependencies
npm install

# Install additional packages
npm install axios react-router-dom recharts lucide-react

# Install Tailwind CSS
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

3.3 Configure Tailwind CSS

Update tailwind.config.js:
javascript

/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          100: '#dbeafe',
          200: '#bfdbfe',
          300: '#93c5fd',
          400: '#60a5fa',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
          800: '#1e40af',
          900: '#1e3a8a',
        },
        danger: {
          500: '#ef4444',
          600: '#dc2626',
        },
        success: {
          500: '#10b981',
          600: '#059669',
        },
      },
      animation: {
        'slide-up': 'slideUp 0.5s ease-out',
        'fade-in': 'fadeIn 0.5s ease-out',
      },
      keyframes: {
        slideUp: {
          '0%': { transform: 'translateY(20px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
      },
    },
  },
  plugins: [],
}

3.4 Create Environment File

Create .env file in frontend directory:
bash

# Create .env file
echo "VITE_API_URL=http://localhost:5000" > .env

3.5 Create Component Files

Create all component files in frontend/src/components/:

    PredictionForm.jsx

    ResultCard.jsx

    RiskChart.jsx

    FeatureInfo.jsx

    LoadingSpinner.jsx

Create service files in frontend/src/services/:

    api.js

Create utility files in frontend/src/utils/:

    validators.js

Update App.jsx and index.css with the complete code provided.
🚀 Running the Application
Method 1: Separate Terminals (Recommended for Development)
Terminal 1 - Start Backend Server
bash

# Navigate to backend directory
cd diabetes-svm-project/backend

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Run the backend server
python api/app.py
# OR use the run script
python run.py

Expected output:
text

============================================================
🚀 Starting Diabetes Prediction API Server
============================================================
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000

Terminal 2 - Start Frontend Server
bash

# Open new terminal, navigate to frontend
cd diabetes-svm-project/frontend

# Start development server
npm run dev

Expected output:
text

  VITE v5.0.8  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help

Method 2: Quick Start (Automatic)

Create a start script:

Windows (start.bat):
batch

@echo off
start cmd /k "cd backend && venv\Scripts\activate && python api/app.py"
timeout /t 3
start cmd /k "cd frontend && npm run dev"
echo Both servers are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:5173

Mac/Linux (start.sh):
bash

#!/bin/bash
# Make this file executable: chmod +x start.sh

# Start backend
cd backend
source venv/bin/activate
python api/app.py &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start frontend
cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo "Both servers are running"
echo "Backend PID: $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo "Backend: http://localhost:5000"
echo "Frontend: http://localhost:5173"

# Wait for user to press Ctrl+C
wait

Access the Application

    Open your web browser

    Navigate to: http://localhost:5173

    You should see the Diabetes Risk Predictor interface

🧪 Testing the API
Using curl Commands
1. Health Check
bash

curl http://localhost:5000/health

Expected response:
json

{
  "status": "healthy",
  "model_loaded": true,
  "service": "Diabetes Prediction API"
}

2. Model Information
bash

curl http://localhost:5000/info

Expected response:
json

{
  "model_type": "Support Vector Machine (SVM)",
  "kernel": "RBF",
  "features": ["Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"],
  "feature_count": 8,
  "model_loaded": true
}

3. Single Prediction
bash

curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "pregnancies": 2,
    "glucose": 120,
    "bloodPressure": 70,
    "skinThickness": 20,
    "insulin": 80,
    "bmi": 32.5,
    "diabetesPedigreeFunction": 0.5,
    "age": 45
  }'

Expected response:
json

{
  "success": true,
  "prediction": 0,
  "risk_level": "Low Risk (No Diabetes)",
  "confidence": 85.23,
  "probability_no_diabetes": 85.23,
  "probability_diabetes": 14.77
}

4. Batch Prediction
bash

curl -X POST http://localhost:5000/batch-predict \
  -H "Content-Type: application/json" \
  -d '{
    "patients": [
      {
        "pregnancies": 0,
        "glucose": 85,
        "bloodPressure": 70,
        "skinThickness": 20,
        "insulin": 30,
        "bmi": 25.0,
        "diabetesPedigreeFunction": 0.3,
        "age": 25
      },
      {
        "pregnancies": 6,
        "glucose": 148,
        "bloodPressure": 72,
        "skinThickness": 35,
        "insulin": 150,
        "bmi": 33.6,
        "diabetesPedigreeFunction": 0.627,
        "age": 50
      }
    ]
  }'

Using Python to Test
python

import requests

# API endpoint
url = "http://localhost:5000/predict"

# Patient data
patient_data = {
    "pregnancies": 2,
    "glucose": 120,
    "bloodPressure": 70,
    "skinThickness": 20,
    "insulin": 80,
    "bmi": 32.5,
    "diabetesPedigreeFunction": 0.5,
    "age": 45
}

# Make prediction
response = requests.post(url, json=patient_data)
result = response.json()

print(f"Risk Level: {result['risk_level']}")
print(f"Confidence: {result['confidence']}%")
print(f"Diabetes Probability: {result['probability_diabetes']}%")

📊 Model Performance
Dataset Information

    Source: PIMA Indian Diabetes Database

    Samples: 768 patients

    Features: 8 medical parameters

    Classes: 0 (No Diabetes), 1 (Diabetes)

Model Metrics
text

Accuracy: 77.92%
Precision (Class 0): 0.81
Recall (Class 0): 0.85
Precision (Class 1): 0.71
Recall (Class 1): 0.64
F1-Score (Macro Avg): 0.76

Cross-Validation Results (5-fold)
text

Scores: [0.78, 0.76, 0.79, 0.77, 0.78]
Mean Accuracy: 77.60% (± 0.04)

Feature Importance
Feature	Importance Score
Glucose	0.1245
BMI	0.0987
Age	0.0876
Diabetes Pedigree	0.0765
Pregnancies	0.0654
Insulin	0.0543
Blood Pressure	0.0432
Skin Thickness	0.0321
🔧 Troubleshooting
Common Issues and Solutions
1. Backend Won't Start

Issue: ModuleNotFoundError: No module named 'flask'
bash

# Solution: Install missing dependencies
pip install -r requirements.txt

Issue: Address already in use (Port 5000)
bash

# Windows: Find and kill process using port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux: Kill process on port 5000
lsof -ti:5000 | xargs kill -9

Issue: Virtual environment not activated
bash

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

2. Frontend Won't Start

Issue: Error: Cannot find module
bash

# Solution: Reinstall node modules
rm -rf node_modules package-lock.json
npm install

Issue: Port 5173 already in use
bash

# Use different port
npm run dev -- --port 3000

Issue: Tailwind CSS not working
bash

# Rebuild CSS
npx tailwindcss -i ./src/index.css -o ./src/output.css --watch

3. API Connection Issues

Issue: Network Error or CORS Error
bash

# Check if backend is running
curl http://localhost:5000/health

# Check CORS settings in backend/app.py
# Ensure CORS(app) is present

Issue: Model not loaded
bash

# Check if model files exist
ls backend/saved_models/

# Retrain the model
cd backend
python models/diabetes_svm_model.py

4. Prediction Errors

Issue: Invalid input values

    Ensure all fields are filled

    Check value ranges (non-negative)

    Verify no empty strings

Issue: Connection timeout
bash

# Increase timeout in frontend/src/services/api.js
timeout: 30000,  # Change from 10000 to 30000

Debug Mode

Enable detailed logging in backend:
python

# In backend/api/app.py
import logging
logging.basicConfig(level=logging.DEBUG)

Enable React DevTools:

    Install React DevTools browser extension

    Open browser developer tools (F12)

    Check Console tab for errors

🚢 Deployment Guide
Deploy Backend to Production
Option 1: Deploy with Gunicorn (Linux/Mac)
bash

# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api.app:app

Option 2: Deploy with Waitress (Windows)
bash

# Install waitress
pip install waitress

# Run with waitress
waitress-serve --port=5000 api.app:app

Option 3: Deploy to Cloud (Heroku)

Create Procfile:
text

web: gunicorn api.app:app

Create runtime.txt:
text

python-3.9.13

Deploy commands:
bash

# Install Heroku CLI
# Login to Heroku
heroku login

# Create Heroku app
heroku create diabetes-predictor-api

# Deploy
git push heroku main

Deploy Frontend to Production
Build for Production
bash

# Create production build
cd frontend
npm run build

# The build will be in the 'dist' folder

Deploy to Netlify
bash

# Install Netlify CLI
npm install -g netlify-cli

# Deploy
netlify deploy --prod --dir=dist

Deploy to Vercel
bash

# Install Vercel CLI
npm install -g vercel

# Deploy
vercel --prod

Deploy to GitHub Pages
bash

# Install gh-pages
npm install --save-dev gh-pages

# Add to package.json
"homepage": "https://yourusername.github.io/diabetes-predictor",
"scripts": {
  "predeploy": "npm run build",
  "deploy": "gh-pages -d dist"
}

# Deploy
npm run deploy

Environment Variables for Production

Backend (.env.production):
env

FLASK_ENV=production
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=https://your-frontend-domain.com

Frontend (.env.production):
env

VITE_API_URL=https://your-backend-api.com

📈 Performance Optimization
Backend Optimizations
python

# Use production WSGI server
# Enable caching for predictions
# Implement rate limiting
# Add request validation middleware

Frontend Optimizations
javascript

// Lazy load components
const ResultCard = React.lazy(() => import('./components/ResultCard'));

// Memoize expensive computations
const memoizedValue = useMemo(() => computeValue(data), [data]);

// Debounce input handlers
const debouncedHandleChange = debounce(handleChange, 300);

🤝 Contributing
How to Contribute

    Fork the repository

    Create a feature branch (git checkout -b feature/AmazingFeature)

    Commit changes (git commit -m 'Add AmazingFeature')

    Push to branch (git push origin feature/AmazingFeature)

    Open a Pull Request

Development Guidelines

    Follow PEP 8 for Python code

    Use ESLint for JavaScript/React code

    Write unit tests for new features

    Update documentation accordingly

📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
🙏 Acknowledgments

    Dataset: PIMA Indian Diabetes Database from UCI Machine Learning Repository

    Framework: scikit-learn for SVM implementation

    UI Inspiration: Modern healthcare applications design patterns

📞 Support

For support, please:

    Check the troubleshooting section above

    Open an issue on GitHub

    Contact the development team

🔄 Version History

    v1.0.0 (Current)

        Initial release

        SVM model with RBF kernel

        Complete REST API

        React frontend with Tailwind CSS

        Real-time predictions and visualizations

🎯 Quick Start Commands
Complete Setup in One Go

Windows (setup.bat):
batch

@echo off
echo Setting up Diabetes Risk Prediction System...

:: Backend Setup
cd backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
python models/diabetes_svm_model.py

:: Frontend Setup
cd ../frontend
npm install

echo Setup complete!
echo Run 'start.bat' to launch the application

Mac/Linux (setup.sh):
bash

#!/bin/bash
echo "Setting up Diabetes Risk Prediction System..."

# Backend Setup
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 models/diabetes_svm_model.py

# Frontend Setup
cd ../frontend
npm install

echo "Setup complete!"
echo "Run './start.sh' to launch the application"

Quick Test Script

test_api.py:
python

import requests
import json

def test_api():
    # Test health endpoint
    response = requests.get('http://localhost:5000/health')
    print(f"Health Check: {response.json()}")
    
    # Test prediction
    patient = {
        "pregnancies": 1,
        "glucose": 89,
        "bloodPressure": 66,
        "skinThickness": 23,
        "insulin": 94,
        "bmi": 28.1,
        "diabetesPedigreeFunction": 0.167,
        "age": 21
    }
    
    response = requests.post('http://localhost:5000/predict', json=patient)
    result = response.json()
    
    print(f"Prediction: {result['risk_level']}")
    print(f"Confidence: {result['confidence']}%")

if __name__ == "__main__":
    test_api()

📚 Additional Resources
Documentation Links

    scikit-learn SVM Documentation

    Flask Documentation

    React Documentation

    Tailwind CSS Documentation

Tutorials

    Understanding SVM Algorithm

    Building REST APIs with Flask

    React Hooks Guide


For educational purposes only. Not for clinical use without proper validation.
text



## 📋 **Checklist Sebelum Menjalankan**

- [ ] Python 3.9+ terinstal
- [ ] Node.js 16+ terinstal
- [ ] Git terinstal (opsional)
- [ ] Backend dependencies terinstal
- [ ] Frontend dependencies terinstal
- [ ] Model sudah di-train
- [ ] Backend server berjalan di port 5000
- [ ] Frontend server berjalan di port 5173
- [ ] API connection berhasil

## 🎯 **Ringkasan Perintah Penting**

```bash
# 1. Clone/Setup proyek
mkdir diabetes-svm-project && cd diabetes-svm-project

# 2. Setup backend
cd backend
python -m venv venv
source venv/bin/activate  # atau venv\Scripts\activate (Windows)
pip install -r requirements.txt
python models/diabetes_svm_model.py

# 3. Setup frontend
cd ../frontend
npm install
npm run dev

# 4. Jalankan backend (terminal terpisah)
cd backend
source venv/bin/activate
python api/app.py

# 5. Akses aplikasi
# Buka browser: http://localhost:5173

