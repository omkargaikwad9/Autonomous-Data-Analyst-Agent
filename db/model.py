from sqlalchemy import Column,Integer,String,Float,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from base import Base



class Product(Base):
    
    __tablename__= "products"

    id = Column(Integer,primary_key=True)
    name = Column(String, nullable=False)
    category = Column(String,nullable=False)
    price = Column(Float,nullable=False)

    order_list = relationship("OrderItem",back_populates="product")

    

class Orders(Base):

    __tablename__ = "orders"

    id = Column(Integer,primary_key= True)
    order_date = Column(DateTime,default=datetime.now)

    items = relationship("OrderItem",back_populates="orders")


class OrderItem(Base):

    __tablename__ = "order_items"

    id = Column(Integer,primary_key=True)
    order_id = Column(Integer,ForeignKey("orders.id"),nullable=False)
    product_id = Column(Integer,ForeignKey("products.id"),nullable=False)
    quantity = Column(Integer,nullable=False)


    orders = relationship("Orders",back_populates="items")
    product = relationship("Product",back_populates="order_list")






