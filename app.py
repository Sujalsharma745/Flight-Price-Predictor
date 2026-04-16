import streamlit as st
import pandas as pd
import joblib


# Load trained pipeline model
model = joblib.load("xgb_airline_price.pkl")

st.set_page_config(page_title="Flight Price Predictor", layout="centered")

st.title("✈️ Flight Price Predictor")

st.markdown("Enter flight details to predict ticket price")



airline = st.selectbox(
    "Select Airline",
    ["Indigo", "Air India", "SpiceJet", "Vistara", "GO_FIRST", "AirAsia","Emirates","QatarAirways"]
)

source_city = st.text_input("Enter Source City (e.g., Delhi, Mumbai)")
destination_city = st.text_input("Enter Destination City (e.g., Bangalore, Chennai)")

departure_time = st.selectbox(
    "Departure Time",
    ["Early Morning", "Morning", "Afternoon", "Evening", "Night", "Late Night"]
)

stops = st.selectbox(
    "Stops",
    ["zero", "one", "two_or_more"]
)

class_type = st.selectbox(
    "Class",
    ["Economy", "Business"]
)

duration = st.slider(
    "Duration (in hours)",
    min_value=0.0,
    max_value=24.0,   
    step=0.1,
    value=2.0 
)

days_left = st.number_input("Days Left for Departure", min_value=0, step=1)


if st.button("Predict Price 💰"):
    
    if source_city == "" or destination_city == "":
        st.warning(" Please enter both source and destination cities")
    
    else:
        try:
        
            input_df = pd.DataFrame({
                "airline": [airline],
                "source_city": [source_city],
                "destination_city": [destination_city],
                "departure_time": [departure_time],
                "stops": [stops],
                "class": [class_type],
                "duration": [duration],
                "days_left": [days_left],

            })

            prediction = model.predict(input_df)[0]

            st.success(f"💸 Estimated Flight Price: ₹ {round(prediction, 2)}")

        except Exception as e:
            st.error(" Error in prediction")
            st.text(str(e))