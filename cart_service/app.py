
from service_factory import create_service

app = create_service(
    name="Cart Service",
    db_name="cart_items.db",
    required_fields=["user_id", "menu_item_id", "quantity"]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004, debug=True)
