import requests
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_BASE_URL = "http://mock-server:5000"

def fetch_all_customers():
    all_customers = []
    page = 1
    limit = 10

    while True:
        response = requests.get(
            f"{FLASK_BASE_URL}/api/customers",
            params={"page": page, "limit": limit}
        )
        response.raise_for_status()

        data = response.json()
        customers = data["data"]

        if not customers:
            break

        all_customers.extend(customers)

        if len(all_customers) >= data["total"]:
            break

        page += 1

    return all_customers

def upsert_customers(db: Session, customers: list):
    count = 0

    for c in customers:
        existing = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()

        if existing:
            for key, value in c.items():
                setattr(existing, key, value)
        else:
            new_customer = Customer(**c)
            db.add(new_customer)

        count += 1

    db.commit()
    return count
