
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="ShopSmart AI",
    page_icon="🛍️",
    layout="wide"
)

# ---------------- CSS ----------------

st.markdown("""
<style>

/* Remove Streamlit top white header */
[data-testid="stHeader"] {
    background: transparent;
}

/* Main background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #f5eaff, #e8f0ff, #fff0f6);
}

/* Main content */
.block-container {
    padding-top: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #5427a8, #30206f);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.3);
}

/* Main headings */
h1, h2, h3 {
    color: #452080;
}

/* Hero section */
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

/* Feature cards */
.feature-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(70,30,120,0.10);
    margin-bottom: 12px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.8);
    border-radius: 15px;
    padding: 12px;
}

/* Buttons */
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
        index=None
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


# ---------------- CHAT HISTORY ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# When a sidebar category is selected
if selected_category:
    if st.session_state.get("last_category") != selected_category:
        st.session_state.messages.append({
            "role": "user",
            "content": categories[selected_category]
        })

        try:
            response = requests.post(
                API_URL,
                json={"question": categories[selected_category]},
                timeout=90
            )

            if response.status_code == 200:
                answer = response.json()["answer"]
            else:
                answer = "Sorry, something went wrong with the AI service."

        except requests.exceptions.RequestException:
            answer = "Cannot connect to the backend. Please start FastAPI."

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.session_state.last_category = selected_category
        st.rerun()


# Display chat history
st.markdown("## 💬 Chat with ShopSmart AI")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# User input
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

            try:
                response = requests.post(
                    API_URL,
                    json={"question": user_question},
                    timeout=90
                )

                if response.status_code == 200:
                    answer = response.json()["answer"]
                else:
                    answer = "Sorry, something went wrong."

            except requests.exceptions.RequestException:
                answer = "Cannot connect to backend. Please start FastAPI."

            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
