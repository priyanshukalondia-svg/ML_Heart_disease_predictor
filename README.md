# 🫀 Heart Disease Predictor

> A machine learning web application that predicts the risk of heart disease based on clinical parameters — built by **Priyanshu Kalondia**.

---

## 🚀 Live Demo

Run the app locally with Streamlit (see setup below).

---

## 📌 About the Project

This project uses a **K-Nearest Neighbors (KNN)** classifier trained on a heart disease dataset to predict whether a patient is at **high or low risk** of heart disease based on their medical inputs.

The app is built with **Streamlit** for a clean, interactive web interface.

---

## 🧠 Features

- 🔢 Input key clinical parameters via sliders and dropdowns
- ⚡ Real-time prediction using a pre-trained KNN model
- ✅ Clear risk output — High Risk or Low Risk
- 🎨 Clean, minimal UI with light theme

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python 3 |
| ML Model | K-Nearest Neighbors (KNN) |
| Web Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Model Persistence | Joblib / Pickle |
| Preprocessing | StandardScaler |

---

## 📂 Project Structure

```
ML_Heart_disease_predictor/
│
├── app.py                  # Streamlit web application
├── HeartdiseaseFinal.ipynb # Model training & EDA notebook
├── knn_heart_model.pkl     # Trained KNN model
├── heart_scaler.pkl        # Fitted StandardScaler
├── heart_columns.pkl       # Expected feature columns
└── README.md
```

---

## ⚙️ Setup & Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/priyanshukalondia-svg/ML_Heart_disease_predictor.git
cd ML_Heart_disease_predictor
```

### 2. Install dependencies
```bash
pip install streamlit pandas numpy scikit-learn joblib
```

### 3. Run the app
```bash
streamlit run app.py
```

Then open **http://localhost:8501** in your browser.

---

## 🧪 Input Parameters

| Parameter | Description |
|-----------|-------------|
| Age | Patient age (18–100) |
| Sex | M / F |
| Chest Pain Type | ATA / NAP / TA / ASY |
| Resting Blood Pressure | mm Hg |
| Cholesterol | mg/dL |
| Fasting Blood Sugar | > 120 mg/dL or not |
| Resting ECG | Normal / ST / LVH |
| Max Heart Rate | BPM |
| Exercise-Induced Angina | Yes / No |
| Oldpeak (ST Depression) | 0.0 – 6.0 |
| ST Slope | Up / Flat / Down |

---

## 📊 Model Info

- **Algorithm:** K-Nearest Neighbors (KNN)
- **Preprocessing:** One-hot encoding for categorical features + StandardScaler normalisation
- **Output:** Binary classification — `1` (High Risk) / `0` (Low Risk)

---

## ⚠️ Disclaimer

> This application is built for **educational purposes only** and is **not a substitute for professional medical advice, diagnosis, or treatment**. Always consult a qualified healthcare provider.

---

## 👤 Author

**Priyanshu Kalondia**
- GitHub: [@priyanshukalondia-svg](https://github.com/priyanshukalondia-svg)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
