
import os

import joblib
import pandas as pd
import streamlit as st


# ---------------------------------------------------------
# 1. Page configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="AgriSense | Crop & Fertilizer Analytics",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# 2. Custom styling
# ---------------------------------------------------------
st.markdown("""
<style>
/* Light sage green sidebar */

[data-testid="stSidebar"] {
    background: #e8efe7;
    border-right: 1px solid #d5e1d3;
}

[data-testid="stSidebar"] * {
    color: #173f35;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #526b58;
}

/* Brand section */

.brand-mark {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 16px 5px 25px 5px;
}

.brand-icon {
    width: 44px;
    height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 13px;
    background: #173f35;
    color: white;
    font-size: 23px;
}

.brand-name {
    font-size: 1.2rem;
    font-weight: 800;
    color: #173f35;
}

.brand-caption {
    color: #66816c;
    font-size: 0.75rem;
}

/* Navigation */

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: #66816c;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 10px;
    font-weight: 600;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #dce8da;
}

/* Selected navigation item */

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #173f35;
    color: white;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) * {
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# 3. Load the saved machine learning files
# ---------------------------------------------------------

@st.cache_resource
def load_models():

    base_dir = os.path.dirname(os.path.abspath(__file__))

    crop_model = joblib.load(
        os.path.join(base_dir, "crop_yield_model_compressed.pkl")
    )

    crop_features = joblib.load(
        os.path.join(base_dir, "crop_features.pkl")
    )

    crop_options = joblib.load(
        os.path.join(base_dir, "crop_options.pkl")
    )

    fertilizer_model = joblib.load(
        os.path.join(base_dir, "fertilizer_model.pkl")
    )

    return crop_model, crop_features, crop_options, fertilizer_model


crop_model, crop_features, crop_options, fertilizer_model = load_models()


# ---------------------------------------------------------
# 4. Sidebar navigation
# ---------------------------------------------------------
PAGES = ["Home", "Crop Yield Prediction", "Fertilizer Recommendation"]
with st.sidebar:

    st.markdown(
        """
        <div class="brand-mark">
            <div class="brand-icon">🌱</div>
            <div>
                <div class="brand-name">AgriSense</div>
                <div class="brand-caption">Agricultural Analytics</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="
            border-top: 1px solid #d5e1d3;
            margin-bottom: 20px;
        "></div>
        """,
        unsafe_allow_html=True,
    )

    if "selected_page" not in st.session_state:
        st.session_state.selected_page = "Home"

    page = st.radio(
        "Navigation",
        PAGES,
        key="selected_page",
        label_visibility="visible",
    )

    


# ---------------------------------------------------------
# 5. Reusable page elements
# ---------------------------------------------------------

def show_hero(eyebrow, heading, description):

    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-eyebrow">{eyebrow}</div>
            <h1>{heading}</h1>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_page_intro(kicker, heading, description):

    st.markdown(
        f"""
        <div class="section-kicker">{kicker}</div>
        <div class="section-heading">{heading}</div>
        <p class="section-description">{description}</p>
        """,
        unsafe_allow_html=True,
    )




# ---------------------------------------------------------
# 6. Home page
# ---------------------------------------------------------

if page == "Home":

    show_hero(
        "MACHINE LEARNING IN AGRICULTURE",
        "A clearer view of your crop data.",
        "Explore crop yield estimates and fertilizer category predictions "
        "through one simple agricultural analytics application.",
    )

    show_page_intro(
        "EXPLORE THE TOOLS",
        "What would you like to analyse?",
        "Choose a module to enter the relevant agricultural details and "
        "view the result.",
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">🌾</div>
                <h3>Crop Yield Prediction</h3>
                <p>Estimate crop yield using the selected country, crop,
                year, rainfall, pesticide usage and average temperature.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        st.button(
            "Open crop yield module  →",
            key="open_crop",
            use_container_width=True,
            on_click=go_to_page,
            args=("Crop Yield Prediction",),
        )

    with col2:

        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">🧪</div>
                <h3>Fertilizer Recommendation</h3>
                <p>Predict a fertilizer category from soil type, crop type,
                temperature, humidity, moisture and nutrient values.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        st.button(
            "Open fertilizer module  →",
            key="open_fertilizer",
            use_container_width=True,
            on_click=go_to_page,
            args=("Fertilizer Recommendation",),
        )

  


# ---------------------------------------------------------
# 7. Crop yield prediction
# ---------------------------------------------------------

elif page == "Crop Yield Prediction":

    show_hero(
        "CROP ANALYSIS",
        "Crop Yield Prediction",
        "Provide the location, crop and environmental details to estimate "
        "the expected yield using the trained Random Forest model.",
    )

    with st.container():

        st.markdown(
            '<div class="form-shell">',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="form-label">Agricultural and environmental details</div>',
            unsafe_allow_html=True,
        )

        with st.form("crop_prediction_form"):

            col1, col2 = st.columns(2, gap="large")

            with col1:

                area = st.selectbox(
                    "Select Country",
                    crop_options["areas"],
                )

                crop = st.selectbox(
                    "Select Crop",
                    crop_options["crops"],
                )

                year = st.number_input(
                    "Year",
                    min_value=int(crop_options["year_min"]),
                    max_value=int(crop_options["year_max"]),
                    value=int(crop_options["year_max"]),
                    step=1,
                )

            with col2:

                rainfall = st.number_input(
                    "Average Annual Rainfall (mm)",
                    min_value=float(crop_options["rainfall_min"]),
                    max_value=float(crop_options["rainfall_max"]),
                    value=float(
                        (crop_options["rainfall_min"]
                         + crop_options["rainfall_max"]) / 2
                    ),
                )

                pesticides = st.number_input(
                    "Pesticides Used (tonnes)",
                    min_value=float(crop_options["pesticides_min"]),
                    max_value=float(crop_options["pesticides_max"]),
                    value=float(
                        (crop_options["pesticides_min"]
                         + crop_options["pesticides_max"]) / 2
                    ),
                )

                temperature = st.number_input(
                    "Average Temperature (°C)",
                    min_value=float(crop_options["temp_min"]),
                    max_value=float(crop_options["temp_max"]),
                    value=float(
                        (crop_options["temp_min"]
                         + crop_options["temp_max"]) / 2
                    ),
                )

            submitted = st.form_submit_button(
                "Predict Crop Yield",
                use_container_width=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    if submitted:

        input_data = pd.DataFrame({
            "Area": [area],
            "Item": [crop],
            "Year": [year],
            "average_rain_fall_mm_per_year": [rainfall],
            "pesticides_tonnes": [pesticides],
            "avg_temp": [temperature],
        })

        input_encoded = pd.get_dummies(
            input_data,
            columns=["Area", "Item"],
            drop_first=True,
            dtype=int,
        )

        input_encoded = input_encoded.reindex(
            columns=crop_features,
            fill_value=0,
        )

        prediction = crop_model.predict(input_encoded)

        predicted_yield = float(prediction[0])

        st.markdown(
            '<div class="result-heading">Prediction result</div>',
            unsafe_allow_html=True,
        )

        st.success("Crop yield prediction completed.")

        result_col1, result_col2 = st.columns([1, 2], gap="large")

        with result_col1:

            st.metric(
                label="Predicted Crop Yield",
                value=f"{predicted_yield:,.2f} hg/ha",
            )

        with result_col2:

            st.markdown(
                """
                <div class="info-strip" style="margin-top:0;">
                    This value is a machine learning estimate based on
                    the details entered above. Actual crop yield can vary
                    with field conditions, farming practices, weather and
                    other factors not represented in the model.
                </div>
                """,
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------
# 8. Fertilizer recommendation
# ---------------------------------------------------------

elif page == "Fertilizer Recommendation":

    show_hero(
        "SOIL & NUTRIENT ANALYSIS",
        "Fertilizer Recommendation",
        "Enter the soil, crop and nutrient details to predict a fertilizer "
        "category using the trained classification model.",
    )

    encoder = (
        fertilizer_model.named_steps["preprocessor"]
        .named_transformers_["cat"]
    )

    soil_options = encoder.categories_[0].tolist()

    crop_options_fert = encoder.categories_[1].tolist()

    with st.container():

        st.markdown(
            '<div class="form-shell">',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="form-label">Soil, crop and nutrient details</div>',
            unsafe_allow_html=True,
        )

        with st.form("fertilizer_prediction_form"):

            col1, col2 = st.columns(2, gap="large")

            with col1:

                temperature = st.number_input(
                    "Temperature (°C)",
                    min_value=0.0,
                    max_value=100.0,
                    value=25.0,
                )

                humidity = st.number_input(
                    "Humidity (%)",
                    min_value=0.0,
                    max_value=100.0,
                    value=50.0,
                )

                moisture = st.number_input(
                    "Soil Moisture",
                    min_value=0.0,
                    max_value=100.0,
                    value=40.0,
                )

                soil_type = st.selectbox(
                    "Soil Type",
                    soil_options,
                )

                crop_type = st.selectbox(
                    "Crop Type",
                    crop_options_fert,
                )

            with col2:

                nitrogen = st.number_input(
                    "Nitrogen (N)",
                    min_value=0,
                    value=50,
                )

                potassium = st.number_input(
                    "Potassium (K)",
                    min_value=0,
                    value=40,
                )

                phosphorous = st.number_input(
                    "Phosphorous (P)",
                    min_value=0,
                    value=40,
                )

            submitted = st.form_submit_button(
                "Predict Fertilizer",
                use_container_width=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    if submitted:

        fertilizer_input = pd.DataFrame({
            "Temperature": [temperature],
            "Humidity": [humidity],
            "Moisture": [moisture],
            "Soil Type": [soil_type],
            "Crop Type": [crop_type],
            "Nitrogen": [nitrogen],
            "Potassium": [potassium],
            "Phosphorous": [phosphorous],
        })

        prediction = fertilizer_model.predict(fertilizer_input)

        st.markdown(
            '<div class="result-heading">Prediction result</div>',
            unsafe_allow_html=True,
        )

        st.success("Fertilizer prediction completed.")

        result_col1, result_col2 = st.columns([1, 2], gap="large")

        with result_col1:

            st.metric(
                label="Predicted Fertilizer",
                value=str(prediction[0]),
            )

    
    

 

