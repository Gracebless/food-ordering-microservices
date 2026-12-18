
from service_factory import create_service

app = create_service(
    name="Restaurant Service",
    db_name="restaurants.db",
    required_fields=["name", "location"],
    seed_data=[
        {"name": "Campus Cafe", "location": "Karunya Campus"},
        {"name": "Food Palace", "location": "Coimbatore"},
        {"name": "Spicy Hub", "location": "Coimbatore"}
    ]
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
