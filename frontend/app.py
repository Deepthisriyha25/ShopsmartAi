
import streamlit as st
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from backend.services.rag_service import ShopSmartRAG
from backend.services.vector_store import ProductVectorStore



# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ShopSmart AI",
    page_icon="🛍️",
    layout="wide"
)


# ---------------- INITIALIZE AI ----------------

@st.cache_resource(show_spinner="Initializing ShopSmart AI...")
def load_assistant():

    # Fetch products from TiDB and update ChromaDB
    vector_store = ProductVectorStore()
    vector_store.store_products()

    # Initialize RAG assistant
    assistant = ShopSmartRAG()

    return assistant


try:
    assistant = load_assistant()
except Exception:
    st.error(
        "Unable to initialize ShopSmart AI. "
        "Please check database connection and application settings."
    )
    st.stop()


# ---------------- CSS ----------------

st.markdown("""
<style>

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #f5eaff, #e8f0ff, #fff0f6);
}

.block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #5427a8, #30206f);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.3);
}

h1, h2, h3 {
    color: #452080;
}

.hero {
    background: linear-gradient(110deg, #5427a8, #8b55d9, #d45caa);
    padding: 35px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: white;
    font-size: 17px;
}

.feature-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(70,30,120,0.10);
    margin-bottom: 12px;
}

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.8);
    border-radius: 15px;
    padding: 12px;
}

.stButton button {
    background: linear-gradient(90deg, #6335b5, #a14bd0);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 8px 15px;
}

.stButton button:hover {
    border: 1px solid #6335b5;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_category" not in st.session_state:
    st.session_state.last_category = None


# ---------------- AI RESPONSE FUNCTION ----------------

def get_ai_response(question):

    try:
        answer = assistant.get_answer(question)
        return answer

    except Exception:
        return (
            "Sorry, something went wrong while generating "
            "your recommendation. Please try again."
        )


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 🛍️ ShopSmart AI")
    st.caption("Your Intelligent Shopping Assistant")

    st.divider()

    st.markdown("### 🛒 Explore Shopping")

    categories = {
        "💻 Laptops": "Suggest a laptop for programming",
        "📱 Smartphones": "Suggest a good smartphone",
        "👗 Women's Fashion": "Show me women's fashion products",
        "👔 Men's Fashion": "Show me men's fashion products",
        "💎 Jewellery": "Suggest jewellery products",
        "👜 Bags": "Suggest a handbag",
        "🎧 Electronics": "Suggest electronics products",
        "🏠 Home Appliances": "Suggest home appliances",
        "🍳 Kitchen Products": "Suggest useful kitchen products",
        "💰 Budget Recommendations": "Suggest products within a budget of 1000"
    }

    selected_category = st.radio(
        "Choose a category",
        list(categories.keys()),
        index=None,
        key="shopping_category"
    )

    st.divider()

    st.markdown("### 🤖 AI Features")

    st.markdown("""
    - 🔍 Smart Product Search
    - ✨ AI Recommendations
    - 💰 Budget-based Suggestions
    - ⚖️ Product Comparison
    """)

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.last_category = selected_category

        st.rerun()


# ---------------- MAIN PAGE ----------------

st.markdown("""
<div class="hero">
    <h1>🛍️ Welcome to ShopSmart AI</h1>
    <p>Your personal AI shopping assistant</p>
    <p>Discover products, compare prices and get smart recommendations!</p>
</div>
""", unsafe_allow_html=True)


# ---------------- FEATURE CARDS ----------------

st.markdown("## ✨ What can I help you find?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>🔍 Smart Search</h3>
        <p>Find products using natural language questions.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>🤖 AI Recommendations</h3>
        <p>Get suggestions based on your needs.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>⚖️ Product Comparison</h3>
        <p>Compare products and make better choices.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- CATEGORY SELECTION ----------------

if selected_category:

    if st.session_state.last_category != selected_category:

        question = categories[selected_category]

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.spinner("Finding products..."):
            answer = get_ai_response(question)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.session_state.last_category = selected_category

        st.rerun()


# ---------------- CHAT HISTORY ----------------

st.markdown("## 💬 Chat with ShopSmart AI")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# ---------------- USER INPUT ----------------

user_question = st.chat_input(
    "Ask me anything about products..."
)

if user_question:

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.write(user_question)

    with st.chat_message("assistant"):

        with st.spinner("ShopSmart AI is finding the best products..."):

            answer = get_ai_response(user_question)

            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
