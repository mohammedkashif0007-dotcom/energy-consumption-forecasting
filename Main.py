# main.py

from data_preprocessing import load_data, feature_engineering
from model_training import train_model, evaluate_model
from visualize import plot_results

# Load data
data = load_data()

# Feature engineering
X, y = feature_engineering(data)

# Train model
model, X_test, y_test, y_pred = train_model(X, y)

# Evaluate model
evaluate_model(y_test, y_pred)

# Plot results
plot_results(y_test, y_pred)