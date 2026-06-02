
from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load('irrigation_model.pkl')
crop_encoder = joblib.load('crop_encoder.pkl')
soil_encoder = joblib.load('soil_encoder.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    soil=float(request.form['soil_moisture'])
    temp=float(request.form['temperature'])
    hum=float(request.form['humidity'])
    rain=float(request.form['rainfall'])
    crop=request.form['crop_type']
    soil_type=request.form['soil_type']

    pred=model.predict([[soil,temp,hum,rain,
                         crop_encoder.transform([crop])[0],
                         soil_encoder.transform([soil_type])[0]]])[0]

    result='Irrigation Required' if pred==1 else 'No Irrigation Required'
    return render_template('result.html', result=result)

if __name__=='__main__':
    app.run(debug=True)
