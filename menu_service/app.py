
from service_factory import create_service

app = create_service(
    name="Menu Service",
    db_name="menu_items.db",
    required_fields=["restaurant_id", "name", "price"]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)
