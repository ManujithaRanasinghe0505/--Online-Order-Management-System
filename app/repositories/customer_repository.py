from app.database.connection import get_db
from app.models.customer import Customer


def customer_to_dict(x):

    return {
        "customer_id": x.customer_id,
        "full_name": x.full_name,
        "email": x.email,
        "contact_number": x.contact_number,
        "delivery_address": x.delivery_address,
        "created_at": x.created_at
    }


def create_customer(r):

    with get_db() as db:

        customer = Customer(
            full_name=r.full_name,
            email=str(r.email),
            contact_number=r.contact_number,
            delivery_address=r.delivery_address
        )

        db.add(customer)
        db.flush()

        return customer.customer_id


def get_customers():

    with get_db() as db:

        customers = db.query(Customer).order_by(
            Customer.customer_id
        ).all()

        return [customer_to_dict(x) for x in customers]


def get_customer(customer_id):

    with get_db() as db:

        x = db.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        return customer_to_dict(x) if x else None


def update_customer(customer_id, r):

    with get_db() as db:

        x = db.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if not x:
            return 0

        x.full_name = r.full_name
        x.email = str(r.email)
        x.contact_number = r.contact_number
        x.delivery_address = r.delivery_address

        return 1


def delete_customer(customer_id):

    with get_db() as db:

        x = db.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if not x:
            return 0

        db.delete(x)

        return 1