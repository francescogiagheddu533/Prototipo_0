from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column,relationship
from sqlalchemy import ForeignKey, DateTime
from typing import List
from datetime import datetime


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "User"
    id:Mapped[int] = mapped_column(primary_key=True)
    username:Mapped[str] = mapped_column(nullable=False, unique=True)
    password:Mapped[str] = mapped_column(nullable=False)
    phoneNumber:Mapped[str] = mapped_column(nullable=False)
    email:Mapped[str] = mapped_column(nullable=False)
    role:Mapped[str] = mapped_column(default="user", nullable=False) # user, admin

    order:Mapped[List["Order"]] = relationship(back_populates="user")

class Order(Base):
    __tablename__ = "Order"
    id:Mapped[int] = mapped_column(primary_key=True)
    date:Mapped[DateTime] = mapped_column(DateTime, nullable=False, default=datetime.now())
    user_id:Mapped[int] = mapped_column(ForeignKey("User.id"), nullable=False)
    state:Mapped[str] = mapped_column(nullable=False, default="in attesa")
    deliveryTime:Mapped[DateTime] = mapped_column(DateTime, nullable=False)

    items:Mapped[List["Item"]] = relationship(back_populates="order")   # order è la colonna order in Item
    user:Mapped[List["User"]] = relationship(back_populates="order")

class Item(Base):
    __tablename__ = "Item"
    id:Mapped[int] = mapped_column(primary_key=True)
    order_id:Mapped[int] = mapped_column(ForeignKey("Order.id"), nullable=False) # item è la colonna in Orders
    product:Mapped[str] = mapped_column(nullable=False)    # mapped_column(ForeignKey("Product.name"),nullable=False)
    price:Mapped[float] = mapped_column(nullable=False)
    quantity:Mapped[int] = mapped_column(nullable=False)

    order:Mapped["Order"] = relationship(back_populates="items")

class Product(Base):
    __tablename__ = "Product"
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(nullable=False, unique=True)
    price:Mapped[float] = mapped_column(nullable=False)
    avaible:Mapped[bool] = mapped_column(nullable=False)


# -------- Creazione / aggiornamento delle tabelle nel database -----------------------
# (per aggiornare è necessario fare il DROP delle tabelle da pg admin)

# from connect_db import engine
# Base.metadata.create_all(bind=engine)
 