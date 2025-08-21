import streamlit as st
import pandas as pd
import joblib

st.title("🚗 Car Price Prediction App")

# Load the model and feature information
try:
    model = joblib.load("car_price_model.pkl")
    feature_info = joblib.load("feature_info.pkl")
except Exception as e:
    st.error("Model files not found. Please make sure car_price_model.pkl and feature_info.pkl exist.")
    st.stop()

# User inputs
present_price = st.number_input("Present Price (Lakhs)", min_value=0.0, value=5.0)
kms_driven = st.number_input("Kms Driven", min_value=0, value=30000)
owner = st.selectbox("Owner", [0, 1, 2, 3])
age = st.number_input("Car Age (Years)", min_value=0, max_value=50, value=5)

# Categorical inputs with labels matching training data
fuel_type = st.selectbox("Fuel Type", ["CNG", "Diesel", "Petrol"])
seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
transmission = st.selectbox("Transmission", ["Automatic", "Manual"])

# We don't need the mappings anymore since we're using one-hot encoding directly

# Print the feature names and the input data to debug
print("Feature names:", feature_info['feature_names'])

# Create one-hot encoded features
fuel_type_diesel = 1 if fuel_type == "Diesel" else 0
fuel_type_petrol = 1 if fuel_type == "Petrol" else 0
seller_type_individual = 1 if seller_type == "Individual" else 0
transmission_manual = 1 if transmission == "Manual" else 0

# Create input DataFrame with exactly matching feature names and order
input_data = pd.DataFrame(
    [[
        present_price,
        kms_driven,
        age,
        owner,
        fuel_type_diesel,
        fuel_type_petrol,
        seller_type_individual,
        transmission_manual
    ]],
    columns=['Present_Price', 'Kms_Driven', 'Age', 'Owner', 
            'Fuel_Type_Diesel', 'Fuel_Type_Petrol', 
            'Seller_Type_Individual', 'Transmission_Manual']
)

# Prediction
if st.button("🔍 Predict Price"):
    try:
        prediction = model.predict(input_data)[0]
        if prediction < 0:
            st.warning("⚠️ The model predicted a negative price, which isn't realistic. This might indicate unusual input values.")
            st.info("Please verify your input values are within reasonable ranges.")
        else:
            st.success(f"💰 Estimated Selling Price: {prediction:.2f} Lakhs")
    except Exception as e:
        st.error(f"Error making prediction: {str(e)}")

# Add info about the model
st.info("""
💡 Note:
- Present Price: Current market price in Lakhs
- Kms Driven: Total kilometers driven
- Owner: Number of previous owners (0 = First owner)
- Age: Age of the car in years
- Fuel Type: CNG/Diesel/Petrol
- Seller Type: Dealer/Individual
- Transmission: Manual/Automatic

The prediction is most accurate when input values are similar to typical car listings. Unusual combinations might lead to less accurate predictions.
""")
