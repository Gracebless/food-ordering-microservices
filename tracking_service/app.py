
from service_factory import create_service

app = create_service(
    name="Tracking Service",
    db_name="tracking_updates.db",
    required_fields=["order_id", "status"]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5007, debug=True)
