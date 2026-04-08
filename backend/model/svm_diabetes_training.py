# import library yang diperlukan
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score
import joblib
import warnings
import time
import os

warnings.filterwarnings('ignore')

# Catat waktu mulai
start_time = time.time()

print("="*60)
print("PROGRAM KLASIFIKASI DIABETES DENGAN SVM")
print("="*60)

# ============================================
# 1. MEMBACA DATA
# ============================================

def load_and_prepare_data(file_path='diabetes.csv'):
    """
    Membaca CSV dengan delimiter semicolon
    """
    try:
        # Baca CSV dengan delimiter semicolon
        df = pd.read_csv(file_path, delimiter=';')
        print("✅ Data berhasil dimuat")
        
        # Bersihkan nama kolom
        df.columns = df.columns.str.strip()
        
        # Konversi kolom numerik
        numeric_columns = ['age', 'hypertension', 'heart_disease', 'bmi', 
                          'HbA1c_level', 'blood_glucose_level', 'diabetes']
        
        for col in numeric_columns:
            if col in df.columns:
                df[col] = df[col].astype(str).str.replace(',', '.')
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        # Hapus baris dengan nilai null
        before = len(df)
        df = df.dropna()
        after = len(df)
        print(f"✅ Menghapus {before - after} baris dengan nilai null")
        print(f"✅ Jumlah data setelah cleaning: {after} baris")
        
        return df
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

# Load data
df = load_and_prepare_data('diabetes.csv')

if df is None:
    print("Gagal memuat data. Program berhenti.")
    exit()

print("\n--- 5 Data Pertama ---")
print(df.head())

print(f"\n--- Distribusi Label Diabetes ---")
print(df['diabetes'].value_counts())
print(f"Persentase diabetes: {df['diabetes'].mean()*100:.2f}%")

# ============================================
# 2. PREPROCESSING
# ============================================

print("\n" + "="*60)
print("PREPROCESSING DATA")
print("="*60)

# Pisahkan fitur dan target
X = df.drop('diabetes', axis=1)
y = df['diabetes']

# Encode categorical variables
categorical_columns = X.select_dtypes(include=['object']).columns
label_encoders = {}

for col in categorical_columns:
    le = LabelEncoder()
    X[col] = X[col].astype(str)
    X[col] = le.fit_transform(X[col])
    label_encoders[col] = le
    print(f"✓ Encoding {col}: {dict(zip(le.classes_, range(len(le.classes_))))}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Standardisasi (PENTING untuk SVM)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"✓ Training set: {X_train_scaled.shape}")
print(f"✓ Test set: {X_test_scaled.shape}")

# ============================================
# 3. TRAINING SVM MODEL
# ============================================

print("\n" + "="*60)
print("TRAINING SVM MODEL")
print("="*60)

# Untuk dataset besar, gunakan subset untuk tuning
n_samples = len(X_train)
print(f"📌 Jumlah sampel training: {n_samples}")

if n_samples > 20000:
    print("⚠️ Dataset besar, menggunakan subset 20% untuk hyperparameter tuning...")
    sample_size = min(10000, n_samples)
    np.random.seed(42)
    indices = np.random.choice(n_samples, sample_size, replace=False)
    X_train_sample = X_train_scaled[indices]
    y_train_sample = y_train.iloc[indices] if isinstance(y_train, pd.Series) else y_train[indices]
    print(f"   Menggunakan {sample_size} sampel untuk tuning")
else:
    X_train_sample = X_train_scaled
    y_train_sample = y_train

# Parameter grid untuk SVM
param_grid = {
    'C': [0.1, 1, 10],
    'kernel': ['rbf'],
    'gamma': ['scale']
}

print("🔄 Melakukan hyperparameter tuning dengan GridSearchCV...")
from sklearn.model_selection import GridSearchCV

svm = SVC(random_state=42, probability=True, class_weight='balanced')

grid_search = GridSearchCV(
    estimator=svm,
    param_grid=param_grid,
    cv=3,
    scoring='accuracy',
    n_jobs=-1,
    verbose=1
)

grid_search.fit(X_train_sample, y_train_sample)

print(f"\n✅ Parameter terbaik: {grid_search.best_params_}")
print(f"✅ Best cross-validation score: {grid_search.best_score_:.4f}")

# Training model dengan parameter terbaik pada seluruh data
print("\n🔄 Training SVM dengan seluruh data training...")
print("   (Ini mungkin memakan waktu beberapa menit untuk 100.000 data)")

start_train = time.time()
best_svm = grid_search.best_estimator_
best_svm.fit(X_train_scaled, y_train)
training_time = time.time() - start_train

print(f"✅ Training selesai dalam {training_time:.2f} detik")

# ============================================
# 4. EVALUASI MODEL
# ============================================

print("\n" + "="*60)
print("EVALUASI MODEL")
print("="*60)

# Prediksi
y_pred = best_svm.predict(X_test_scaled)
y_pred_proba = best_svm.predict_proba(X_test_scaled)[:, 1]

# Metrics
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

print(f"\n📊 Performance:")
print(f"  Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
print(f"  F1-Score: {f1:.4f}")

print("\n📋 Classification Report:")
print(classification_report(y_test, y_pred, target_names=['Non-Diabetes', 'Diabetes']))

print("\n📊 Confusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(cm)

# Hitung metrik tambahan
tn, fp, fn, tp = cm.ravel()
sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
precision = tp / (tp + fp) if (tp + fp) > 0 else 0

print(f"\n📈 Detail Metrik:")
print(f"  Sensitivity (Recall): {sensitivity:.4f}")
print(f"  Specificity: {specificity:.4f}")
print(f"  Precision: {precision:.4f}")

# ============================================
# 5. MENYIMPAN MODEL SVM
# ============================================

print("\n" + "="*60)
print("MENYIMPAN MODEL SVM")
print("="*60)

# Simpan model
try:
    joblib.dump(best_svm, 'svm_diabetes_model.pkl')
    print("✅ Model SVM disimpan: svm_diabetes_model.pkl")
except Exception as e:
    print(f"⚠️ Error: {e}")
    joblib.dump(best_svm, 'svm_diabetes_model.pkl', protocol=2)
    print("✅ Model SVM disimpan dengan protocol=2")

# Simpan scaler
try:
    joblib.dump(scaler, 'scaler.pkl')
    print("✅ Scaler disimpan: scaler.pkl")
except Exception as e:
    print(f"⚠️ Error simpan scaler: {e}")

# Simpan label encoders (simpan sebagai dictionary biasa)
encoders_for_saving = {}
for col, le in label_encoders.items():
    encoders_for_saving[col] = {
        'classes': list(le.classes_),
        'mapping': {cls: idx for idx, cls in enumerate(le.classes_)}
    }

try:
    joblib.dump(encoders_for_saving, 'label_encoders.pkl')
    print("✅ Label encoders disimpan: label_encoders.pkl")
except Exception as e:
    print(f"⚠️ Error simpan encoders: {e}")

# Simpan feature names
feature_list = list(X.columns)
try:
    joblib.dump(feature_list, 'feature_names.pkl')
    print("✅ Feature names disimpan: feature_names.pkl")
except Exception as e:
    print(f"⚠️ Error simpan feature names: {e}")

# Simpan informasi model
model_info = {
    'model_type': 'SVM',
    'best_params': grid_search.best_params_,
    'training_time': training_time,
    'accuracy': accuracy,
    'f1_score': f1,
    'sensitivity': sensitivity,
    'specificity': specificity,
    'precision': precision,
    'n_features': len(feature_list),
    'n_train_samples': len(X_train),
    'n_test_samples': len(X_test)
}

try:
    joblib.dump(model_info, 'model_info.pkl')
    print("✅ Model info disimpan: model_info.pkl")
except Exception as e:
    print(f"⚠️ Error simpan info: {e}")

# ============================================
# 6. FUNGSI PREDIKSI DENGAN SVM
# ============================================

def predict_diabetes(input_data):
    """
    Prediksi diabetes dari data baru menggunakan SVM
    """
    try:
        # Load semua komponen
        model = joblib.load('svm_diabetes_model.pkl')
        scaler = joblib.load('scaler.pkl')
        encoders = joblib.load('label_encoders.pkl')
        features = joblib.load('feature_names.pkl')
        
        # Konversi ke DataFrame
        input_df = pd.DataFrame([input_data])
        
        # Encode categorical variables
        for col in encoders:
            if col in input_df.columns:
                mapping = encoders[col]['mapping']
                input_df[col] = input_df[col].astype(str)
                # Handle unknown categories
                input_df[col] = input_df[col].apply(
                    lambda x: mapping.get(x, 0)
                )
        
        # Urutkan kolom
        input_df = input_df[features]
        
        # Standardisasi
        input_scaled = scaler.transform(input_df)
        
        # Prediksi
        prediction = model.predict(input_scaled)[0]
        probability = model.predict_proba(input_scaled)[0][1]
        
        return prediction, probability
        
    except Exception as e:
        print(f"Error dalam prediksi: {e}")
        return None, None

# ============================================
# 7. TEST PREDIKSI
# ============================================

print("\n" + "="*60)
print("TEST PREDIKSI DENGAN SVM")
print("="*60)

# Contoh data pasien
test_cases = [
    {
        'name': 'Pasien Risiko Tinggi',
        'data': {
            'gender': 'Female',
            'age': 55,
            'hypertension': 1,
            'heart_disease': 0,
            'smoking_history': 'never',
            'bmi': 32.5,
            'HbA1c_level': 7.2,
            'blood_glucose_level': 180
        }
    },
    {
        'name': 'Pasien Sehat',
        'data': {
            'gender': 'Male',
            'age': 30,
            'hypertension': 0,
            'heart_disease': 0,
            'smoking_history': 'never',
            'bmi': 22.0,
            'HbA1c_level': 5.2,
            'blood_glucose_level': 90
        }
    },
    {
        'name': 'Pasien Risiko Sedang',
        'data': {
            'gender': 'Male',
            'age': 45,
            'hypertension': 1,
            'heart_disease': 0,
            'smoking_history': 'former',
            'bmi': 27.5,
            'HbA1c_level': 6.1,
            'blood_glucose_level': 140
        }
    }
]

for test in test_cases:
    pred, prob = predict_diabetes(test['data'])
    
    if pred is not None:
        status = "🔴 DIABETES" if pred == 1 else "🟢 NON-DIABETES"
        risiko = ""
        if prob < 0.3:
            risiko = "(Risiko Rendah)"
        elif prob < 0.7:
            risiko = "(Risiko Sedang)"
        else:
            risiko = "(Risiko Tinggi)"
        
        print(f"\n📊 {test['name']}:")
        print(f"   Hasil: {status} {risiko}")
        print(f"   Probabilitas: {prob:.2%}")

# ============================================
# 8. VERIFIKASI FILE
# ============================================

print("\n" + "="*60)
print("VERIFIKASI FILE")
print("="*60)

files_to_check = ['svm_diabetes_model.pkl', 'scaler.pkl', 'label_encoders.pkl', 'feature_names.pkl', 'model_info.pkl']

for file in files_to_check:
    if os.path.exists(file):
        size = os.path.getsize(file) / 1024  # KB
        print(f"✅ {file} ({size:.1f} KB)")
    else:
        print(f"❌ {file} - TIDAK DITEMUKAN")

print("\n" + "="*60)
print("✅ SEMUA PROSES SELESAI!")
print(f"⏱️ Total waktu: {time.time() - start_time:.2f} detik")
print("="*60)

# ============================================
# 9. CARA PENGGUNAAN UNTUK WEB
# ============================================

print("\n📘 Cara menggunakan model SVM di aplikasi web:")
print("""
# app.py (untuk Flask/FastAPI/Streamlit)
import joblib
import pandas as pd
import numpy as np

# Load semua komponen saat startup
model = joblib.load('svm_diabetes_model.pkl')
scaler = joblib.load('scaler.pkl')
encoders = joblib.load('label_encoders.pkl')
features = joblib.load('feature_names.pkl')

def predict_diabetes(data_dict):
    '''
    data_dict: dictionary dengan keys:
        gender, age, hypertension, heart_disease, 
        smoking_history, bmi, HbA1c_level, blood_glucose_level
    '''
    # Konversi ke DataFrame
    df = pd.DataFrame([data_dict])
    
    # Encode categorical variables
    for col in encoders:
        if col in df.columns:
            mapping = encoders[col]['mapping']
            df[col] = df[col].astype(str)
            df[col] = df[col].map(lambda x: mapping.get(x, 0))
    
    # Urutkan kolom sesuai feature names
    df = df[features]
    
    # Standardisasi
    scaled = scaler.transform(df)
    
    # Prediksi
    prediction = int(model.predict(scaled)[0])
    probability = float(model.predict_proba(scaled)[0][1])
    
    return {
        'diabetes': prediction,
        'status': 'Diabetes' if prediction == 1 else 'Non-Diabetes',
        'probability': round(probability * 100, 2),
        'risk_level': 'Tinggi' if probability > 0.7 else 'Sedang' if probability > 0.3 else 'Rendah'
    }

# Contoh penggunaan
if __name__ == '__main__':
    sample = {
        'gender': 'Female',
        'age': 55,
        'hypertension': 1,
        'heart_disease': 0,
        'smoking_history': 'never',
        'bmi': 32.5,
        'HbA1c_level': 7.2,
        'blood_glucose_level': 180
    }
    result = predict_diabetes(sample)
    print(result)
""")