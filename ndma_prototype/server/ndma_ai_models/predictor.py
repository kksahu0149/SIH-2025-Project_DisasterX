import numpy as np
import joblib
from sklearn.ensemble import RandomForestRegressor
import os
from django.conf import settings

MODEL_PATH = os.path.join(settings.BASE_DIR, "ndma_ai_models", "priority_model.pkl")

def build_and_save_dummy_model():
    # synthetic training for prototype
    X = np.random.rand(200, 3)  # disaster_risk, coverage_score, population_norm
    y = X[:,0]*60 + (1-X[:,1])*30 + np.random.rand(200)*10
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)

def predict_priority(risk_index, trainings_count, population):
    # Normalize inputs similar to training
    coverage_score = 1.0 / (trainings_count + 1)
    population_norm = min(population/1e6, 1.0)  # normalize by million
    X = np.array([[risk_index, coverage_score, population_norm]])
    if not os.path.exists(MODEL_PATH):
        build_and_save_dummy_model()
    model = joblib.load(MODEL_PATH)
    return float(model.predict(X)[0])
