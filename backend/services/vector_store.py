
import chromadb
from sqlalchemy import text

from backend.database import engine
from backend.services.embedding_service import EmbeddingService


class ProductVectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="products"
        )

        self.embedding_service = EmbeddingService()

    def store_products(self):

        query = text("SELECT * FROM products")

        with engine.connect() as connection:
            products = connection.execute(query).mappings().all()

        ids = []
        documents = []
        metadatas = []

        for product in products:

            product_text = (
                f"Product: {product['product_name']}. "
                f"Category: {product['category']}. "
                f"Brand: {product['brand']}. "
                f"Price: {product['price']}. "
                f"Description: {product['description']}. "
                f"Specifications: {product['specifications']}. "
                f"Rating: {product['rating']}."
            )

            ids.append(str(product["product_id"]))
            documents.append(product_text)

            metadatas.append({
                "product_name": product["product_name"],
                "brand": product["brand"] or "",
                "price": float(product["price"] or 0),
                "category": product["category"] or ""
            })

        if not documents:
            print("No products found in the database.")
            return

        embeddings = [
            self.embedding_service.create_embedding(doc)
            for doc in documents
        ]

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

        print(f"Successfully stored {len(ids)} products in ChromaDB!")


if __name__ == "__main__":

    vector_store = ProductVectorStore()
    vector_store.store_products()
