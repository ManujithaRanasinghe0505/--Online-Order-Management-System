from app.database.connection import get_db
from app.models.product import Product


def product_to_dict(x):

    return {
        "product_id": x.product_id,
        "product_name": x.product_name,
        "description": x.description,
        "price": x.price,
        "stock_quantity": x.stock_quantity,
        "category_id": x.category_id,
        "created_at": x.created_at
    }


def create_product(r):

    with get_db() as db:

        product = Product(
            product_name=r.product_name,
            description=r.description,
            price=r.price,
            stock_quantity=r.stock_quantity,
            category_id=r.category_id
        )

        db.add(product)
        db.flush()

        return product.product_id


def get_products(category_id=None):

    with get_db() as db:

        query = db.query(Product)

        if category_id is not None:
            query = query.filter(
                Product.category_id == category_id
            )

        products = query.order_by(
            Product.product_id
        ).all()

        return [product_to_dict(x) for x in products]


def get_product(product_id):

    with get_db() as db:

        x = db.query(Product).filter(
            Product.product_id == product_id
        ).first()

        return product_to_dict(x) if x else None


def update_product(product_id, r):

    with get_db() as db:

        x = db.query(Product).filter(
            Product.product_id == product_id
        ).first()

        if not x:
            return 0

        x.product_name = r.product_name
        x.description = r.description
        x.price = r.price
        x.stock_quantity = r.stock_quantity
        x.category_id = r.category_id

        return 1


def delete_product(product_id):

    with get_db() as db:

        x = db.query(Product).filter(
            Product.product_id == product_id
        ).first()

        if not x:
            return 0

        db.delete(x)

        return 1