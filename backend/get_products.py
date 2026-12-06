
from sqlalchemy import text
from backend.database import engine

def get_all_products():
    query = text("SELECT * FROM products")

    with engine.connect() as connection:
        result = connection.execute(query)

        products = result.mappings().all()

        for product in products:
            print("Product:", product["product_name"])
            print("Brand:", product["brand"])
            print("Price:", product["price"])
            print("Description:", product["description"])
            print("-" * 40)


if __name__ == "__main__":
    get_all_products()
