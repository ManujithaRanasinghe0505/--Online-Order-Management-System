from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    ForeignKey,
    DateTime
)

from sqlalchemy.sql import func

from app.database.connection import Base


class Product(Base):

    __tablename__ = "products"

    product_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_name = Column(
        String(150),
        nullable=False
    )

    description = Column(
        String,
        nullable=True
    )

    price = Column(
        Numeric(10, 2),
        nullable=False
    )

    stock_quantity = Column(
        Integer,
        nullable=False,
        default=0
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.category_id"),
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )