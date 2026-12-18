
from service_factory import create_service

app = create_service(
    name="User Service",
    db_name="users.db",
    required_fields=["name", "email"]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
