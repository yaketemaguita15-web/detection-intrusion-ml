from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

@app.route("/", methods=["GET"])
def home():
    return "API de détection d'intrusion réseau — utilisez POST /predict"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    try:
        features = np.array([[
            data["ip_proto"],
            data["tcp_srcport"],
            data["tcp_dstport"],
            data["frame_len"]
        ]])
    except KeyError as e:
        return jsonify({"error": f"Champ manquant : {e}"}), 400

    features_scaled = scaler.transform(features)
    prediction = model.predict(features_scaled)[0]
    label = "Attaque" if prediction == 1 else "Normal"

    return jsonify({
        "prediction": int(prediction),
        "label": label
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)