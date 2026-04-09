# visualize.py

import matplotlib.pyplot as plt

def plot_results(y_test, y_pred):

    # 🔹 Graph 1: Scatter Plot
    plt.figure(figsize=(8, 5))
    plt.scatter(y_test, y_pred)
    plt.xlabel("Actual Energy")
    plt.ylabel("Predicted Energy")
    plt.title("Actual vs Predicted Energy")
    plt.show()

    # 🔹 Graph 2: Line Plot (Comparison)
    plt.figure(figsize=(10, 5))
    plt.plot(y_test.values, label="Actual")
    plt.plot(y_pred, label="Predicted")
    plt.legend()
    plt.title("Actual vs Predicted (Line Graph)")
    plt.show()