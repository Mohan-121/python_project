from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import pandas as pd
import pickle
import sqlite3
import logging
from datetime import datetime
from crop_rotation import get_rotation_recommendations, get_current_and_next_season_crops, rank_rotational_recommendations, CROP_ROTATION_PATTERNS
from fertilizer_recommendations import get_fertilizer_recommendations

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'agro_secret_key_2024'

# Global variables for model components
model = None
scaler = None
le = None

def load_model():
    """Load ML model and preprocessing components with error handling"""
    global model, scaler, le
    try:
        # Try to import sklearn components
        from sklearn.neighbors import KNeighborsClassifier
        from sklearn.preprocessing import StandardScaler, LabelEncoder

        with open('model/knn_crop_model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('model/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('model/label_encoder.pkl', 'rb') as f:
            le = pickle.load(f)
        logger.info("Model loaded successfully")
        return True
    except ImportError as e:
        logger.error(f"sklearn import error: {e}")
        return False
    except FileNotFoundError as e:
        logger.error(f"Model file not found: {e}")
        return False
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        return False

DB_FILE = "crop_history.db"

def init_db():
    """Initialize database with proper schema and error handling"""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()

        # Check if table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='predictions'")
        table_exists = cursor.fetchone()

        if not table_exists:
            # Create new table with all columns
            cursor.execute('''CREATE TABLE predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                N REAL NOT NULL,
                P REAL NOT NULL,
                K REAL NOT NULL,
                temperature REAL NOT NULL,
                humidity REAL NOT NULL,
                ph REAL NOT NULL,
                rainfall REAL NOT NULL,
                best_crop TEXT NOT NULL,
                top3 TEXT,
                season TEXT,
                previous_crop TEXT,
                soil_moisture REAL,
                forecast_rain REAL
            )''')
            logger.info("Database table created successfully")
        else:
            # Check and add missing columns
            cursor.execute("PRAGMA table_info(predictions)")
            columns = [row[1] for row in cursor.fetchall()]

            columns_to_add = []
            if 'season' not in columns:
                columns_to_add.append("ALTER TABLE predictions ADD COLUMN season TEXT")
            if 'previous_crop' not in columns:
                columns_to_add.append("ALTER TABLE predictions ADD COLUMN previous_crop TEXT")
            if 'soil_moisture' not in columns:
                columns_to_add.append("ALTER TABLE predictions ADD COLUMN soil_moisture REAL")
            if 'forecast_rain' not in columns:
                columns_to_add.append("ALTER TABLE predictions ADD COLUMN forecast_rain REAL")

            for alter_sql in columns_to_add:
                cursor.execute(alter_sql)
                logger.info(f"Added column: {alter_sql}")

        conn.commit()
        logger.info("Database initialized successfully")

    except sqlite3.Error as e:
        logger.error(f"Database error: {e}")
        raise
    finally:
        if conn:
            conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    if not model:
        flash("❌ Model not loaded. Please check model files.", "error")
        return render_template('index.html', crops=[], seasons=[])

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
                flash("❌ Invalid Nutrient Values: N, P, K must be numbers", "error")
                return render_template('index.html', crops=crops, seasons=seasons)

            # Validate nutrient ranges
            if not (0 <= N <= 200):
                flash("❌ Invalid Nitrogen: Must be between 0 and 200", "error")
                return render_template('index.html', crops=crops, seasons=seasons)
            if not (0 <= P <= 200):
                flash("❌ Invalid Phosphorus: Must be between 0 and 200", "error")
                return render_template('index.html', crops=crops, seasons=seasons)
            if not (0 <= K <= 200):
                flash("❌ Invalid Potassium: Must be between 0 and 200", "error")
                return render_template('index.html', crops=crops, seasons=seasons)

            # Validate and parse weather parameters
            try:
                temp = float(request.form.get('temperature', '').strip() or 20.8)
                hum = float(request.form.get('humidity', '').strip() or 82)
                ph = float(request.form.get('ph', '').strip() or 6.5)
                rain = float(request.form.get('rainfall', '').strip() or 202.9)
            except ValueError:
                flash("❌ Invalid Weather Values: Temperature, Humidity, pH, and Rainfall must be numbers", "error")
                return render_template('index.html', crops=crops, seasons=seasons)

            # Validate weather ranges
            if not (-10 <= temp <= 60):
                flash("❌ Invalid Temperature: Must be between -10 and 60 °C", "error")
                return render_template('index.html', crops=crops, seasons=seasons)
            if not (0 <= hum <= 100):
                flash("❌ Invalid Humidity: Must be between 0 and 100 %", "error")
                return render_template('index.html', crops=crops, seasons=seasons)
            if not (3 <= ph <= 9):
                flash("❌ Invalid pH: Must be between 3 and 9", "error")
                return render_template('index.html', crops=crops, seasons=seasons)
            if rain < 0:
                flash("❌ Invalid Rainfall: Must be a positive number (mm)", "error")
                return render_template('index.html', crops=crops, seasons=seasons)

            # Get season and validate
            season = request.form.get('season', 'kharif').lower()
            if season not in seasons:
                flash(f"❌ Invalid Season: Choose from {', '.join(seasons)}", "error")
                return render_template('index.html', crops=crops, seasons=seasons)

            # Get previous crop (optional)
            previous_crop = request.form.get('previous_crop', '').strip()
            if previous_crop and previous_crop not in CROP_ROTATION_PATTERNS:
                flash(f"❌ Invalid Previous Crop: '{previous_crop}' not found in database", "error")
                return render_template('index.html', crops=crops, seasons=seasons)

            # All validations passed - make prediction
            X = pd.DataFrame([[N, P, K, temp, hum, ph, rain]],
                           columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
            X_scaled = scaler.transform(X.values)
            probs = model.predict_proba(X_scaled)[0]

            pairs = sorted(zip(le.classes_, probs), key=lambda x: x[1], reverse=True)
            best = pairs[0][0]
            top3_str = ", ".join([f"{c} ({p*100:.1f}%)" for c, p in pairs[:3]])

            # Save to database
            try:
                conn = sqlite3.connect(DB_FILE)
                conn.execute('''INSERT INTO predictions
                    (timestamp, N, P, K, temperature, humidity, ph, rainfall, best_crop, top3, season, previous_crop, soil_moisture, forecast_rain)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                    (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), N, P, K, temp, hum, ph, rain, best, top3_str, season, previous_crop, None, None))
                conn.commit()
                logger.info(f"Prediction saved: {best}")
            except sqlite3.Error as e:
                logger.error(f"Database insert error: {e}")
                flash("❌ Error saving prediction to database", "error")
                return render_template('index.html', crops=crops, seasons=seasons)
            finally:
                if conn:
                    conn.close()

            # Store in session for result page
            session['current_season'] = season
            session['previous_crop'] = previous_crop

            flash("✅ Prediction completed successfully!", "success")
            return redirect(url_for('result'))

        except Exception as e:
            logger.error(f"Unexpected error in index: {e}")
            flash(f"❌ Unexpected Error: {str(e)}", "error")
            return render_template('index.html', crops=crops, seasons=seasons)

    return render_template('index.html', crops=crops, seasons=seasons)

@app.route('/result')
def result():
    if not model:
        flash("❌ Model not loaded", "error")
        return redirect(url_for('index'))

    try:
        conn = sqlite3.connect(DB_FILE)
        latest_query = pd.read_sql_query("SELECT * FROM predictions ORDER BY id DESC LIMIT 1", conn)
    except sqlite3.Error as e:
        logger.error(f"Database query error: {e}")
        flash("❌ Error retrieving prediction results", "error")
        return redirect(url_for('index'))
    finally:
        if conn:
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

        try:
            X = pd.DataFrame([[N, P, K, temp, hum, ph, rain]],
                           columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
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
                try:
                    rotation_recommendations = get_rotation_recommendations(previous_crop, season)
                    if 'error' in rotation_recommendations:
                        rotation_recommendations = None
                    else:
                        top5_crops = [crop for crop, _ in top5]
                        ranked_rotations = rank_rotational_recommendations(previous_crop, top5_crops, season)
                        rotation_recommendations['ml_rankings'] = ranked_rotations
                except Exception as e:
                    logger.error(f"Error getting rotation recommendations: {e}")
                    rotation_recommendations = None

            # Get seasonal recommendations for current and next season
            try:
                seasonal_recommendations = get_current_and_next_season_crops(season)
                if 'error' in seasonal_recommendations:
                    seasonal_recommendations = None
            except Exception as e:
                logger.error(f"Error getting seasonal recommendations: {e}")
                seasonal_recommendations = None

        except Exception as e:
            logger.error(f"Error processing prediction results: {e}")
            flash("❌ Error processing prediction results", "error")
            return redirect(url_for('index'))

    return render_template('result.html', result=result, rotation=rotation_recommendations, seasonal=seasonal_recommendations)

@app.route('/history')
def history():
    try:
        conn = sqlite3.connect(DB_FILE)
        df = pd.read_sql_query("SELECT * FROM predictions ORDER BY id DESC", conn)
    except sqlite3.Error as e:
        logger.error(f"Database query error in history: {e}")
        flash("❌ Error retrieving history", "error")
        return render_template('history.html', history=[])
    finally:
        if conn:
            conn.close()

    history_data = []
    if not df.empty:
        for _, row in df.iterrows():
            history_data.append({
                'id': row['id'],
                'timestamp': row['timestamp'],
                'N': row['N'], 'P': row['P'], 'K': row['K'],
                'temperature': row['temperature'], 'humidity': row['humidity'],
                'ph': row['ph'], 'rainfall': row['rainfall'],
                'best_crop': row['best_crop'], 'top3': row['top3'],
                'season': row['season'], 'previous_crop': row['previous_crop']
            })

    return render_template('history.html', history=history_data)

@app.route('/history/clear', methods=['POST'])
def clear_history():
    try:
        conn = sqlite3.connect(DB_FILE)
        conn.execute("DELETE FROM predictions")
        conn.commit()
        flash("✅ History cleared successfully", "success")
    except sqlite3.Error as e:
        logger.error(f"Database error clearing history: {e}")
        flash("❌ Error clearing history", "error")
    finally:
        if conn:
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
        logger.error(f"Error in get_fertilizer: {e}")
        return jsonify({'error': f'Internal error: {str(e)}'}), 500

if __name__ == '__main__':
    if load_model():
        init_db()
        logger.info("Starting Flask application")
        app.run(host='0.0.0.0', debug=False)
    else:
        logger.error("Failed to load model. Exiting.")
        exit(1)