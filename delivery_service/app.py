
from service_factory import create_service

app = create_service(
    name="Delivery Service",
    db_name="deliveries.db",
    required_fields=["order_id", "partner_name"]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5008, debug=True)
