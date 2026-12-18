
from service_factory import create_service

app = create_service(
    name="Payment Service",
    db_name="payments.db",
    required_fields=["order_id", "amount", "method"]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5006, debug=True)
