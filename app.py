

import os
import joblib
import pandas as pd
import streamlit as st


# ---------------------------------------------------------
# 1. Page configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="AgriSense | Agricultural Analytics",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# 2. Load saved models and files
# ---------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource
def load_files():

    crop_model = joblib.load(
        os.path.join(BASE_DIR, "crop_yield_model_compressed.pkl")
    )

    crop_features = joblib.load(
        os.path.join(BASE_DIR, "crop_features.pkl")
    )

    crop_options = joblib.load(
        os.path.join(BASE_DIR, "crop_options.pkl")
    )

    fertilizer_model = joblib.load(
        os.path.join(BASE_DIR, "fertilizer_model.pkl")
    )

    return (
        crop_model,
        crop_features,
        crop_options,
        fertilizer_model,
    )


crop_model, crop_features, crop_options, fertilizer_model = load_files()


# ---------------------------------------------------------
# 3. Custom styling
# ---------------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f7f9f5;
    color: #243b2d;
}

/* Main content */

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #e8efe7;
    border-right: 1px solid #d5e1d3;
}

[data-testid="stSidebar"] * {
    color: #173f35;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #526b58;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 10px;
    font-weight: 600;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #dce8da;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background-color: #173f35;
    color: white;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) * {
    color: white;
}

/* Brand */

.brand-mark {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 0 22px 0;
}

.brand-icon {
    background-color: #173f35;
    color: white;
    font-size: 25px;
    width: 46px;
    height: 46px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 13px;
}

.brand-name {
    color: #173f35;
    font-size: 23px;
    font-weight: 800;
}

.brand-caption {
    color: #66816c;
    font-size: 12px;
}

/* Hero section */

.hero {
    background: linear-gradient(120deg, #173f35, #376b50);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero-label {
    color: #c9e1c8;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    color: white;
    font-size: 36px;
    margin: 12px 0;
}

.hero p {
    color: #e3eee1;
    font-size: 16px;
    margin-bottom: 0;
}

/* Feature cards */

.feature-card {
    background-color: white;
    padding: 25px;
    border: 1px solid #e1e9df;
    border-radius: 15px;
    min-height: 190px;
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 12px;
}

.feature-card h3 {
    color: #173f35;
    font-size: 20px;
    margin-bottom: 10px;
}

.feature-card p {
    color: #64756a;
    font-size: 14px;
    line-height: 1.6;
}

/* Section headings */

.section-heading {
    color: #173f35;
    font-size: 25px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* Form containers */

div[data-testid="stForm"] {
    background-color: white;
    padding: 25px;
    border: 1px solid #e1e9df;
    border-radius: 15px;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    background-color: #245a43;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 650;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #173f35;
    color: white;
    border: none;
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border: 1px solid #e1e9df;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #245a43;
}

/* Input labels */

.stTextInput label,
.stNumberInput label,
.stSelectbox label {
    color: #294b38;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# 4. Sidebar navigation
# ---------------------------------------------------------

PAGES = [
    "Home",
    "Crop Yield Prediction",
    "Fertilizer Recommendation",
]

with st.sidebar:

    st.markdown("""
    <div class="brand-mark">
        <div class="brand-icon">🌱</div>
        <div>
            <div class="brand-name">AgriSense</div>
            <div class="brand-caption">Agricultural Analytics</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        border-top: 1px solid #d5e1d3;
        margin-bottom: 20px;
    "></div>
    """, unsafe_allow_html=True)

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

    st.markdown(f"""
    <div class="hero">
        <div class="hero-label">{eyebrow}</div>
        <h1>{heading}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# 6. Home page
# ---------------------------------------------------------

if page == "Home":

    show_hero(
        "SMART AGRICULTURE",
        "Welcome to AgriSense",
        "Machine learning applications for crop yield prediction "
        "and fertilizer recommendation."
    )

    st.markdown(
        '<div class="section-heading">Explore the Applications</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🌾</div>
            <h3>Crop Yield Prediction</h3>
            <p>
                Estimate crop yield using agricultural information
                such as location, crop type, rainfall, temperature
                and pesticide usage.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Crop Yield Prediction",
            key="crop_home",
            use_container_width=True
        ):
            st.session_state.selected_page = "Crop Yield Prediction"
            st.rerun()

    with col2:

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🧪</div>
            <h3>Fertilizer Recommendation</h3>
            <p>
                Explore fertilizer recommendations based on
                soil conditions, crop type, temperature,
                humidity and nutrient levels.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Open Fertilizer Recommendation",
            key="fertilizer_home",
            use_container_width=True
        ):
            st.session_state.selected_page = "Fertilizer Recommendation"
            st.rerun()

    st.markdown("""
    <div style="
        margin-top: 35px;
        padding: 20px;
        background: #edf3eb;
        border-radius: 13px;
        color: #45634d;
    ">
        <b>Using AgriSense</b>
        <p style="margin-bottom:0;">
            Select an application from the sidebar to enter
            agricultural details and view its prediction.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------
# 7. Crop yield prediction
# ---------------------------------------------------------

elif page == "Crop Yield Prediction":

    show_hero(
        "CROP ANALYSIS",
        "Crop Yield Prediction",
        "Enter agricultural details to estimate crop production."
    )

    st.markdown(
        '<div class="section-heading">Agricultural Details</div>',
        unsafe_allow_html=True
    )

    # Read possible options from crop_options.pkl

    def get_option(keys, prefix=None):

        if isinstance(crop_options, dict):

            for key in keys:
                if key in crop_options:
                    values = crop_options[key]

                    if values is not None and len(values) > 0:
                        return sorted(list(values))

        # Fallback: infer encoded category names from model features

        if prefix:
            inferred = [
                str(feature).replace(prefix, "", 1)
                for feature in crop_features
                if str(feature).startswith(prefix)
            ]

            if inferred:
                return sorted(inferred)

        return []

    areas = get_option(
        ["areas", "area", "Area", "area_options", "countries"],
        "Area_"
    )

    crops = get_option(
        ["crops", "crop", "items", "Item", "crop_options"],
        "Item_"
    )

    years = get_option(
        ["years", "year", "Year", "year_options"]
    )

    if not areas or not crops:
        st.error(
            "Crop options could not be loaded. "
            "Please check crop_options.pkl."
        )
        st.stop()

    if not years:
        years = list(range(1990, 2014))

    with st.form("crop_form"):

        col1, col2 = st.columns(2)

        with col1:

            selected_area = st.selectbox(
                "Country / Area",
                areas
            )

            selected_crop = st.selectbox(
                "Crop Type",
                crops
            )

            selected_year = st.selectbox(
                "Year",
                years
            )

        with col2:

            rainfall = st.number_input(
                "Average Rainfall (mm/year)",
                min_value=0.0,
                max_value=10000.0,
                value=1000.0,
                step=10.0
            )

            pesticides = st.number_input(
                "Pesticides Used (tonnes)",
                min_value=0.0,
                max_value=1000000.0,
                value=100.0,
                step=10.0
            )

            temperature = st.number_input(
                "Average Temperature (°C)",
                min_value=-10.0,
                max_value=60.0,
                value=25.0,
                step=0.5
            )

        submitted = st.form_submit_button(
            "Predict Crop Yield",
            use_container_width=True
        )

    if submitted:

        try:

            input_data = pd.DataFrame([{
                "Area": selected_area,
                "Item": selected_crop,
                "Year": selected_year,
                "average_rain_fall_mm_per_year": rainfall,
                "pesticides_tonnes": pesticides,
                "avg_temp": temperature,
            }])

            input_encoded = pd.get_dummies(
                input_data,
                columns=["Area", "Item"],
                dtype=int
            )

            input_encoded = input_encoded.reindex(
                columns=crop_features,
                fill_value=0
            )

            prediction = crop_model.predict(input_encoded)[0]

            st.markdown("---")

            st.success("Crop yield prediction completed!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Predicted Crop Yield",
                    f"{prediction:,.2f} hg/ha"
                )

            with col2:
                st.metric(
                    "Equivalent Yield",
                    f"{prediction / 100:,.2f} tonnes/ha"
                )

            st.caption(
                "This is a machine learning estimate based on "
                "the supplied information and training dataset. "
                "Actual yields may vary."
            )

        except Exception as e:

            st.error(f"Prediction failed: {e}")


# ---------------------------------------------------------
# 8. Fertilizer recommendation
# ---------------------------------------------------------

elif page == "Fertilizer Recommendation":

    show_hero(
        "SOIL & NUTRIENT ANALYSIS",
        "Fertilizer Recommendation",
        "Provide soil and environmental details to obtain "
        "a model-based fertilizer recommendation."
    )

    st.markdown(
        '<div class="section-heading">Enter Soil Details</div>',
        unsafe_allow_html=True
    )

    # Extract category options from the trained pipeline

    try:

        preprocessor = fertilizer_model.named_steps["preprocessor"]

        categorical_encoder = (
            preprocessor.named_transformers_["cat"]
        )

        soil_options = list(categorical_encoder.categories_[0])
        crop_type_options = list(categorical_encoder.categories_[1])

    except Exception:

        soil_options = [
            "Black", "Clayey", "Loamy", "Red", "Sandy"
        ]

        crop_type_options = [
            "Barley", "Cotton", "Ground Nuts", "Maize",
            "Millets", "Oil seeds", "Paddy", "Pulses",
            "Sugarcane", "Tobacco", "Wheat"
        ]

    with st.form("fertilizer_form"):

        col1, col2 = st.columns(2)

        with col1:

            temperature = st.number_input(
                "Temperature (°C)",
                min_value=0.0,
                max_value=60.0,
                value=25.0,
                step=0.5
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=60.0,
                step=1.0
            )

            moisture = st.number_input(
                "Soil Moisture",
                min_value=0.0,
                max_value=100.0,
                value=40.0,
                step=1.0
            )

            soil_type = st.selectbox(
                "Soil Type",
                soil_options
            )

            crop_type = st.selectbox(
                "Crop Type",
                crop_type_options
            )

        with col2:

            nitrogen = st.number_input(
                "Nitrogen (N)",
                min_value=0,
                max_value=200,
                value=40
            )

            potassium = st.number_input(
                "Potassium (K)",
                min_value=0,
                max_value=200,
                value=40
            )

            phosphorous = st.number_input(
                "Phosphorous (P)",
                min_value=0,
                max_value=200,
                value=40
            )

        submitted = st.form_submit_button(
            "Recommend Fertilizer",
            use_container_width=True
        )

    if submitted:

        try:

            input_data = pd.DataFrame([{
                "Temperature": temperature,
                "Humidity": humidity,
                "Moisture": moisture,
                "Soil Type": soil_type,
                "Crop Type": crop_type,
                "Nitrogen": nitrogen,
                "Potassium": potassium,
                "Phosphorous": phosphorous,
            }])

            prediction = fertilizer_model.predict(input_data)[0]

            st.markdown("---")

            st.success("Fertilizer recommendation generated!")

            st.markdown(f"""
            <div style="
                background-color: #e8f2e6;
                border: 1px solid #cbdcc8;
                padding: 25px;
                border-radius: 15px;
                text-align: center;
                margin-top: 15px;
            ">
                <div style="
                    color: #55735a;
                    font-size: 14px;
                    font-weight: 700;
                ">
                    RECOMMENDED FERTILIZER
                </div>
                <div style="
                    color: #173f35;
                    font-size: 30px;
                    font-weight: 800;
                    margin-top: 10px;
                ">
                    {prediction}
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.caption(
                "This recommendation is generated by a machine "
                "learning model for educational purposes. "
                "It is not a substitute for soil testing or "
                "advice from an agricultural expert."
            )

        except Exception as e:

            st.error(f"Recommendation failed: {e}")

    
    

 

