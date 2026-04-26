# 🌾 AGROPREDICT - Crop Rotation & Seasonal Recommendations Enhancement

## Overview
Your AGROPREDICT system has been enhanced with **crop rotation patterns** and **seasonal recommendations** based on sustainable agricultural practices. This ensures not only optimal crop selection based on soil/weather but also follows best practices for crop rotation to maintain soil health.

---

## 📋 Features Added

### 1. **Crop Rotation Pattern System** (`crop_rotation.py`)
Modern sustainable agriculture requires rotating crops to:
- ✅ Prevent soil depletion
- ✅ Reduce pest and disease buildup  
- ✅ Improve soil nitrogen (via legume rotation)
- ✅ Break disease cycles in the soil

**Key Components:**
- **CROP_ROTATION_PATTERNS**: Database of 20+ crops with their:
  - Family classification (legume, cereal, pulse, etc.)
  - Recommended next crops
  - Crops to avoid consecutively
  - Seasonal information

- **Functions:**
  - `get_rotation_recommendations()` - Get best crops after a specific crop
  - `get_seasonal_crops()` - Get crops suitable for a specific season
  - `get_current_and_next_season_crops()` - Plan for current and next season
  - `rank_rotational_recommendations()` - Combine ML predictions with rotation best practices

### 2. **Enhanced User Input Form** (`templates/index.html`)
New fields added:
- **Current Season** - Select: Kharif (monsoon), Rabi (winter), Summer, or Year-round
- **Previous Crop** - Dropdown to select the crop grown in the previous season (optional)

Seasons explained:
- **Kharif (Jun-Oct)**: Rice, Maize, Cotton, Soybean, etc.
- **Rabi (Oct-Mar)**: Wheat, Chickpea, Pea, Lentil, etc.
- **Summer (Mar-Jun)**: Watermelon, Muskmelon, Mung Bean
- **Year-round**: Fruits & perennials (Apple, Banana, Orange, etc.)

### 3. **Enhanced Result Display** (`templates/result.html`)
Results now show:

#### 🎯 **Best Crop Recommendation**
- ML model's top pick with confidence score

#### 📊 **Top 5 Recommended Crops** (By Soil & Weather)
- Probability percentages for each crop

#### 🔄 **Crop Rotation Recommendations** (If previous crop selected)
- **Previous crop family** - Understanding crop classification
- **✅ Best Rotation Choices** - Green highlighted crops that follow best practices
- **⚠️ Crops to Avoid** - Red highlighted crops not suitable after previous crop
- **🎯 ML Predictions Adjusted for Rotation** - Table showing:
  - ✅ Excellent Match - Crop that fits rotation perfectly
  - ❌ Poor Match - Crop that shouldn't follow
  - ⚠️ Neutral - No specific rotation impact

#### 🌾 **Seasonal Crop Recommendations**
- **Current Season Crops** - All crops suitable for current season
- **Next Season Crops** - Plan ahead for the following season

### 4. **Enhanced Database Schema**
Updated `crop_history.db` to store:
- `season` - Current season (kharif/rabi/summer/year_round)
- `previous_crop` - Crop grown in previous season

---

## 🔄 Crop Rotation Examples

### Example 1: After Rice (Kharif)
```
Previous Crop: RICE (Cereal family)
✅ Recommended next: Chickpea, Pea, Lentil, Wheat
❌ Avoid: Rice, Maize, Sugarcane
💡 Tip: Plant legumes to restore nitrogen to soil
```

### Example 2: After Wheat (Rabi)
```
Previous Crop: WHEAT (Cereal family)
✅ Recommended next: Chickpea, Pea, Lentil, Maize
❌ Avoid: Wheat, Rice, Maize
💡 Tip: Legumes fix nitrogen; perfect rotation
```

### Example 3: After Chickpea (Winter)
```
Previous Crop: CHICKPEA (Legume family)
✅ Recommended next: Rice, Wheat, Maize, Sugarcane
❌ Avoid: Chickpea, Pea
💡 Tip: Soil enriched with nitrogen - plant heavy feeders
```

---

## 📅 Season-Based Crops

### Kharif Season (Jun-Oct - Monsoon)
Best crops: Rice, Maize, Cotton, Soybean, Jute, Kidney Beans, Moth Beans, Pigeon Pea, Mung Bean

### Rabi Season (Oct-Mar - Winter)
Best crops: Wheat, Chickpea, Pea, Lentil, Muskmelon, Watermelon

### Summer Season (Mar-Jun)
Best crops: Muskmelon, Watermelon, Mung Bean

### Year-round Crops
Perennials: Apple, Banana, Papaya, Coconut, Orange, Pomegranate, Sugarcane

---

## 🔧 How It Works

### Step 1: Enter Soil & Weather Data
- Nitrogen (N), Phosphorus (P), Potassium (K)
- Temperature, Humidity, pH, Rainfall

### Step 2: Enter Season & Previous Crop (New!)
- Select current season for optimal crop list
- Select previous crop to get rotation recommendations

### Step 3: Get Recommendations
The system:
1. **ML Prediction** - Uses KNN model on soil/weather
2. **Crop Rotation Analysis** - Checks if top crops fit rotation needs
3. **Seasonal Filtering** - Suggests crops suitable for season
4. **Final Ranking** - Combines all factors for best recommendation

### Step 4: Review Results
See:
- Best crop pick with confidence
- ML top 5 candidates
- Rotation-adjusted rankings
- Seasonal planning guide

---

## 📊 Key Improvements

| Feature | Before | After |
|---------|--------|-------|
| Crop Selection | Based on soil/weather only | + Rotation best practices + Seasonal suitability |
| User Input | 7 fields (nutrient/weather) | + 2 new fields (season, previous crop) |
| Recommendations | Top 5 crops | Top 5 + Rotation analysis + Seasonal guide |
| Database | 9 columns | + 2 columns (season, previous_crop) |
| Intelligence | Single ML model | + Crop rotation module + Seasonal logic |

---

## 🚀 Functions in `crop_rotation.py`

### `get_rotation_recommendations(previous_crop, current_season=None)`
Returns dict with:
- `recommended_for_rotation` - Best crops to plant next
- `should_avoid` - Crops to avoid
- `season_info` - Season timing info

### `get_seasonal_crops(season)`
Returns list of crops suitable for given season

### `get_current_and_next_season_crops(current_season)`
Returns dict with:
- `current_crops` - Best crops for now
- `next_season_crops` - Best crops for next season

### `rank_rotational_recommendations(previous_crop, ml_top_crops, current_season)`
Combines ML predictions with rotation best practices:
- Excellent rotation match: +10 boost
- Poor rotation match: -10 penalty
- Neutral impact: 0 boost

---

## 📝 Database Changes

### Original Schema
```sql
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY,
    timestamp TEXT,
    N, P, K REAL,
    temperature, humidity, ph, rainfall REAL,
    best_crop TEXT,
    top3 TEXT
)
```

### Updated Schema
```sql
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY,
    timestamp TEXT,
    N, P, K REAL,
    temperature, humidity, ph, rainfall REAL,
    best_crop TEXT,
    top3 TEXT,
    season TEXT,              -- NEW: Current season
    previous_crop TEXT        -- NEW: Previous crop for rotation
)
```

---

## 🌱 Benefits of Crop Rotation

1. **Soil Health**: Legumes add nitrogen naturally
2. **Pest Control**: Breaks pest cycles (e.g., rice blast fungus)
3. **Disease Prevention**: Reduces soil-borne diseases
4. **Cost Savings**: Reduced need for synthetic fertilizers
5. **Sustainability**: Long-term productivity
6. **Biodiversity**: Supports ecosystem health

---

## 📞 Usage Tips

1. **First Time?** Leave "Previous Crop" blank to get ML-only recommendations
2. **Consecutive Seasons?** Select your previous crop for rotation guidance
3. **Planning Ahead?** Check "Next Season Crops" section to prepare
4. **Sustainability?** Follow the rotation recommendations for healthier soil

---

## 📁 Files Modified

1. ✅ `crop_rotation.py` - NEW module with rotation patterns
2. ✅ `app.py` - Enhanced with rotation logic
3. ✅ `templates/index.html` - Added season & previous crop inputs
4. ✅ `templates/result.html` - Added rotation & seasonal sections
5. ✅ `static/style.css` - Added styling for new elements

---

## 🎯 Next Steps

To use the enhanced system:
1. Run `python app.py`
2. Open http://localhost:5000
3. Enter soil/weather data
4. Select current season
5. (Optional) Select previous crop
6. Click "Predict Crop"
7. Review recommendations with rotation guidance!

---

**Happy Farming with AGROPREDICT! 🌾**
