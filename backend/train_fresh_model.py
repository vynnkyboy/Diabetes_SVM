import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.svm import SVC
import joblib
import os

print("="*60)
print("MEMBUAT MODEL BARU DENGAN PYTHON 3.9.11")
print("="*60)

# Cek versi
print(f"Python version: {__import__('sys').version}")
print(f"NumPy version: {np.__version__}")

# Baca data
print("\n📂 Membaca file diabetes.csv...")
df = pd.read_csv('../diabetes.csv', delimiter=';')
df.columns = df.columns.str.strip()
print(f"✅ Data loaded: {df.shape}")

# Konversi numerik
numeric_cols = ['age', 'hypertension', 'heart_disease', 'bmi', 'HbA1c_level', 'blood_glucose_level', 'diabetes']
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

df = df.dropna()
print(f"✅ After cleaning: {df.shape}")

# Pisahkan X dan y
X = df.drop('diabetes', axis=1)
y = df['diabetes']

# Encode categorical
categorical_cols = X.select_dtypes(include=['object']).columns
label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col].astype(str))
    label_encoders[col] = {
        'classes': le.classes_.tolist(),
        'mapping': {cls: i for i, cls in enumerate(le.classes_)}
    }
    print(f"✓ Encoded {col}: {dict(zip(le.classes_, range(len(le.classes_))))}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Standardisasi
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"\n📊 Training data: {X_train_scaled.shape}")
print(f"📊 Test data: {X_test_scaled.shape}")

# Train SVM
print("\n🔄 Training SVM...")
model = SVC(
    C=1.0,
    kernel='rbf',
    gamma='scale',
    probability=True,
    random_state=42,
    class_weight='balanced'
)

model.fit(X_train_scaled, y_train)
print("✅ Training selesai!")

# Evaluasi
y_pred = model.predict(X_test_scaled)
accuracy = (y_pred == y_test).mean()
print(f"\n📊 Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")

# Simpan model
print("\n📝 Menyimpan model...")
os.makedirs('model', exist_ok=True)

joblib.dump(model, 'model/svm_model_new.pkl')
joblib.dump(scaler, 'model/scaler_new.pkl')
joblib.dump(label_encoders, 'model/encoders_new.pkl')
joblib.dump(list(X.columns), 'model/features_new.pkl')

print("\n✅ MODEL BERHASIL DISIMPAN!")
print("File yang dibuat:")
print("  - model/svm_model_new.pkl")
print("  - model/scaler_new.pkl")
print("  - model/encoders_new.pkl")
print("  - model/features_new.pkl")
print("\n" + "="*60)