import os
import joblib
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, 'ml', 'fraud_model.pkl')
scaler_path = os.path.join(BASE_DIR, 'ml', 'scaler.pkl')

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)

def predict_fraud(transaction_data):

    features_array = np.array(transaction_data).reshape(1, -1)
    scale_input = scaler.transform(features_array)
    probability = model.predict_proba(scale_input)[0][1]
    #Risk clasification based on probability
    if probability > 0.8:
        risk = "High Risk"
    elif probability > 0.5:
        risk = "Medium Risk"
    else:
        risk = "Low Risk"
    return  float(probability),risk