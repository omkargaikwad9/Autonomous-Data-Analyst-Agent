import random
from datetime import datetime, timedelta

from base import engine,SessionLocal
from model import Base,Product,Orders,OrderItem



def create_tables():
    Base.metadata.create_all(bind=engine)



def seed_product(db):
    categories = ["Electronics", "Clothing", "Fitness", "Books"]

    products = []

    for i in range(20):
        product = Product(
            name = f"product_{i+1}",
            category = random.choice(categories),
            price = random.uniform(10,500)
        )

        products.append(product)


    db.add_all(products)
    db.commit()


def seed_orders(db):
    products = db.query(Product).all()

    for _ in range(100):
        order = Orders(
            order_date = datetime.utcnow() - timedelta(days=random.randint(0, 60))
        )
        
        db.add(order)
        db.commit()


        for _ in range (random.randint(1,5)):
            item = OrderItem(
                order_id = order.id,
                product_id = random.choice(products).id,
                quantity= random.randint(1,5)
            )

            db.add(item)

        db.commit()




def run():
    create_tables()
    db= SessionLocal()
    seed_product(db)
    seed_orders(db)
    db.close()
    print("Database Succesfully Created")



if __name__ == "__main__":
    run()