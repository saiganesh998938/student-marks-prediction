from flask import Flask, render_template, request
import pickle
import os

app = Flask(__name__)

# Load trained model
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = pickle.load(open(model_path, "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    study = float(request.form['study'])
    sleep = float(request.form['sleep'])
    attendance = float(request.form['attendance'])

    prediction = model.predict([[study, sleep, attendance]])

    result = round(prediction[0],2)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)