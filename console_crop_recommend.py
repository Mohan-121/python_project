import pandas as pd
import pickle
import sqlite3
from datetime import datetime

# Load model
with open('model/knn_crop_model.pkl', 'rb') as f: model = pickle.load(f)
with open('model/scaler.pkl', 'rb') as f: scaler = pickle.load(f)
with open('model/label_encoder.pkl', 'rb') as f: le = pickle.load(f)

DB_FILE = "crop_history.db"
MAX_HISTORY = 10

def init_db():
    conn = sqlite3.connect(DB_FILE)
    conn.execute('''CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY, timestamp TEXT, N REAL, P REAL, K REAL,
        temperature REAL, humidity REAL, ph REAL, rainfall REAL,
        best_crop TEXT, top3 TEXT)''')
    conn.commit()
    conn.close()

def save_prediction(data, best_crop, top3_str):
    conn = sqlite3.connect(DB_FILE)
    conn.execute('''INSERT INTO predictions VALUES (NULL,?,?,?,?,?,?,?,?,?,?)''',
                 (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), *data, best_crop, top3_str))
    conn.commit()
    conn.close()

init_db()

print("🌾 AGROPREDICT")
while True:
    print("\n" + "="*60)
    N = float(input("Nitrogen (N) [90]: ") or 90)
    P = float(input("Phosphorus (P) [42]: ") or 42)
    K = float(input("Potassium (K) [43]: ") or 43)
    temp = float(input("Temperature (°C) [20.8]: ") or 20.8)
    hum = float(input("Humidity (%) [82]: ") or 82)
    ph = float(input("pH [6.5]: ") or 6.5)
    rain = float(input("Rainfall (mm) [202.9]: ") or 202.9)

    X = pd.DataFrame([[N,P,K,temp,hum,ph,rain]], columns=['N','P','K','temperature','humidity','ph','rainfall'])
    X_scaled = scaler.transform(X)
    probs = model.predict_proba(X_scaled)[0]

    pairs = sorted(zip(le.classes_, probs), key=lambda x: x[1], reverse=True)
    best = pairs[0][0]
    top3 = ", ".join([f"{c} ({p*100:.1f}%)" for c,p in pairs[:3]])

    save_prediction((N,P,K,temp,hum,ph,rain), best, top3)

    print(f"\n🎯 BEST CROP: {best}")
    print("Top 5:")
    for i, (crop, prob) in enumerate(pairs[:5], 1):
        print(f"  {i}. {crop} → {prob*100:.2f}%")

    print("\nRecent History:")
    df = pd.read_sql_query("SELECT timestamp, best_crop, top3 FROM predictions ORDER BY id DESC LIMIT 5", sqlite3.connect(DB_FILE))
    print(df.to_string(index=False))

    if input("\nAnother prediction? (y/n): ").lower() != 'y':
        break