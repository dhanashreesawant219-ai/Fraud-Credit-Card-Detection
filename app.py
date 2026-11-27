from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load trained model
model = pickle.load(open(r"model\credit_card.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        V14 = float(request.form['V14'])
        V17 = float(request.form['V17'])
        V12 = float(request.form['V12'])
        V10 = float(request.form['V10'])
        V16 = float(request.form['V16'])
        # Read all input values
        features = [[V14,V17,V12,V10,V16]]
        # Prediction
        prediction = model.predict(features)

        if prediction[0] == 1:
            result = "⚠️ Fraud Transaction Detected"
        else:
            result = "✅ Legitimate Transaction"

        return render_template('index.html', prediction_text=result)

    except Exception as e:
        return render_template('index.html',
                               prediction_text=f"Error: {e}")

if __name__ == "__main__":
    app.run(debug=True)