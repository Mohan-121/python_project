# 🌾 Quick Testing Guide - Crop Rotation Features

## Testing the New Features

### 1. **Test Crop Rotation Module Standalone**
```bash
python crop_rotation.py
```

This will show example outputs:
- Recommended crops after rice
- Crops for each season
- Current and next season recommendations

---

## 2. **Test via Web Interface**

### Scenario A: Rice to Chickpea Rotation (Kharif → Rabi)
1. **First Prediction (Kharif - Summer)**
   - Enter soil/weather parameters
   - Select Season: **Kharif**
   - Leave Previous Crop blank
   - Click **Predict Crop**
   - Let's say recommendation is **Rice**

2. **Second Prediction (Rabi - Winter)**
   - Enter updated soil/weather for winter season
   - Select Season: **Rabi**
   - Select Previous Crop: **Rice** ⭐ (NEW!)
   - Click **Predict Crop**
   - **See rotation recommendations:**
     - ✅ Best: Chickpea, Pea, Lentil, Wheat
     - ⚠️ Avoid: Rice, Maize

---

### Scenario B: Wheat to Legume Rotation
1. **Scenario Setup:**
   - Growing wheat in Rabi season
   - Next season want to rotate to legumes

2. **Fill Form:**
   - Soil values for summer crops
   - Season: **Summer**
   - Previous Crop: **Wheat**
   - Observe rotation suggestions favor legumes

---

### Scenario C: Multi-Season Planning
1. **Current (Kharif - October):**
   - Season: **Kharif**
   - See current best crops
   - See recommended Rabi (Nov-Mar) crops

2. **Plan Ahead (Rabi - March):**
   - Season: **Rabi**
   - See recommended Summer (Apr-June) crops
   - See recommended Kharif (Jul-Oct) crops

---

## 3. **Expected Features in Result**

After entering data, you should see:

✅ **Best Crop Section**
```
🎯 Best Crop Recommendation: [CROP NAME]
Confidence: [%]
📅 Current Season: KHARIF
```

✅ **Top 5 ML Crops**
```
📊 Top 5 Recommended Crops (by Soil & Weather)
1. Rice → 85.2% Match
2. Maize → 72.1% Match
...
```

✅ **Crop Rotation Section** (if previous crop selected)
```
🔄 Crop Rotation Recommendations
Previous Crop: RICE
Crop Family: CEREAL

✅ Best Rotation Choices (After RICE)
- chickpea
- pea
- lentil
- wheat

⚠️ Crops to Avoid (Consecutive Planting)
- rice
- maize

🎯 ML Predictions Adjusted for Crop Rotation
[Table showing rotation impact on recommendations]
```

✅ **Seasonal Section**
```
🌾 Seasonal Crop Recommendations

🔹 Best for Current Season (KHARIF)
- rice, maize, cotton, soybean...

🔹 Plan Ahead for Next Season (RABI)
- wheat, chickpea, pea, lentil...
```

---

## 4. **Test Data Examples**

### Test 1: Good Rotation Setup
```
Season: Kharif
Previous Crop: Rice
Ground Truth: Should recommend legumes (chickpea, pea, lentil)
```

### Test 2: Poor Rotation Alert  
```
Season: Kharif (next)
Previous Crop: Maize
Ground Truth: Should WARN about avoiding maize again
```

### Test 3: Seasonal Validation
```
Season: Summer (Mar-Jun)
Expected crops: Muskmelon, Watermelon, Mung Bean
(NOT Kharif crops like rice, maize)
```

---

## 5. **Database Verification**

Check new columns in database:
```bash
sqlite3 crop_history.db "PRAGMA table_info(predictions);"
```

Should show:
- Column 11: `season` 
- Column 12: `previous_crop`

Query recent predictions:
```bash
sqlite3 crop_history.db ".headers on" ".mode column" "SELECT id, best_crop, season, previous_crop FROM predictions ORDER BY id DESC LIMIT 5;"
```

Example output:
```
id  best_crop    season      previous_crop
5   wheat        rabi        rice
4   rice         kharif      
3   chickpea     rabi        wheat
```

---

## 6. **Common Test Cases**

| Test | Input | Expected Output |
|------|-------|-----------------|
| New user | No previous crop | ML-only recommendation |
| Rice follower | Season=Rabi, Prev=Rice | Legume recommendations highlighted |
| Seasonal check | Season=Summer | Should NOT show rice/wheat |
| Rotation history | Previous crop data stored | DB shows season & prev crop |
| Multi-rotation | Rice→Wheat→Chickpea | Each step shows proper rotation |

---

## 7. **Troubleshooting**

### Issue: "Previous crop" dropdown empty
**Solution:** Check that `crop_rotation.py` is in same directory as `app.py` and CROP_ROTATION_PATTERNS dict is populated.

### Issue: Season not appearing in results
**Solution:** Verify form submitted with `season` field. Check Flask session and form POST data.

### Issue: Database error after update
**Solution:** Delete `crop_history.db` to recreate with new schema:
```bash
rm crop_history.db
python app.py  # Recreates DB on startup
```

### Issue: Import error for crop_rotation
**Solution:** Ensure `crop_rotation.py` is in project root directory. Check imports in `app.py`.

---

## 8. **Performance Notes**

- Rotation lookup: O(1) - Direct dictionary access
- Ranking: O(n) where n = number of top crops (5)
- Seasonal filtering: O(1) - Lookup in predefined dict
- **No performance impact** from new features

---

## 9. **Extending the System**

To add more crops, edit `CROP_ROTATION_PATTERNS` in `crop_rotation.py`:

```python
'your_crop': {
    'family': 'legume|cereal|pulse|cash_crop|fruit|oilseed|fiber|vegetable',
    'next_crops': ['crop1', 'crop2', ...],
    'avoid_after': ['crop_x', 'crop_y'],
    'current_season': 'kharif|rabi|summer|year_round',
    'next_season': 'kharif|rabi|summer|year_round'
}
```

To add new seasons, modify `SEASON_CROPS` dictionary and season_order list in `get_current_and_next_season_crops()`.

---

**Ready to test? Start the app and explore the new features! 🌾✨**
