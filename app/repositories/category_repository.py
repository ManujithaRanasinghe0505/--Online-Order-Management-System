from app.database.connection import get_db
from app.models.category import Category


def create_category(r):

    with get_db() as db:

        category = Category(
            category_name=r.category_name,
            description=r.description
        )

        db.add(category)
        db.flush()

        return category.category_id


def get_categories():

    with get_db() as db:

        return [
            {
                "category_id": x.category_id,
                "category_name": x.category_name,
                "description": x.description,
                "created_at": x.created_at
            }
            for x in db.query(Category).order_by(
                Category.category_id
            ).all()
        ]


def get_category(category_id):

    with get_db() as db:

        x = db.query(Category).filter(
            Category.category_id == category_id
        ).first()

        if not x:
            return None

        return {
            "category_id": x.category_id,
            "category_name": x.category_name,
            "description": x.description,
            "created_at": x.created_at
        }


def update_category(category_id, r):

    with get_db() as db:

        x = db.query(Category).filter(
            Category.category_id == category_id
        ).first()

        if not x:
            return 0

        x.category_name = r.category_name
        x.description = r.description

        return 1


def delete_category(category_id):

    with get_db() as db:

        x = db.query(Category).filter(
            Category.category_id == category_id
        ).first()

        if not x:
            return 0

        db.delete(x)

        return 1