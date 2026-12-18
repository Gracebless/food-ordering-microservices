
from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

SERVICES = {
    "users": os.getenv("USER_SERVICE_URL", "http://127.0.0.1:5001"),
    "restaurants": os.getenv("RESTAURANT_SERVICE_URL", "http://127.0.0.1:5002"),
    "menu": os.getenv("MENU_SERVICE_URL", "http://127.0.0.1:5003"),
    "cart": os.getenv("CART_SERVICE_URL", "http://127.0.0.1:5004"),
    "orders": os.getenv("ORDER_SERVICE_URL", "http://127.0.0.1:5005"),
    "payments": os.getenv("PAYMENT_SERVICE_URL", "http://127.0.0.1:5006"),
    "tracking": os.getenv("TRACKING_SERVICE_URL", "http://127.0.0.1:5007"),
    "deliveries": os.getenv("DELIVERY_SERVICE_URL", "http://127.0.0.1:5008")
}

@app.route("/")
def home():
    return jsonify({
        "application": "Online Food Ordering System",
        "gateway": "running",
        "services": list(SERVICES.keys())
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/api/<service>", defaults={"record_id": None},
           methods=["GET", "POST"])
@app.route("/api/<service>/<int:record_id>",
           methods=["GET", "PUT", "PATCH", "DELETE"])
def gateway(service, record_id):
    if service not in SERVICES:
        return jsonify({"error": "Unknown service"}), 404

    url = SERVICES[service] + "/records"

    if record_id is not None:
        url += "/" + str(record_id)

    try:
        response = requests.request(
            method=request.method,
            url=url,
            json=request.get_json(silent=True),
            timeout=30
        )
        return (
            response.content,
            response.status_code,
            {"Content-Type": "application/json"}
        )
    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
