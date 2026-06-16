import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess(df):

    df = df.copy()

    categorical_cols = [
        "Gender",
        "Employment_Status",
        "Home_Ownership",
        "Loan_Purpose"
    ]

    encoders = {}

    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    return df, encoders