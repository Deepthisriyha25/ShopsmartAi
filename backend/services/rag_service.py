
import os
import streamlit as st

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from backend.services.langchain_retriever import ProductRetriever


# Load local environment variables
load_dotenv()


# Get Gemini API key from Streamlit Secrets or local .env
def get_gemini_api_key():
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
        if api_key:
            return api_key
    except Exception:
        pass

    return os.getenv("GEMINI_API_KEY")


class ShopSmartRAG:

    def __init__(self):

        # Initialize product retriever
        self.retriever = ProductRetriever()

        # Get API key
        gemini_api_key = get_gemini_api_key()

        if not gemini_api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing. "
                "Configure it in .env or Streamlit Secrets."
            )

        # Initialize Gemini AI
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash-lite",
            google_api_key=gemini_api_key
        )

        # Create AI prompt
        self.prompt = ChatPromptTemplate.from_template(
            """
            You are ShopSmart AI, an intelligent shopping assistant.

            Answer the customer's question using only the
            product information provided below.

            If the information is insufficient, say so honestly.

            Do not invent product details, prices,
            specifications or performance claims.

            Product Information:
            {context}

            Customer Question:
            {question}

            Provide a clear, accurate and helpful response.
            """
        )

    def get_answer(self, question):

        # Retrieve relevant products
        documents = self.retriever.search(question)

        # Prepare product context
        context = "\n\n".join(
            document.page_content for document in documents
        )

        # Prepare prompt messages
        messages = self.prompt.format_messages(
            context=context,
            question=question
        )

        # Generate Gemini response
        response = self.llm.invoke(messages)

        # Extract response text
        if isinstance(response.content, list):
            return "\n".join(
                item["text"]
                for item in response.content
                if isinstance(item, dict)
                and item.get("type") == "text"
            )

        return response.content


# Test RAG service independently
if __name__ == "__main__":

    assistant = ShopSmartRAG()

    question = "Suggest a laptop for coding under 50000"

    answer = assistant.get_answer(question)

    print("\nCustomer Question:", question)
    print("\nShopSmart AI Response:\n")
    print(answer)
