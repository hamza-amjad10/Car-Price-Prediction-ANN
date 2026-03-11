# 🚗 Car Price Prediction App

A Machine Learning web application that predicts the price of a used car using an Artificial Neural Network (ANN). Built with **FastAPI** for the backend and **Streamlit** for the frontend.

---

## 📌 Project Overview

This project uses a trained ANN model to predict used car prices based on features like car name, year, fuel type, transmission, and more.

---

## 🛠️ Tech Stack

- **Python**
- **TensorFlow / Keras** — ANN Model
- **FastAPI** — REST API Backend
- **Streamlit** — Frontend Web App
- **Pandas** — Data Processing
- **Scikit-learn** — Feature Scaling (StandardScaler)
- **Pickle** — Model & Scaler Serialization

---

## 📁 Project Structure

```
Car_Price_Prediction_ANN/
│
├── models/
│   ├── Car_Price_ANN.keras       # Trained ANN model
│   ├── scaler_x.pkl              # Feature scaler
│   ├── scaler_y.pkl              # Target scaler
│   └── training_columns.pkl     # Training columns for alignment
│
├── WebApp/
│   ├── Backend.py               # FastAPI app
│   └── web_app.py               # Streamlit frontend
│
├── Car_Price_Prediction.ipynb   # Model training notebook
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/Car_Price_Prediction_ANN.git
cd Car_Price_Prediction_ANN
```

2. **Create virtual environment**
```bash
python -m venv env
env\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## 🚀 Run the App

**Step 1 — Start FastAPI backend:**
```bash
uvicorn WebApp.Backend:app --reload
```

**Step 2 — Start Streamlit frontend:**
```bash
streamlit run WebApp/web_app.py
```

Then open `http://localhost:8501` in your browser.

---

## 📊 Input Features

| Feature | Description |
|---|---|
| Name | Car brand (e.g. Maruti, Honda) |
| Year | Manufacturing year (1983–2025) |
| KM Driven | Total kilometers driven |
| Seller Type | Individual / Dealer / Trustmark Dealer |
| Fuel | Petrol / Diesel / CNG / LPG |
| Transmission | Manual / Automatic |
| Owner | First / Second / Third Owner etc. |
| Mileage | Fuel efficiency (kmpl) |
| Engine | Engine capacity (CC) |
| Max Power | Maximum power (bhp) |
| Seats | Number of seats |

---

## 📬 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/about` | About |
| POST | `/predict` | Predict car price |

---

## 👨‍💻 Author

Made with ❤️ by **[Your Name]**
