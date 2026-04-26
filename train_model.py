import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.neighbors import KNeighborsClassifier

print("=== Training KNN Model ===")
df = pd.read_csv("Crop_recommendation.csv")

le = LabelEncoder()
df['crop_num'] = le.fit_transform(df['label'])

X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
y = df['crop_num']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=5, weights='distance')
knn.fit(X_train_scaled, y_train)

acc = knn.score(X_test_scaled, y_test)
print(f"Model Accuracy: {acc*100:.2f}%")

# Create model folder and save
import os
os.makedirs("model", exist_ok=True)

with open('model/knn_crop_model.pkl', 'wb') as f:
    pickle.dump(knn, f)
with open('model/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)
with open('model/label_encoder.pkl', 'wb') as f:
    pickle.dump(le, f)

print("✅ Model files saved in 'model/' folder!")
print("You can now run console or web version.")