import numpy as np
import joblib

# Load the saved Linear Regression model
model_path = r"C:\Users\VRUSHABH KUMBHARE\Downloads\solar_power_output.csv"
loaded_model = joblib.load(model_path)

# Define a sample input: [temperature, humidity, solar_irradiance, wind_speed]
sample_input = np.array([[19.36, 75.85, 266.61, 5.19]])

# Predict using the loaded model
predicted_output = loaded_model.predict(sample_input)

# Display the prediction
print("Predicted Solar Power Output for sample input:", predicted_output[0])