
from service_factory import create_service

app = create_service(
    name="Order Service",
    db_name="orders.db",
    required_fields=["user_id", "items", "total"]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, debug=True)
