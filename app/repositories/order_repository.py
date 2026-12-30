from app.database.connection import get_db

from app.models.order import Order, OrderItem
from app.models.product import Product
from app.models.customer import Customer


def create_order(r):

    with get_db() as db:

        customer = db.query(Customer).filter(
            Customer.customer_id == r.customer_id
        ).first()

        if not customer:
            raise ValueError("Customer not found")

        total = 0
        lines = []

        for item in r.items:

            product = db.query(Product).filter(
                Product.product_id == item.product_id
            ).with_for_update().first()

            if not product:
                raise ValueError(
                    f"Product {item.product_id} not found"
                )

            if item.quantity > product.stock_quantity:
                raise ValueError(
                    f"Insufficient stock for product {item.product_id}"
                )

            subtotal = product.price * item.quantity

            total += subtotal

            lines.append(
                (product, item.quantity, product.price, subtotal)
            )

        order = Order(
            customer_id=r.customer_id,
            total_amount=total,
            order_status="Pending"
        )

        db.add(order)
        db.flush()

        for product, quantity, price, subtotal in lines:

            order_item = OrderItem(
                order_id=order.order_id,
                product_id=product.product_id,
                quantity=quantity,
                unit_price=price,
                subtotal=subtotal
            )

            db.add(order_item)

            product.stock_quantity -= quantity

        db.flush()

        return order.order_id


def get_orders(customer_id=None):

    with get_db() as db:

        query = db.query(Order)

        if customer_id is not None:
            query = query.filter(
                Order.customer_id == customer_id
            )

        orders = query.order_by(Order.order_id).all()

        return [
            {
                "order_id": x.order_id,
                "customer_id": x.customer_id,
                "order_date": x.order_date,
                "total_amount": x.total_amount,
                "order_status": x.order_status
            }
            for x in orders
        ]


def get_order(order_id):

    with get_db() as db:

        order = db.query(Order).filter(
            Order.order_id == order_id
        ).first()

        if not order:
            return None

        items = db.query(OrderItem).filter(
            OrderItem.order_id == order_id
        ).all()

        return {
            "order_id": order.order_id,
            "customer_id": order.customer_id,
            "order_date": order.order_date,
            "total_amount": order.total_amount,
            "order_status": order.order_status,

            "items": [
                {
                    "order_item_id": x.order_item_id,
                    "order_id": x.order_id,
                    "product_id": x.product_id,
                    "quantity": x.quantity,
                    "unit_price": x.unit_price,
                    "subtotal": x.subtotal
                }
                for x in items
            ]
        }


def update_status(order_id, status):

    with get_db() as db:

        order = db.query(Order).filter(
            Order.order_id == order_id,
            Order.order_status != "Cancelled"
        ).first()

        if not order:
            return 0

        order.order_status = status

        return 1


def cancel_order(order_id):

    with get_db() as db:

        order = db.query(Order).filter(
            Order.order_id == order_id
        ).with_for_update().first()

        if not order:
            return 0

        if order.order_status in (
            "Cancelled",
            "Shipped",
            "Delivered"
        ):
            raise ValueError("This order cannot be cancelled")

        items = db.query(OrderItem).filter(
            OrderItem.order_id == order_id
        ).all()

        for item in items:

            product = db.query(Product).filter(
                Product.product_id == item.product_id
            ).with_for_update().first()

            if product:
                product.stock_quantity += item.quantity

        order.order_status = "Cancelled"

        return 1