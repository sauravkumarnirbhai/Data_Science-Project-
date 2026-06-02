# 🌱 Smart Irrigation System using Machine Learning

An intelligent irrigation recommendation system that predicts whether irrigation is required based on environmental and agricultural parameters such as soil moisture, temperature, humidity, rainfall, crop type, and soil type.

## 🚀 Features

- Predicts irrigation requirements using Machine Learning
- User-friendly Flask web interface
- Supports multiple crop types and soil types
- Random Forest Classification model
- Real-time prediction through web application
- Easy deployment and customization

---

## 📌 Project Overview

Traditional irrigation methods often lead to water wastage and inefficient crop management. This project uses Machine Learning to automate irrigation decisions based on agricultural and environmental conditions.

The system analyzes:

- Soil Moisture
- Temperature
- Humidity
- Rainfall
- Crop Type
- Soil Type

and predicts:

✅ Irrigation Required  
❌ No Irrigation Required

---

## 🏗️ System Architecture

```text
Dataset
   ↓
Data Preprocessing
   ↓
Label Encoding
   ↓
Random Forest Model
   ↓
Model Training
   ↓
Model Serialization (Joblib)
   ↓
Flask Web Application
   ↓
Prediction Result
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| Flask | Web Framework |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Scikit-Learn | Machine Learning |
| Joblib | Model Saving & Loading |
| HTML/CSS | Frontend Interface |

---

## 📂 Project Structure

```text
Smart_Irrigation_Project/
│
├── app.py
├── train_model.py.py
├── requirements.txt
├── irrigation_dataset_5000_records.csv
├── irrigation_model.pkl
├── crop_encoder.pkl
├── soil_encoder.pkl
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│
└── README.md
```

---

## 📊 Machine Learning Model

### Algorithm Used

**Random Forest Classifier**

Reasons for selection:

- High Accuracy
- Handles Mixed Data Types
- Robust Against Overfitting
- Works Well on Agricultural Datasets

---

## 📥 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/smart-irrigation-system.git

cd smart-irrigation-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Train Model

Make sure the dataset is available in the project directory.

Run:

```bash
python train_model.py.py
```

Output files generated:

```text
irrigation_model.pkl
crop_encoder.pkl
soil_encoder.pkl
```

---

## ▶️ Run Flask Application

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

---

## 📸 Application Workflow

1. Enter Soil Moisture
2. Enter Temperature
3. Enter Humidity
4. Enter Rainfall
5. Select Crop Type
6. Select Soil Type
7. Click Predict
8. View Irrigation Recommendation

---

## 📈 Dataset Information

Dataset contains:

- 5000+ Records
- Crop Types
- Soil Types
- Soil Moisture Values
- Temperature Values
- Humidity Values
- Rainfall Values
- Irrigation Status

Target Variable:

```text
irrigation
```

Values:

```text
1 = Irrigation Required
0 = No Irrigation Required
```

---

## 🎯 Future Enhancements

- IoT Sensor Integration
- Real-Time Weather API
- Mobile Application
- Smart Water Pump Automation
- Deep Learning Models
- Cloud Deployment
- SMS Notifications

---

## 🧪 Sample Prediction

| Input Parameter | Value |
|---------------|--------|
| Soil Moisture | 25 |
| Temperature | 32°C |
| Humidity | 60% |
| Rainfall | 10 mm |
| Crop Type | Wheat |
| Soil Type | Loamy |

### Output

```text
Irrigation Required
```

---

## 👨‍💻 Author

**Saurav Kumar Nirbhai**

Master of Technology (M.Tech in CSE)

Emaii-sauravkumarnirbhai1997@gmail.com

contact- 7837209948

