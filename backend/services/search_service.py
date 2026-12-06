
from backend.services.vector_store import ProductVectorStore


class ProductSearchService:

    def __init__(self):
        self.vector_store = ProductVectorStore()

    def search_products(self, user_query, number_of_results=3):

        query_embedding = (
            self.vector_store.embedding_service
            .create_embedding(user_query)
        )

        results = self.vector_store.collection.query(
            query_embeddings=[query_embedding],
            n_results=number_of_results
        )

        products = []

        for i in range(len(results["ids"][0])):

            product = {
                "product_id": results["ids"][0][i],
                "description": results["documents"][0][i],
                "details": results["metadatas"][0][i],
                "distance": results["distances"][0][i]
            }

            products.append(product)

        return products


if __name__ == "__main__":

    search_service = ProductSearchService()

    user_query = "I need a laptop for programming"

    results = search_service.search_products(user_query)

    print("\nSearch Query:", user_query)
    print("\nRecommended Products:\n")

    for product in results:
        print("Product:", product["details"]["product_name"])
        print("Price:", product["details"]["price"])
        print("Description:", product["description"])
        print("Distance:", product["distance"])
        print("-" * 50)
