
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

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --forest: #173f35;
        --forest-dark: #102f28;
        --leaf: #6f9476;
        --sage: #e8efe7;
        --cream: #f7f8f3;
        --ink: #24342e;
        --muted: #68776f;
        --line: #e2e8df;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: var(--ink);
    }

    .stApp {
        background: var(--cream);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: var(--forest-dark);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    [data-testid="stSidebar"] * {
        color: #f4f7f1;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #d3dfd5;
    }

    [data-testid="stSidebar"] .stRadio label {
        color: #f4f7f1;
        font-weight: 500;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] > label {
        color: #b9cbbd;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }

    .brand-mark {
        display: flex;
        align-items: center;
        gap: 11px;
        padding: 12px 4px 22px 4px;
    }

    .brand-icon {
        width: 42px;
        height: 42px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 13px;
        background: #dce9d9;
        color: var(--forest);
        font-size: 23px;
    }

    .brand-name {
        font-family: 'Manrope', sans-serif;
        font-size: 1.13rem;
        font-weight: 800;
        line-height: 1.15;
        color: #ffffff;
    }

    .brand-caption {
        color: #b9cbbd;
        font-size: 0.72rem;
        margin-top: 3px;
    }

    .sidebar-note {
        margin-top: 28px;
        padding: 14px;
        border: 1px solid rgba(255,255,255,0.13);
        border-radius: 13px;
        color: #d3dfd5;
        font-size: 0.78rem;
        line-height: 1.55;
        background: rgba(255,255,255,0.045);
    }

    .hero {
        position: relative;
        overflow: hidden;
        padding: 34px 38px;
        border-radius: 22px;
        background: linear-gradient(115deg, #173f35 0%, #285d49 70%, #527b5d 100%);
        color: white;
        margin: 4px 0 26px 0;
    }

    .hero:after {
        content: "✳";
        position: absolute;
        right: 34px;
        top: -44px;
        font-size: 220px;
        line-height: 1;
        color: rgba(255,255,255,0.07);
        transform: rotate(18deg);
    }

    .hero-eyebrow {
        color: #d5e6d5;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .hero h1 {
        color: white;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.8rem, 3.4vw, 2.65rem);
        line-height: 1.15;
        letter-spacing: -0.04em;
        margin: 0 0 12px 0;
        max-width: 680px;
    }

    .hero p {
        color: #e0ebe0;
        font-size: 1rem;
        line-height: 1.65;
        margin: 0;
        max-width: 650px;
    }

    .section-kicker {
        color: #66816c;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 6px;
    }

    .section-heading {
        font-family: 'Manrope', sans-serif;
        color: var(--forest);
        font-size: 1.55rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        margin: 0 0 6px 0;
    }

    .section-description {
        color: var(--muted);
        margin: 0 0 20px 0;
        line-height: 1.6;
    }

    .feature-card {
        height: 100%;
        padding: 23px;
        border: 1px solid var(--line);
        border-radius: 17px;
        background: #ffffff;
        box-shadow: 0 5px 18px rgba(30, 58, 43, 0.035);
    }

    .feature-icon {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 46px;
        height: 46px;
        border-radius: 14px;
        background: var(--sage);
        font-size: 23px;
        margin-bottom: 17px;
    }

    .feature-card h3 {
        color: var(--forest);
        font-family: 'Manrope', sans-serif;
        font-size: 1.08rem;
        margin: 0 0 8px 0;
    }

    .feature-card p {
        color: var(--muted);
        font-size: 0.9rem;
        line-height: 1.6;
        margin: 0;
    }

    .info-strip {
        padding: 16px 19px;
        border-left: 4px solid #7d9d78;
        border-radius: 9px;
        background: #edf2e9;
        color: #465c4c;
        font-size: 0.88rem;
        line-height: 1.6;
        margin-top: 22px;
    }

    .form-shell {
        padding: 22px 24px 12px 24px;
        border: 1px solid var(--line);
        border-radius: 17px;
        background: #ffffff;
        box-shadow: 0 5px 18px rgba(30, 58, 43, 0.035);
    }

    .form-label {
        color: var(--forest);
        font-family: 'Manrope', sans-serif;
        font-size: 0.98rem;
        font-weight: 700;
        margin: 0 0 14px 0;
    }

    div[data-testid="stFormSubmitButton"] button,
    div[data-testid="stButton"] button {
        background: var(--forest);
        color: white;
        border: 1px solid var(--forest);
        border-radius: 10px;
        font-weight: 700;
        min-height: 43px;
        transition: all 0.18s ease;
    }

    div[data-testid="stFormSubmitButton"] button:hover,
    div[data-testid="stButton"] button:hover {
        background: #285d49;
        border-color: #285d49;
        color: white;
        transform: translateY(-1px);
    }

    div[data-testid="stMetric"] {
        padding: 19px 21px;
        border: 1px solid #dce7da;
        border-radius: 15px;
        background: #f0f5ed;
    }

    div[data-testid="stMetricLabel"] {
        color: #526b58;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: var(--forest);
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
    }

    .result-heading {
        color: var(--forest);
        font-family: 'Manrope', sans-serif;
        font-size: 1.15rem;
        font-weight: 800;
        margin: 22px 0 10px 0;
    }

    .footer {
        border-top: 1px solid var(--line);
        margin-top: 42px;
        padding: 17px 0 8px 0;
        color: #849087;
        font-size: 0.77rem;
        text-align: center;
    }

    @media (max-width: 700px) {
        .hero {
            padding: 26px 23px;
        }
        .hero:after {
            right: -20px;
            font-size: 150px;
        }
        .form-shell {
            padding: 17px 15px 8px 15px;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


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

PAGES = [
    "Home",
    "Crop Yield Prediction",
    "Fertilizer Recommendation",
]


def go_to_page(destination):
    st.session_state.selected_page = destination


with st.sidebar:

    st.markdown(
        """
        <div class="brand-mark">
            <div class="brand-icon">🌱</div>
            <div>
                <div class="brand-name">AgriSense</div>
                <div class="brand-caption">Agricultural analytics</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div style='color:#b9cbbd;font-size:.74rem;font-weight:700;"
        "letter-spacing:.12em;text-transform:uppercase;margin:8px 0 10px;'>"
        "WORKSPACE</div>",
        unsafe_allow_html=True,
    )

    if "selected_page" not in st.session_state:
        st.session_state.selected_page = "Home"

    page = st.radio(
        "Navigate",
        PAGES,
        key="selected_page",
        label_visibility="collapsed",
    )

    st.markdown(
        """
        <div class="sidebar-note">
            <strong>Project note</strong><br>
            Predictions are generated by trained machine learning models.
            They are estimates and should be considered alongside
            agricultural knowledge and local soil information.
        </div>
        """,
        unsafe_allow_html=True,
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


def show_footer():

    st.markdown(
        """
        <div class="footer">
            AgriSense · Crop Yield Prediction & Fertilizer Analytics
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# 6. Home page
# ---------------------------------------------------------

if page == "Home":

    show_hero(
        "MACHINE LEARNING FOR AGRICULTURE",
        "A clearer view of your crop data.",
        "Explore crop yield estimates and fertilizer category predictions "
        "through one simple agricultural analytics application.",
    )

    show_page_intro(
        "EXPLORE THE TOOLS",
        "What would you like to analyse?",
        "Choose a module to enter the relevant agricultural details and "
        "view a model-generated result.",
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

    st.markdown(
        """
        <div class="info-strip">
            <strong>About this project:</strong> The application uses
            machine learning models trained on agricultural datasets.
            The results are intended for learning and exploration, not as
            guaranteed crop-yield outcomes or scientifically validated
            fertilizer prescriptions.
        </div>
        """,
        unsafe_allow_html=True,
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

        with result_col2:

            st.markdown(
                """
                <div class="info-strip" style="margin-top:0;">
                    This is an educational machine learning prediction
                    based on a small dataset. It is not a validated
                    fertilizer prescription. Confirm fertilizer needs
                    through soil testing and local agricultural advice.
                </div>
                """,
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------
# 9. Footer
# ---------------------------------------------------------

show_footer()

 

