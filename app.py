
import os
import joblib
import pandas as pd
import streamlit as st


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AgriSense | Smart Agriculture",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. LOAD TRAINED MODELS
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource
def load_models():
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

    return crop_model, crop_features, crop_options, fertilizer_model


try:
    (
        crop_model,
        crop_features,
        crop_options,
        fertilizer_model
    ) = load_models()

except Exception as error:
    st.error("Unable to load the trained model files.")
    st.code(str(error))
    st.stop()


# =========================================================
# 3. NATURE-INSPIRED DESIGN
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background: #f7f6ed;
    color: #263d2d;
    font-family: 'DM Sans', sans-serif;
}

/* Main content */

.block-container {
    max-width: 1150px;
    padding: 1.2rem 2rem 1.5rem 2rem;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #e9eddf;
    border-right: 1px solid #d8dfcd;
    min-width: 210px;
    max-width: 210px;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 1rem 0.8rem;
}

[data-testid="stSidebar"] * {
    color: #294b35;
}

/* Sidebar navigation without radio circles */

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 6px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    display: flex;
    align-items: center;
    padding: 9px 12px;
    border: none !important;
    border-radius: 8px;
    background: transparent !important;
    box-shadow: none !important;
    font-size: 13px;
    font-weight: 500;
    cursor: pointer;
}

/* Hide radio indicators */

[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {
    display: none !important;
}

[data-testid="stSidebar"] [role="radiogroup"] input[type="radio"] {
    display: none !important;
}

/* Sidebar hover and selected item */

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #dce5d3 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #d5e2cc !important;
    font-weight: 700;
}

/* Brand */

.brand {
    padding: 15px 0 22px 0;
}

.brand h2 {
    font-family: 'Playfair Display', serif;
    color: #315c3b;
    font-size: 28px;
    margin: 0;
}

.brand p {
    color: #72816a;
    font-size: 12px;
    margin: 2px 0 0 0;
    letter-spacing: 1px;
}

/* Hero */

.hero {
    background: linear-gradient(120deg, #284d35, #53784d);
    padding: 32px;
    border-radius: 20px;
    margin-bottom: 22px;
    color: white;
}

.hero .eyebrow {
    color: #d6e5c8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero h1 {
    color: #ffffff;
    font-family: 'Playfair Display', serif;
    font-size: 34px;
    line-height: 1.2;
    margin: 12px 0;
}

.hero p {
    color: #edf2e6;
    font-size: 14px;
    max-width: 700px;
    line-height: 1.6;
    margin-bottom: 0;
}

/* Section headings */

.section-title {
    color: #315c3b;
    font-family: 'Playfair Display', serif;
    font-size: 24px;
    font-weight: 600;
    margin-top: 22px;
    margin-bottom: 12px;
}

.section-caption {
    color: #75816e;
    font-size: 13px;
    margin-top: -6px;
    margin-bottom: 16px;
}

/* Cards */

.info-card {
    background: #fffef9;
    border: 1px solid #e3e6d9;
    border-radius: 15px;
    padding: 20px;
    min-height: 160px;
}

.info-card h3 {
    color: #315c3b;
    font-size: 19px;
    margin: 9px 0;
}

.info-card p {
    color: #6d7968;
    font-size: 13px;
    line-height: 1.6;
}

.card-icon {
    font-size: 26px;
}

/* Forms */

div[data-testid="stForm"] {
    background: #fffef9;
    border: 1px solid #e3e6d9;
    border-radius: 15px;
    padding: 20px;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background: #416b45;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background: #294d34;
    color: white;
    border: none;
}

/* Metrics */

[data-testid="stMetric"] {
    background: #fffef9;
    border: 1px solid #e3e6d9;
    padding: 15px;
    border-radius: 13px;
}

[data-testid="stMetricValue"] {
    color: #416b45;
}

/* Inputs */

.stSelectbox label,
.stNumberInput label {
    color: #35553a;
    font-weight: 600;
}

/* Result card */

.result-card {
    background: #e9efdf;
    border: 1px solid #d6e1ca;
    border-radius: 15px;
    padding: 22px;
    margin-top: 15px;
    text-align: center;
}

.result-card .result-label {
    color: #667b5b;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
}

.result-card .result-value {
    color: #315c3b;
    font-family: 'Playfair Display', serif;
    font-size: 30px;
    font-weight: 700;
    margin-top: 8px;
}

/* Divider */

hr {
    border-color: #e1e5d8;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def show_hero(eyebrow, heading, description):
    st.markdown(f"""
    <div class="hero">
        <div class="eyebrow">{eyebrow}</div>
        <h1>{heading}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def section_heading(title, caption=None):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )

    if caption:
        st.markdown(
            f'<div class="section-caption">{caption}</div>',
            unsafe_allow_html=True
        )


def get_options(dictionary, possible_keys, prefix=None):
    if isinstance(dictionary, dict):
        for key in possible_keys:
            if key in dictionary:
                values = dictionary[key]

                if values is not None:
                    if isinstance(values, dict):
                        values = list(values.keys())

                    if isinstance(values, (list, tuple, set)):
                        values = list(values)

                    if len(values) > 0:
                        return sorted(values)

    if prefix:
        values = [
            str(feature).replace(prefix, "", 1)
            for feature in crop_features
            if str(feature).startswith(prefix)
        ]

        if values:
            return sorted(values)

    return []


def make_download(data, filename):
    csv_data = pd.DataFrame([data]).to_csv(index=False)

    st.download_button(
        label="Download Prediction Report",
        data=csv_data,
        file_name=filename,
        mime="text/csv",
        use_container_width=True
    )


# =========================================================
# 5. SIDEBAR NAVIGATION
# =========================================================

PAGE_OPTIONS = {
    "🏠  Home": "Home",
    "🌾  Crop Yield Prediction": "Crop Yield Prediction",
    "🧪  Fertilizer Recommendation": "Fertilizer Recommendation",
    "📊  About the Models": "About the Models"
}

with st.sidebar:
    st.markdown("""
        <div class="brand">
            <h2>🌿 AgriSense</h2>
            <p>GROW SMARTER. FARM BETTER.</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    selected_option = st.radio(
        "NAVIGATION",
        list(PAGE_OPTIONS.keys()),
        index=0,
        label_visibility="collapsed"
    )

    page = PAGE_OPTIONS[selected_option]


# =========================================================
# 6. HOME PAGE
# =========================================================

if page == "Home":

    show_hero(
        "SMART AGRICULTURE PLATFORM",
        "A better way to understand agriculture.",
        "Explore machine learning applications that estimate "
        "crop yield and suggest fertilizers using agricultural "
        "and soil-related information."
    )

    section_heading(
        "Explore AgriSense",
        "Choose an application to get started."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <div class="card-icon">🌾</div>
            <h3>Crop Yield Prediction</h3>
            <p>
                Estimate agricultural yield using crop type,
                country, rainfall, temperature and pesticide usage.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <div class="card-icon">🧪</div>
            <h3>Fertilizer Recommendation</h3>
            <p>
                Get a model-generated fertilizer suggestion
                using soil conditions and nutrient levels.
            </p>
        </div>
        """, unsafe_allow_html=True)

    section_heading("A closer look at the project")

    a, b, c = st.columns(3)

    with a:
        st.metric("Crop dataset records", "28,242")

    with b:
        st.metric("Countries represented", "101")

    with c:
        st.metric("Crop categories", "10")

    st.markdown("---")

    st.markdown("""
    <div class="info-card">
        <h3>🌱 Why AgriSense?</h3>
        <p>
            Agricultural decisions depend on several factors.
            AgriSense brings two machine learning applications
            together in one place to demonstrate how data science
            can be applied to agricultural problems.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 7. CROP YIELD PREDICTION
# =========================================================

elif page == "Crop Yield Prediction":

    show_hero(
        "AGRICULTURAL ANALYSIS",
        "Crop Yield Prediction",
        "Enter the agricultural details below to estimate "
        "the expected crop yield."
    )

    section_heading(
        "Agricultural information",
        "Provide the details used by the trained prediction model."
    )

    areas = get_options(
        crop_options,
        ["areas", "area", "Area", "countries", "area_options"],
        "Area_"
    )

    crops = get_options(
        crop_options,
        ["crops", "crop", "items", "Item", "crop_options"],
        "Item_"
    )

    years = get_options(
        crop_options,
        ["years", "year", "Year", "year_options"]
    )

    if not areas or not crops:
        st.error(
            "Could not identify crop or country options from "
            "crop_options.pkl. Please check the saved options file."
        )
        st.stop()

    if not years:
        years = list(range(1990, 2014))

    with st.form("crop_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            selected_area = st.selectbox(
                "Country / Area",
                areas
            )

            selected_crop = st.selectbox(
                "Crop type",
                crops
            )

            selected_year = st.selectbox(
                "Year",
                years
            )

        with col2:
            rainfall = st.number_input(
                "Average rainfall (mm/year)",
                min_value=0.0,
                max_value=10000.0,
                value=1000.0,
                step=10.0
            )

            pesticides = st.number_input(
                "Pesticides used (tonnes)",
                min_value=0.0,
                max_value=1000000.0,
                value=100.0,
                step=10.0
            )

            temperature = st.number_input(
                "Average temperature (°C)",
                min_value=-10.0,
                max_value=60.0,
                value=25.0,
                step=0.5
            )

        submitted = st.form_submit_button(
            "🌾 Estimate Crop Yield",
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
                "avg_temp": temperature
            }])

            encoded_data = pd.get_dummies(
                input_data,
                columns=["Area", "Item"],
                dtype=int
            )

            encoded_data = encoded_data.reindex(
                columns=crop_features,
                fill_value=0
            )

            prediction = float(
                crop_model.predict(encoded_data)[0]
            )

            if prediction < 0:
                st.warning(
                    "The model returned a negative estimate. "
                    "Please review the input values."
                )

            else:
                st.markdown("---")

                section_heading("Your prediction")

                st.markdown(f"""
                <div class="result-card">
                    <div class="result-label">
                        ESTIMATED CROP YIELD
                    </div>
                    <div class="result-value">
                        {prediction:,.2f} hg/ha
                    </div>
                </div>
                """, unsafe_allow_html=True)

                metric1, metric2 = st.columns(2)

                with metric1:
                    st.metric(
                        "Yield in tonnes/ha",
                        f"{prediction / 100:,.2f}"
                    )

                with metric2:
                    st.metric(
                        "Selected year",
                        str(selected_year)
                    )

                section_heading("Input summary")

                summary = {
                    "Country / Area": selected_area,
                    "Crop": selected_crop,
                    "Year": selected_year,
                    "Rainfall (mm/year)": rainfall,
                    "Pesticides (tonnes)": pesticides,
                    "Temperature (°C)": temperature,
                    "Predicted yield (hg/ha)": round(prediction, 2)
                }

                st.dataframe(
                    pd.DataFrame(
                        list(summary.items()),
                        columns=["Input", "Value"]
                    ),
                    hide_index=True,
                    use_container_width=True
                )

                make_download(
                    summary,
                    "AgriSense_Crop_Yield_Report.csv"
                )

        except Exception as error:
            st.error("Unable to generate the crop yield prediction.")
            st.code(str(error))


# =========================================================
# 8. FERTILIZER RECOMMENDATION
# =========================================================

elif page == "Fertilizer Recommendation":

    show_hero(
        "SOIL & NUTRIENT ANALYSIS",
        "Fertilizer Recommendation",
        "Enter soil and environmental information to receive "
        "a fertilizer suggestion from the trained model."
    )

    section_heading(
        "Soil and crop information",
        "Provide the details below."
    )

    with st.form("fertilizer_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            soil_type = st.selectbox(
                "Soil Type",
                ["Clay", "Loamy", "Sandy", "Silt"]
            )

            soil_ph = st.number_input(
                "Soil pH", value=6.5
            )

            soil_moisture = st.number_input(
                "Soil Moisture", value=35.0
            )

            organic_carbon = st.number_input(
                "Organic Carbon", value=0.85
            )

            ec = st.number_input(
                "Electrical Conductivity", value=1.5
            )

            nitrogen = st.number_input(
                "Nitrogen Level", value=50
            )

            phosphorus = st.number_input(
                "Phosphorus Level", value=50
            )

            potassium = st.number_input(
                "Potassium Level", value=50
            )

            temperature = st.number_input(
                "Temperature", value=25.0
            )

            humidity = st.number_input(
                "Humidity", value=60.0
            )

        with col2:
            rainfall = st.number_input(
                "Rainfall", value=1500.0
            )

            crop_type = st.selectbox(
                "Crop Type",
                ["Cotton", "Maize", "Potato", "Rice",
                 "Sugarcane", "Tomato", "Wheat"]
            )

            growth_stage = st.selectbox(
                "Crop Growth Stage",
                ["Flowering", "Harvest", "Sowing", "Vegetative"]
            )

            season = st.selectbox(
                "Season",
                ["Kharif", "Rabi", "Zaid"]
            )

            irrigation = st.selectbox(
                "Irrigation Type",
                ["Canal", "Drip", "Rainfed", "Sprinkler"]
            )

            previous_crop = st.selectbox(
                "Previous Crop",
                ["Cotton", "Maize", "Potato", "Rice",
                 "Sugarcane", "Tomato", "Wheat"]
            )

            region = st.selectbox(
                "Region",
                ["Central", "East", "North", "South", "West"]
            )

            fertilizer_used = st.number_input(
                "Fertilizer Used Last Season", value=175.0
            )

            previous_yield = st.number_input(
                "Yield Last Season", value=4.5
            )

        submitted = st.form_submit_button(
            "Get Fertilizer Recommendation",
            use_container_width=True
        )

    if submitted:
        try:
            input_data = pd.DataFrame([{
                "Soil_Type": soil_type,
                "Soil_pH": soil_ph,
                "Soil_Moisture": soil_moisture,
                "Organic_Carbon": organic_carbon,
                "Electrical_Conductivity": ec,
                "Nitrogen_Level": nitrogen,
                "Phosphorus_Level": phosphorus,
                "Potassium_Level": potassium,
                "Temperature": temperature,
                "Humidity": humidity,
                "Rainfall": rainfall,
                "Crop_Type": crop_type,
                "Crop_Growth_Stage": growth_stage,
                "Season": season,
                "Irrigation_Type": irrigation,
                "Previous_Crop": previous_crop,
                "Region": region,
                "Fertilizer_Used_Last_Season": fertilizer_used,
                "Yield_Last_Season": previous_yield
            }])

            prediction = fertilizer_model.predict(input_data)[0]

            st.markdown("---")

            section_heading("Your fertilizer suggestion")

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">
                    MODEL-RECOMMENDED FERTILIZER
                </div>
                <div class="result-value">
                    {prediction}
                </div>
            </div>
            """, unsafe_allow_html=True)

            summary = input_data.copy()
            summary["Recommended Fertilizer"] = prediction

            section_heading("Input summary")

            st.dataframe(
                summary,
                hide_index=True,
                use_container_width=True
            )

            make_download(
                summary.iloc[0].to_dict(),
                "AgriSense_Fertilizer_Report.csv"
            )

        except Exception as error:
            st.error("Unable to generate the fertilizer recommendation.")
            st.code(str(error))


# =========================================================
# 9. ABOUT THE MODELS
# =========================================================

elif page == "About the Models":

    show_hero(
        "PROJECT INFORMATION",
        "Behind the predictions",
        "A look at the datasets, machine learning models and "
        "methods used in AgriSense."
    )

    section_heading("Crop yield prediction")

    st.markdown("""
    <div class="info-card">
        <h3>🌾 Crop Yield Dataset</h3>
        <p>
            The crop yield model uses agricultural information
            including country, crop type, year, rainfall,
            pesticide usage and average temperature.
        </p>
        <p>
            Three regression algorithms were evaluated:
            Linear Regression, Decision Tree and Random Forest.
            Random Forest was selected based on its performance
            on the test dataset.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Random Forest R² score", "0.9875")

    with col2:
        st.metric("Random Forest MAE", "3,461.19 hg/ha")

    st.caption(
        "These are test-set evaluation metrics, not a guarantee "
        "of prediction performance for every country or situation."
    )

    

    section_heading("Fertilizer recommendation")

    st.markdown("""
    <div class="info-card">
        <h3>🧪 Fertilizer Dataset</h3>
        <p>
            The fertilizer dataset contains 10,000 records
            with 19 input features, including soil properties,
            crop information, environmental conditions and
            previous-season details.
        </p>
        <p>
            Decision Tree, Random Forest and K-Nearest
            Neighbors (KNN) algorithms were evaluated.
            Decision Tree was selected based on its
            Macro F1-score.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Decision Tree Accuracy", "87.30%")

    with col2:
        st.metric("Macro F1-Score", "73.45%")

    st.caption(
        "These are test-set evaluation results. "
        "Performance may vary on unseen agricultural data."
    )

    st.markdown("---")

    st.markdown("""
    <div class="info-card">
        <h3>🌿 Technology used</h3>
        <p>
            Python · Pandas · Scikit-learn · Joblib · Streamlit
        </p>
        <p>
            This project demonstrates the application of
            machine learning to agricultural datasets.
        </p>
    </div>
    """, unsafe_allow_html=True)
