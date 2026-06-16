import joblib
import pandas as pd

def load_model(model_path):
    return joblib.load(model_path)

def predict_risk(model, data):

    prediction = model.predict(data)

    probability = model.predict_proba(data)[0][1]

    return prediction[0], probability