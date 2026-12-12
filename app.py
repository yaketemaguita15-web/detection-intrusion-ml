from flask import Flask, request, jsonify, render_template_string
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

PAGE = """
<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Détection d'intrusion réseau</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 500px; margin: 40px auto; padding: 0 20px; }
    h1 { font-size: 22px; }
    label { display: block; margin-top: 12px; font-weight: bold; }
    input { width: 100%; padding: 6px; margin-top: 4px; box-sizing: border-box; }
    button { margin-top: 20px; padding: 10px 20px; background: #2f5496; color: white; border: none; border-radius: 4px; cursor: pointer; }
    button:hover { background: #1f3864; }
    .result { margin-top: 20px; padding: 15px; border-radius: 4px; font-weight: bold; }
    .normal { background: #d4edda; color: #155724; }
    .attaque { background: #f8d7da; color: #721c24; }
  </style>
</head>
<body>
  <h1>Détection d'intrusion réseau (démo)</h1>
  <form method="POST">
    <label>Protocole IP (ip.proto)</label>
    <input type="number" name="ip_proto" value="{{ ip_proto }}" required>

    <label>Port source (tcp.srcport)</label>
    <input type="number" name="tcp_srcport" value="{{ tcp_srcport }}" required>

    <label>Port destination (tcp.dstport)</label>
    <input type="number" name="tcp_dstport" value="{{ tcp_dstport }}" required>

    <label>Taille du paquet (frame.len)</label>
    <input type="number" name="frame_len" value="{{ frame_len }}" required>

    <button type="submit">Prédire</button>
  </form>

  {% if label %}
  <div class="result {{ 'attaque' if label == 'Attaque' else 'normal' }}">
    Résultat : {{ label }}
  </div>
  {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    label = None
    ip_proto, tcp_srcport, tcp_dstport, frame_len = 6, 45495, 80, 1514

    if request.method == "POST":
        ip_proto = int(request.form["ip_proto"])
        tcp_srcport = int(request.form["tcp_srcport"])
        tcp_dstport = int(request.form["tcp_dstport"])
        frame_len = int(request.form["frame_len"])

        features = np.array([[ip_proto, tcp_srcport, tcp_dstport, frame_len]])
        features_scaled = scaler.transform(features)
        prediction = model.predict(features_scaled)[0]
        label = "Attaque" if prediction == 1 else "Normal"

    return render_template_string(
        PAGE, label=label,
        ip_proto=ip_proto, tcp_srcport=tcp_srcport,
        tcp_dstport=tcp_dstport, frame_len=frame_len
    )

@app.route("/predict", methods=["POST"])
def predict_api():
    data = request.json
    try:
        features = np.array([[
            data["ip_proto"], data["tcp_srcport"],
            data["tcp_dstport"], data["frame_len"]
        ]])
    except KeyError as e:
        return jsonify({"error": f"Champ manquant : {e}"}), 400

    features_scaled = scaler.transform(features)
    prediction = model.predict(features_scaled)[0]
    label = "Attaque" if prediction == 1 else "Normal"
    return jsonify({"prediction": int(prediction), "label": label})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)