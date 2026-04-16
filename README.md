# ✈️ Flight Price Prediction

A machine learning project that predicts flight ticket prices based on travel details like airline, route, duration, and booking time.

---

## 📌 About the Project

This project uses a regression-based ML model to estimate flight prices. It involves end-to-end development — from data cleaning and feature engineering to building an interactive prediction app using Streamlit.

---

## 🛠️ Tech Stack

- **Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn
- **UI:** Streamlit
- **Model:** Random Forest Regressor

---

## ⚙️ How It Works

1. Raw flight data is cleaned and explored using EDA
2. Features like departure time, arrival time, duration, and stops are extracted and encoded
3. A Random Forest Regressor is trained on the processed data
4. User inputs travel details via the Streamlit app and gets an instant price prediction

---

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas numpy scikit-learn matplotlib seaborn streamlit
```

### Run the App
```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
flight-price-prediction/
│
├── app.py                  # Streamlit UI
├── model.py                # Model training and prediction
├── data/
│   └── flights.csv         # Dataset
├── notebooks/
│   └── EDA.ipynb           # Exploratory Data Analysis
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

Uses flight booking data containing features like airline name, source, destination, total stops, departure/arrival time, and ticket price.

---

## 📈 Features Used

| Feature | Description |
|---|---|
| Airline | Name of the airline |
| Source & Destination | Origin and destination city |
| Total Stops | Number of stops in the journey |
| Duration | Total flight duration |
| Dep / Arrival Time | Departure and arrival time (hour extracted) |
| Day & Month | Date of journey |

---

## 🙋‍♂️ Author

**Sujal Sharma**
- GitHub: [@Sujalsharma745](https://github.com/Sujalsharma745)
- LinkedIn: [sujal-sharma](https://www.linkedin.com/in/sujalsharma2345)
