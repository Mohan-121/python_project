# console_crop_recommend.py
# Matches the logic & database schema of the Flask version

import pandas as pd
import pickle
import sqlite3
from datetime import datetime

# ────────────────────────────────────────────────
# Configuration - same as Flask version
# ────────────────────────────────────────────────
MODEL_PATHS = {
    'model':   'model/knn_crop_model.pkl',
    'scaler':  'model/scaler.pkl',
    'le':      'model/label_encoder.pkl'
}

DB_FILE = "crop_history.db"
MAX_HISTORY = 10

# ────────────────────────────────────────────────
# Load model artifacts
# ────────────────────────────────────────────────
try:
    with open(MODEL_PATHS['model'], 'rb') as f:
        model = pickle.load(f)
    with open(MODEL_PATHS['scaler'], 'rb') as f:
        scaler = pickle.load(f)
    with open(MODEL_PATHS['le'], 'rb') as f:
        le = pickle.load(f)
    print("Model, scaler and label encoder loaded successfully.\n")
except FileNotFoundError as e:
    print(f"ERROR: Cannot find model file → {e}")
    print("Please run the training script first to generate the .pkl files.")
    exit(1)
except Exception as e:
    print(f"Error loading models: {e}")
    exit(1)

# ────────────────────────────────────────────────
# Database functions (identical to Flask version)
# ────────────────────────────────────────────────
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            N REAL, P REAL, K REAL,
            temperature REAL, humidity REAL,
            ph REAL, rainfall REAL,
            best_crop TEXT,
            top3 TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_prediction(data_tuple, best_crop, top3_str):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        INSERT INTO predictions
        (timestamp, N, P, K, temperature, humidity, ph, rainfall, best_crop, top3)
        VALUES (?,?,?,?,?,?,?,?,?,?)
    ''', (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), *data_tuple, best_crop, top3_str))

    c.execute("SELECT COUNT(*) FROM predictions")
    count = c.fetchone()[0]
    if count > MAX_HISTORY:
        c.execute(f"DELETE FROM predictions WHERE id NOT IN (SELECT id FROM predictions ORDER BY id DESC LIMIT {MAX_HISTORY})")

    conn.commit()
    conn.close()

def get_recent_predictions():
    conn = sqlite3.connect(DB_FILE)
    df = pd.read_sql_query(
        "SELECT * FROM predictions ORDER BY id DESC LIMIT ?",
        conn, params=(MAX_HISTORY,)
    )
    conn.close()
    return df

# ────────────────────────────────────────────────
# Main program
# ────────────────────────────────────────────────
def main():
    init_db()
    print("=" * 60)
    print(" CROP RECOMMENDATION SYSTEM  (console version)")
    print(" Uses same model & database as the Flask web app")
    print("=" * 60)

    while True:
        print("\nEnter soil & weather values (press Enter to use default):")
        print("-" * 50)

        try:
            N = float(input("Nitrogen (N)         [90]   : ") or 90)
            P = float(input("Phosphorus (P)       [42]   : ") or 42)
            K = float(input("Potassium (K)        [43]   : ") or 43)
            temp = float(input("Temperature (°C)     [20.8] : ") or 20.8)
            hum = float(input("Humidity (%)         [82]   : ") or 82)
            ph_val = float(input("pH                   [6.5]  : ") or 6.5)
            rain = float(input("Rainfall (mm)        [202.9]: ") or 202.9)

            # Prepare input
            X = pd.DataFrame([[N, P, K, temp, hum, ph_val, rain]],
                             columns=['N','P','K','temperature','humidity','ph','rainfall'])

            X_scaled = scaler.transform(X)
            probs = model.predict_proba(X_scaled)[0]

            # Rank
            pairs = list(zip(le.classes_, probs))
            pairs.sort(key=lambda x: x[1], reverse=True)

            best_crop = pairs[0][0]
            top5 = pairs[:5]
            top3_str = ", ".join(f"{name} ({p*100:.1f}%)" for name, p in pairs[:3])

            # Save
            data_row = (N, P, K, temp, hum, ph_val, rain)
            save_prediction(data_row, best_crop, top3_str)

            # Show result
            print("\n" + "="*60)
            print(f"Recommended crop : {best_crop}")
            print(f"Top confidence   : {pairs[0][1]*100:.1f}%")
            print("\nTop 5 recommendations:")
            for i, (crop, prob) in enumerate(top5, 1):
                print(f"  {i}. {crop:12}  {prob*100:5.1f}%")
            print("="*60)

            # Show recent history
            recent = get_recent_predictions()
            if not recent.empty:
                print("\nRecent predictions (last few):")
                print(recent[['timestamp', 'best_crop', 'top3']].to_string(index=False))
            else:
                print("\nNo previous predictions yet.")

        except ValueError:
            print("\nInvalid number entered. Please try again.\n")
            continue
        except Exception as e:
            print(f"\nError during prediction: {e}\n")
            continue

        again = input("\nAnother prediction? (y/n): ").strip().lower()
        if again != 'y':
            print("\nGoodbye.\n")
            break

if __name__ == "__main__":
    main()