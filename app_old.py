from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import pandas as pd
import pickle
import sqlite3
from datetime import datetime
from crop_rotation import get_rotation_recommendations, get_current_and_next_season_crops, rank_rotational_recommendations, CROP_ROTATION_PATTERNS
from fertilizer_recommendations import get_fertilizer_recommendations

app = Flask(__name__)
app.secret_key = 'agro_secret_key'

# Load model
try:
    with open('model/knn_crop_model.pkl', 'rb') as f: model = pickle.load(f)
    with open('model/scaler.pkl', 'rb') as f: scaler = pickle.load(f)
    with open('model/label_encoder.pkl', 'rb') as f: le = pickle.load(f)
except Exception as e:
    print(f"Error loading model files: {e}")
    exit(1)

DB_FILE = "crop_history.db"

def init_db():
    """Initialize database with proper schema, handling migrations"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Check if table exists
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='predictions'")
    table_exists = cursor.fetchone()
    
    if not table_exists:
        # Create new table with all columns
        cursor.execute('''CREATE TABLE predictions (
            id INTEGER PRIMARY KEY, timestamp TEXT, N REAL, P REAL, K REAL,
            temperature REAL, humidity REAL, ph REAL, rainfall REAL,
            best_crop TEXT, top3 TEXT, season TEXT, previous_crop TEXT)''')
        conn.commit()
    else:
        # Check if new columns exist, add if missing
        cursor.execute("PRAGMA table_info(predictions)")
        columns = [row[1] for row in cursor.fetchall()]
        
        if 'season' not in columns:
            cursor.execute("ALTER TABLE predictions ADD COLUMN season TEXT")
        if 'previous_crop' not in columns:
            cursor.execute("ALTER TABLE predictions ADD COLUMN previous_crop TEXT")
        if 'soil_moisture' not in columns:
            cursor.execute("ALTER TABLE predictions ADD COLUMN soil_moisture REAL")
        if 'forecast_rain' not in columns:
            cursor.execute("ALTER TABLE predictions ADD COLUMN forecast_rain REAL")
        
        conn.commit()
    
    conn.close()

init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    crops = sorted(set(CROP_ROTATION_PATTERNS.keys()))
    seasons = ['kharif', 'rabi', 'summer', 'year_round']
    
    if request.method == 'POST':
        try:
            # Validate and parse soil nutrients
            try:
                N = float(request.form.get('N', '').strip() or 90)
                P = float(request.form.get('P', '').strip() or 42)
                K = float(request.form.get('K', '').strip() or 43)
            except ValueError:
                return render_template('index.html', error="❌ Invalid Nutrient Values: N, P, K must be numbers", crops=crops, seasons=seasons)
            
            # Validate nutrient ranges
            if not (0 <= N <= 200):
                return render_template('index.html', error="❌ Invalid Nitrogen: Must be between 0 and 200", crops=crops, seasons=seasons)
            if not (0 <= P <= 200):
                return render_template('index.html', error="❌ Invalid Phosphorus: Must be between 0 and 200", crops=crops, seasons=seasons)
            if not (0 <= K <= 200):
                return render_template('index.html', error="❌ Invalid Potassium: Must be between 0 and 200", crops=crops, seasons=seasons)
            
            # Validate and parse weather parameters
            try:
                temp = float(request.form.get('temperature', '').strip() or 20.8)
                hum = float(request.form.get('humidity', '').strip() or 82)
                ph = float(request.form.get('ph', '').strip() or 6.5)
                rain = float(request.form.get('rainfall', '').strip() or 202.9)
            except ValueError:
                return render_template('index.html', error="❌ Invalid Weather Values: Temperature, Humidity, pH, and Rainfall must be numbers", crops=crops, seasons=seasons)
            
            # Validate weather ranges
            if not (-10 <= temp <= 60):
                return render_template('index.html', error="❌ Invalid Temperature: Must be between -10 and 60 °C", crops=crops, seasons=seasons)
            if not (0 <= hum <= 100):
                return render_template('index.html', error="❌ Invalid Humidity: Must be between 0 and 100 %", crops=crops, seasons=seasons)
            if not (3 <= ph <= 9):
                return render_template('index.html', error="❌ Invalid pH: Must be between 3 and 9", crops=crops, seasons=seasons)
            if rain < 0:
                return render_template('index.html', error="❌ Invalid Rainfall: Must be a positive number (mm)", crops=crops, seasons=seasons)
            
            # Get season and validate
            season = request.form.get('season', 'kharif').lower()
            if season not in seasons:
                return render_template('index.html', error=f"❌ Invalid Season: Choose from {', '.join(seasons)}", crops=crops, seasons=seasons)
            
            # Get previous crop (optional)
            previous_crop = request.form.get('previous_crop', '').strip()
            if previous_crop and previous_crop not in CROP_ROTATION_PATTERNS:
                return render_template('index.html', error=f"❌ Invalid Previous Crop: '{previous_crop}' not found in database", crops=crops, seasons=seasons)
            
            # All validations passed - make prediction
            X = pd.DataFrame([[N,P,K,temp,hum,ph,rain]], columns=['N','P','K','temperature','humidity','ph','rainfall'])
            X_scaled = scaler.transform(X.values)
            probs = model.predict_proba(X_scaled)[0]

            pairs = sorted(zip(le.classes_, probs), key=lambda x: x[1], reverse=True)
            best = pairs[0][0]
            top3_str = ", ".join([f"{c} ({p*100:.1f}%)" for c,p in pairs[:3]])

            conn = sqlite3.connect(DB_FILE)
            conn.execute('''INSERT INTO predictions VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
                         (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), N,P,K,temp,hum,ph,rain,best,top3_str,season,previous_crop,None,None))
            conn.commit()
            conn.close()

            # Store in session for result page
            session['current_season'] = season
            session['previous_crop'] = previous_crop
            
            return redirect(url_for('result'))
            
        except Exception as e:
            error_msg = f"❌ Unexpected Error: {str(e)}"
            return render_template('index.html', error=error_msg, crops=crops, seasons=seasons)

    return render_template('index.html', crops=crops, seasons=seasons)

@app.route('/result')
def result():
    conn = sqlite3.connect(DB_FILE)
    latest_query = pd.read_sql_query("SELECT * FROM predictions ORDER BY id DESC LIMIT 1", conn)
    conn.close()

    result = None
    rotation_recommendations = None
    seasonal_recommendations = None
    fertilizer_data = None
    
    if not latest_query.empty:
        latest = latest_query.iloc[0]
        N, P, K, temp, hum, ph, rain = latest['N'], latest['P'], latest['K'], latest['temperature'], latest['humidity'], latest['ph'], latest['rainfall']
        season = latest['season'] if ('season' in latest and pd.notna(latest['season'])) else 'kharif'
        previous_crop = latest['previous_crop'] if ('previous_crop' in latest and pd.notna(latest['previous_crop'])) else ''
        
        X = pd.DataFrame([[N,P,K,temp,hum,ph,rain]], columns=['N','P','K','temperature','humidity','ph','rainfall'])
        X_scaled = scaler.transform(X.values)
        probs = model.predict_proba(X_scaled)[0]

        pairs = sorted(zip(le.classes_, probs), key=lambda x: x[1], reverse=True)
        best = pairs[0][0]
        top5 = pairs[:5]
        conf = f"{pairs[0][1]*100:.1f}%"
        result = {
            'best': best,
            'top5': top5,
            'conf': conf,
            'season': season,
            'previous_crop': previous_crop
        }
        
        # Get crop rotation recommendations if previous crop is provided
        if previous_crop:
            rotation_recommendations = get_rotation_recommendations(previous_crop, season)
            if 'error' in rotation_recommendations:
                rotation_recommendations = None
            else:
                top5_crops = [crop for crop, _ in top5]
                ranked_rotations = rank_rotational_recommendations(previous_crop, top5_crops, season)
                rotation_recommendations['ml_rankings'] = ranked_rotations
        
        # Get seasonal recommendations for current and next season
        seasonal_recommendations = get_current_and_next_season_crops(season)
        if 'error' in seasonal_recommendations:
            seasonal_recommendations = None

    return render_template('result.html', result=result, rotation=rotation_recommendations, seasonal=seasonal_recommendations)

@app.route('/history/clear', methods=['POST'])
def clear_history():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("DELETE FROM predictions")
    conn.commit()
    conn.close()
    return redirect(url_for('history'))

@app.route('/get_fertilizer/<crop>')
def get_fertilizer(crop):
    """API endpoint to fetch fertilizer recommendations for a crop"""
    try:
        fertilizer_data = get_fertilizer_recommendations(crop)
        
        if fertilizer_data.get('error'):
            return jsonify({'error': fertilizer_data['error']}), 404
        
        return jsonify(fertilizer_data)
    except Exception as e:
        return jsonify({'error': f'Internal error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=False)