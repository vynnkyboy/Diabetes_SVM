from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import numpy as np
import joblib
import os

print(f"Python version: {__import__('sys').version}")
print(f"NumPy version: {np.__version__}")

# Path ke model baru
MODEL_PATH = "model/svm_model_new.pkl"
SCALER_PATH = "model/scaler_new.pkl"
ENCODERS_PATH = "model/encoders_new.pkl"
FEATURES_PATH = "model/features_new.pkl"

# Global variables
model = None
scaler = None
encoders = None
features = None

class DiabetesInput(BaseModel):
    gender: str
    age: float
    hypertension: int
    heart_disease: int
    smoking_history: str
    bmi: float
    HbA1c_level: float
    blood_glucose_level: float

class DiabetesOutput(BaseModel):
    diabetes: int
    status: str
    probability: float
    risk_level: str
    message: str

app = FastAPI(title="Diabetes Prediction API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    global model, scaler, encoders, features
    
    print("\n" + "="*50)
    print("LOADING MODEL...")
    print("="*50)
    
    try:
        model = joblib.load(MODEL_PATH)
        print("✅ Model loaded")
        
        scaler = joblib.load(SCALER_PATH)
        print("✅ Scaler loaded")
        
        encoders = joblib.load(ENCODERS_PATH)
        print("✅ Encoders loaded")
        
        features = joblib.load(FEATURES_PATH)
        print(f"✅ Features loaded: {features}")
        
        print("\n✅ ALL MODELS LOADED SUCCESSFULLY!")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("="*50 + "\n")

@app.get("/")
async def root():
    return {"status": "running", "model_loaded": model is not None}

@app.post("/predict")
async def predict(data: DiabetesInput):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Convert to DataFrame
        input_df = pd.DataFrame([data.dict()])
        
        # Encode categorical
        for col in encoders:
            if col in input_df.columns:
                mapping = encoders[col]['mapping']
                input_df[col] = input_df[col].astype(str)
                input_df[col] = input_df[col].map(lambda x: mapping.get(x, 0))
        
        # Ensure correct order
        input_df = input_df[features]
        
        # Scale
        input_scaled = scaler.transform(input_df)
        
        # Predict
        pred = int(model.predict(input_scaled)[0])
        proba = float(model.predict_proba(input_scaled)[0][1])
        
        # Risk level
        if proba < 0.3:
            risk = "Rendah"
            msg = "✅ Risiko rendah. Tetap jaga kesehatan!"
        elif proba < 0.7:
            risk = "Sedang"
            msg = "⚠️ Risiko sedang. Konsultasi dengan dokter."
        else:
            risk = "Tinggi"
            msg = "🚨 Risiko tinggi. Segera periksa ke dokter!"
        
        return {
            "diabetes": pred,
            "status": "Diabetes" if pred == 1 else "Non-Diabetes",
            "probability": round(proba * 100, 2),
            "risk_level": risk,
            "message": msg
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)