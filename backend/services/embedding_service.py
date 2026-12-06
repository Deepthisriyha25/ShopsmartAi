
from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self):
        print("Loading Hugging Face embedding model...")

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        print("Embedding model loaded successfully!")

    def create_embedding(self, text):
        embedding = self.model.encode(text)

        return embedding.tolist()


if __name__ == "__main__":

    embedding_service = EmbeddingService()

    sample_text = "HP Pavilion laptop suitable for coding"

    vector = embedding_service.create_embedding(sample_text)

    print("Original text:", sample_text)
    print("Vector length:", len(vector))
    print("First 5 values:", vector[:5])
