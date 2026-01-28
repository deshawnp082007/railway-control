from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

alerts = []

@app.route('/alert', methods=['POST'])
def alert():
    data = request.json
    alerts.append(data)
    print("🚨 ALERT:", data)
    return jsonify({"status":"received"}), 200

@app.route('/alerts')
def get_alerts():
    return jsonify(alerts)

@app.route('/')
def dashboard():
    return send_from_directory('.', 'dashboard.html')

if __name__ == "__main__":
    app.run(debug=True)