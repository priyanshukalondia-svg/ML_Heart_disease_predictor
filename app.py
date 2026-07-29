import streamlit as st
import pandas as pd
import joblib

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Heart Disease Predictor | Priyanshu",
    page_icon="🫀",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Background */
    .stApp {
        background: #f4f6fb;
        min-height: 100vh;
    }

    /* Card wrapper */
    .card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 2rem 2.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }

    /* Header */
    .header-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1e1b4b;
        margin: 0;
        line-height: 1.2;
    }
    .header-sub {
        font-size: 1rem;
        color: #64748b;
        margin-top: 0.4rem;
    }
    .badge {
        display: inline-block;
        background: #ede9fe;
        border: 1px solid #c4b5fd;
        color: #6d28d9;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 999px;
        margin-bottom: 1rem;
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }

    /* Section labels */
    .section-label {
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #94a3b8;
        margin-bottom: 0.8rem;
    }

    /* Override Streamlit label colour */
    label, .stSlider label, .stSelectbox label, .stNumberInput label {
        color: #374151 !important;
        font-size: 0.875rem !important;
        font-weight: 500 !important;
    }

    /* Predict button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #7c3aed, #a855f7);
        color: #ffffff;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 0;
        font-size: 1rem;
        font-weight: 600;
        letter-spacing: 0.03em;
        cursor: pointer;
        transition: opacity 0.2s ease, transform 0.1s ease;
        margin-top: 0.5rem;
    }
    .stButton > button:hover {
        opacity: 0.88;
        transform: translateY(-1px);
    }

    /* Result boxes */
    .result-high {
        background: rgba(239, 68, 68, 0.15);
        border: 1px solid rgba(239, 68, 68, 0.4);
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        color: #fca5a5;
        font-size: 1rem;
        font-weight: 600;
        text-align: center;
    }
    .result-low {
        background: rgba(34, 197, 94, 0.15);
        border: 1px solid rgba(34, 197, 94, 0.4);
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        color: #86efac;
        font-size: 1rem;
        font-weight: 600;
        text-align: center;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #94a3b8;
        font-size: 0.78rem;
        margin-top: 2rem;
        padding-bottom: 1rem;
    }

    /* Hide Streamlit default branding */
    #MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Load model artifacts ──────────────────────────────────────────────────────
model            = joblib.load("knn_heart_model.pkl")
scaler           = joblib.load("heart_scaler.pkl")
expected_columns = joblib.load("heart_columns.pkl")

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="badge">🫀 ML Powered</div>', unsafe_allow_html=True)
st.markdown('<p class="header-title">Heart Disease Predictor</p>', unsafe_allow_html=True)
st.markdown('<p class="header-sub">By <strong style="color:#6d28d9;">Priyanshu</strong> &nbsp;·&nbsp; KNN Classifier Model</p>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ── Input form ────────────────────────────────────────────────────────────────
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<p class="section-label">👤 Personal Information</p>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    age = st.slider("Age", 18, 100, 40)
with col2:
    sex = st.selectbox("Sex", ["M", "F"])

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<p class="section-label">🩺 Clinical Measurements</p>', unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    resting_bp  = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
    cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
with col4:
    max_hr    = st.slider("Max Heart Rate", 60, 220, 150)
    oldpeak   = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)

fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1], format_func=lambda x: "Yes (>120 mg/dL)" if x == 1 else "No (≤120 mg/dL)")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<p class="section-label">📈 ECG & Stress Test Results</p>', unsafe_allow_html=True)

col5, col6 = st.columns(2)
with col5:
    chest_pain      = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
    resting_ecg     = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
with col6:
    exercise_angina = st.selectbox("Exercise-Induced Angina", ["N", "Y"])
    st_slope        = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

st.markdown('</div>', unsafe_allow_html=True)

# ── Predict ───────────────────────────────────────────────────────────────────
if st.button("🔍 Predict Heart Disease Risk"):

    raw_input = {
        'Age':          age,
        'RestingBP':    resting_bp,
        'Cholesterol':  cholesterol,
        'FastingBS':    fasting_bs,
        'MaxHR':        max_hr,
        'Oldpeak':      oldpeak,
        'Sex_'           + sex:             1,
        'ChestPainType_' + chest_pain:      1,
        'RestingECG_'    + resting_ecg:     1,
        'ExerciseAngina_'+ exercise_angina: 1,
        'ST_Slope_'      + st_slope:        1,
    }

    input_df = pd.DataFrame([raw_input])
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0
    input_df     = input_df[expected_columns]
    scaled_input = scaler.transform(input_df)
    prediction   = model.predict(scaled_input)[0]

    st.markdown("<br>", unsafe_allow_html=True)
    if prediction == 1:
        st.markdown('<div class="result-high">⚠️ &nbsp; High Risk of Heart Disease &nbsp; — Please consult a cardiologist.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="result-low">✅ &nbsp; Low Risk of Heart Disease &nbsp; — Keep up the healthy habits!</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown('<div class="footer">Built by Priyanshu &nbsp;·&nbsp; For educational purposes only — not a medical diagnosis.</div>', unsafe_allow_html=True)