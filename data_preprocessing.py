# data_preprocessing.py

import pandas as pd
import numpy as np

def load_data():
    np.random.seed(42)

    date_range = pd.date_range(start='2023-01-01', periods=500, freq='h')

    data = pd.DataFrame({
        'datetime': date_range,
        'temperature': np.random.uniform(15, 35, size=500),
        'humidity': np.random.uniform(30, 90, size=500),
    })

    data['energy_consumption'] = (
        50 +
        (data['temperature'] * 1.5) +
        (data['humidity'] * 0.5) +
        np.random.normal(0, 5, size=500)
    )

    return data


def feature_engineering(data):
    data['hour'] = data['datetime'].dt.hour
    data['day'] = data['datetime'].dt.day
    data['month'] = data['datetime'].dt.month

    X = data.drop(['datetime', 'energy_consumption'], axis=1)
    y = data['energy_consumption']

    return X, y