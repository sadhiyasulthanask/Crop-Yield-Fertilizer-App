
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# --------------------------------
# 1. Load saved models and files
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

crop_model = joblib.load(
    os.path.join(BASE_DIR, 'crop_yield_model_compressed.pkl')
)

crop_features = joblib.load(
    os.path.join(BASE_DIR, 'crop_features.pkl')
)

crop_options = joblib.load(
    os.path.join(BASE_DIR, 'crop_options.pkl')
)

fertilizer_model = joblib.load(
    os.path.join(BASE_DIR, 'fertilizer_model.pkl')
)

# --------------------------------
# 2. Configure the application
# --------------------------------

st.set_page_config(
    page_title="Crop Yield & Fertilizer Analytics",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 Crop Yield Prediction & Fertilizer Analytics")

st.write(
    "An agricultural analytics application "
    "powered by Machine Learning."
)

# --------------------------------
# 3. Navigation
# --------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a module",
    [
        "Home",
        "Crop Yield Prediction",
        "Fertilizer Recommendation"
    ]
)

# --------------------------------
# 4. Home page
# --------------------------------

if page == "Home":

    st.header("Welcome!")

    st.write(
        "This application uses Machine Learning "
        "to support agricultural decision-making."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🌾 Crop Yield Prediction")
        st.write(
            "Estimate crop yield using location, "
            "crop and environmental conditions."
        )

    with col2:
        st.subheader("🧪 Fertilizer Recommendation")
        st.write(
            "Predict a fertilizer category using "
            "soil and nutrient information."
        )

# --------------------------------
# 5. Crop Yield Prediction
# --------------------------------

elif page == "Crop Yield Prediction":

    st.header("🌾 Crop Yield Prediction")

    st.write(
        "Enter the agricultural details below "
        "to estimate crop yield."
    )

    with st.form("crop_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            area = st.selectbox(
                "Select Country",
                crop_options['areas']
            )

            crop = st.selectbox(
                "Select Crop",
                crop_options['crops']
            )

            year = st.number_input(
                "Year",
                min_value=crop_options['year_min'],
                max_value=crop_options['year_max'],
                value=crop_options['year_max'],
                step=1
            )

        with col2:

            rainfall = st.number_input(
                "Average Annual Rainfall (mm)",
                min_value=float(crop_options['rainfall_min']),
                max_value=float(crop_options['rainfall_max']),
                value=float(
                    (crop_options['rainfall_min'] +
                     crop_options['rainfall_max']) / 2
                )
            )

            pesticides = st.number_input(
                "Pesticides Used (tonnes)",
                min_value=float(crop_options['pesticides_min']),
                max_value=float(crop_options['pesticides_max']),
                value=float(
                    (crop_options['pesticides_min'] +
                     crop_options['pesticides_max']) / 2
                )
            )

            temperature = st.number_input(
                "Average Temperature (°C)",
                min_value=float(crop_options['temp_min']),
                max_value=float(crop_options['temp_max']),
                value=float(
                    (crop_options['temp_min'] +
                     crop_options['temp_max']) / 2
                )
            )

        submitted = st.form_submit_button(
            "Predict Crop Yield"
        )

    if submitted:

        # Create input DataFrame
        input_data = pd.DataFrame({
            'Area': [area],
            'Item': [crop],
            'Year': [year],
            'average_rain_fall_mm_per_year': [rainfall],
            'pesticides_tonnes': [pesticides],
            'avg_temp': [temperature]
        })

        # Convert categorical values into dummy variables
        input_encoded = pd.get_dummies(
            input_data,
            columns=['Area', 'Item'],
            drop_first=True,
            dtype=int
        )

        # Match the training feature columns
        input_encoded = input_encoded.reindex(
            columns=crop_features,
            fill_value=0
        )

        # Generate prediction
        prediction = crop_model.predict(input_encoded)

        predicted_yield = float(prediction[0])

        st.success("Crop yield prediction completed!")

        st.metric(
            label="Predicted Crop Yield",
            value=f"{predicted_yield:,.2f} hg/ha"
        )

        st.info(
            "This is a machine learning estimate based "
            "on the supplied agricultural parameters, "
            "not a guaranteed actual yield."
        )

# --------------------------------
# 6. Fertilizer Recommendation
# --------------------------------

elif page == "Fertilizer Recommendation":

    st.header("🧪 Fertilizer Recommendation")

    st.write(
        "Enter soil, crop and nutrient details "
        "to predict a fertilizer category."
    )

    encoder = (
        fertilizer_model.named_steps['preprocessor']
        .named_transformers_['cat']
    )

    soil_options = encoder.categories_[0].tolist()
    crop_options_fert = encoder.categories_[1].tolist()

    with st.form("fertilizer_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            temperature = st.number_input(
                "Temperature (°C)",
                min_value=0.0,
                max_value=100.0,
                value=25.0
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=50.0
            )

            moisture = st.number_input(
                "Soil Moisture",
                min_value=0.0,
                max_value=100.0,
                value=40.0
            )

            soil_type = st.selectbox(
                "Soil Type",
                soil_options
            )

            crop_type = st.selectbox(
                "Crop Type",
                crop_options_fert
            )

        with col2:

            nitrogen = st.number_input(
                "Nitrogen (N)",
                min_value=0,
                value=50
            )

            potassium = st.number_input(
                "Potassium (K)",
                min_value=0,
                value=40
            )

            phosphorous = st.number_input(
                "Phosphorous (P)",
                min_value=0,
                value=40
            )

        submitted = st.form_submit_button(
            "Predict Fertilizer"
        )

    if submitted:

        fertilizer_input = pd.DataFrame({
            'Temperature': [temperature],
            'Humidity': [humidity],
            'Moisture': [moisture],
            'Soil Type': [soil_type],
            'Crop Type': [crop_type],
            'Nitrogen': [nitrogen],
            'Potassium': [potassium],
            'Phosphorous': [phosphorous]
        })

        prediction = fertilizer_model.predict(
            fertilizer_input
        )

        st.success("Fertilizer prediction completed!")

        st.metric(
            label="Predicted Fertilizer",
            value=str(prediction[0])
        )

        st.info(
            "This is an educational machine learning "
            "prediction based on a small dataset. "
            "Confirm fertilizer requirements using "
            "soil testing and local agricultural advice."
        )
