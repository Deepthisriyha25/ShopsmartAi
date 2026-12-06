
import os
from urllib import response
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from backend.services.langchain_retriever import ProductRetriever


load_dotenv()


class ShopSmartRAG:

    def __init__(self):

        self.retriever = ProductRetriever()

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash-lite",
            google_api_key=os.getenv("GEMINI_API_KEY"),
           
        )

        self.prompt = ChatPromptTemplate.from_template(
            """
            You are ShopSmart AI, an intelligent shopping assistant.

            Answer the customer's question using only the
            product information provided below.

            If the information is insufficient, say so honestly.
            Do not invent product details or prices.

            Product Information:
            {context}

            Customer Question:
            {question}

            Provide a clear and helpful recommendation.
            """
        )

    def get_answer(self, question):

        documents = self.retriever.search(question)

        context = "\n\n".join(
            document.page_content
            for document in documents
        )

        messages = self.prompt.format_messages(
            context=context,
            question=question
        )

        response = self.llm.invoke(messages)

        if isinstance(response.content, list):
            return "\n".join(
            item["text"]
            for item in response.content
            if isinstance(item, dict) and item.get("type") == "text"
    )

        return response.content


if __name__ == "__main__":

    assistant = ShopSmartRAG()

    question = "Suggest a laptop for coding under 50000"

    answer = assistant.get_answer(question)

    print("\nCustomer Question:", question)
    print("\nShopSmart AI Response:\n")
    print(answer)
