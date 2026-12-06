
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


class ProductRetriever:

    def __init__(self):

        # Load the same embedding model used for storing products
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        # Connect LangChain to our existing ChromaDB collection
        self.vector_store = Chroma(
            collection_name="products",
            embedding_function=self.embeddings,
            persist_directory="./chroma_db"
        )

        # Create a retriever
        self.retriever = self.vector_store.as_retriever(
            search_kwargs={"k": 3}
        )

    def search(self, question):

        documents = self.retriever.invoke(question)

        return documents


if __name__ == "__main__":

    product_retriever = ProductRetriever()

    question = question = "Suggest a traditional jhumka under 500"

    results = product_retriever.search(question)

    print("\nQuestion:", question)
    print("\nRetrieved Products:\n")

    for document in results:
        print(document.page_content)
        print("Metadata:", document.metadata)
        print("-" * 50)

