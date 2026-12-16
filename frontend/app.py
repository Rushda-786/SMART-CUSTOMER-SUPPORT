import streamlit as st

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Smart Customer Support Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "customer_id" not in st.session_state:
    st.session_state.customer_id = "customer_001"

# ==================================================
# 3. PROFESSIONAL CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Main website background */
.stApp {
    background-color: #F3F6FC;
    color: #1E293B;
}

/* Main content */
.block-container {
    max-width: 1250px;
    padding: 2rem 2rem 2rem 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #172554;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Sidebar input */
[data-testid="stSidebar"] input {
    background-color: #FFFFFF !important;
    color: #172554 !important;
    border-radius: 8px;
}

/* Main title */
.main-title {
    color: #1E3A8A !important;
    font-size: 34px;
    font-weight: 800;
    margin-bottom: 5px;
}

/* Subtitle */
.subtitle {
    color: #64748B !important;
    font-size: 16px;
}

/* Headings */
.main h2, .main h3 {
    color: #1E3A8A !important;
}

/* Normal text */
.main p {
    color: #334155;
}

/* Information cards */
.info-card {
    background-color: #FFFFFF;
    border: 1px solid #DCE5F2;
    border-radius: 14px;
    padding: 22px;
    min-height: 135px;
    box-shadow: 0 4px 12px rgba(30, 58, 138, 0.07);
}

.info-card:hover {
    border-color: #60A5FA;
    box-shadow: 0 5px 16px rgba(30, 58, 138, 0.12);
}

.info-card h4 {
    color: #1E40AF !important;
    font-size: 18px;
}

.info-card p {
    color: #475569 !important;
    font-size: 14px;
    line-height: 1.6;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE5F2;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Chat message text */
[data-testid="stChatMessage"] p {
    color: #1E293B !important;
    font-size: 15px;
}

/* Chat input */
[data-testid="stBottom"] {
    background-color: #F3F6FC !important;
}

[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 1px solid #94A3B8 !important;
    border-radius: 12px !important;
}

[data-testid="stChatInput"] textarea {
    color: #1E293B !important;
    background-color: #FFFFFF !important;
    -webkit-text-fill-color: #1E293B !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748B !important;
    opacity: 1 !important;
}

/* Buttons */
.stButton button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px 15px;
}

.stButton button:hover {
    background-color: #1D4ED8 !important;
}

/* Divider */
hr {
    border-color: #CBD5E1 !important;
}

/* Footer */
.footer {
    background-color: #E8EEF9;
    border: 1px solid #DCE5F2;
    border-radius: 14px;
    padding: 22px;
    margin-top: 25px;
    margin-bottom: 20px;
    text-align: center;
    color: #475569;
    font-size: 13px;
    line-height: 1.9;
}

.footer-title {
    color: #1E3A8A !important;
    font-size: 19px;
    font-weight: bold;
}

.footer-text {
    color: #64748B !important;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 4. SIDEBAR - CUSTOMER PROFILE
# ==================================================

with st.sidebar:

    st.markdown("## 👤 Customer Profile")

    st.write("Manage your customer information.")

    st.text_input(
        "Customer ID",
        key="customer_id"
    )

    st.divider()

    st.markdown("## 🧠 Memory Status")

    st.success("Ready for memory system integration")

    st.info(
        "Your previous conversations will be "
        "remembered after the memory system "
        "is connected."
    )

    st.divider()

    st.markdown("### 📊 Chat Information")

    st.write(
        f"Total Messages: {len(st.session_state.messages)}"
    )

    st.write(
        f"Customer: {st.session_state.customer_id}"
    )

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.caption("Smart Customer Support Agent")
    st.caption("Frontend Version 1.0")


# ==================================================
# 5. MAIN WEBSITE HEADER
# ==================================================

st.markdown(
    """
    <div class="main-title">
        🤖 Smart Customer Support Agent
    </div>
    <div class="subtitle">
        Your intelligent assistant for personalized customer support.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# ==================================================
# 6. WELCOME SECTION
# ==================================================

st.markdown("### 👋 Welcome to Smart Support!")

st.write(
    "Hello! I am your virtual customer support assistant. "
    "Ask me anything and I will be happy to help you."
)


# ==================================================
# 7. INFORMATION CARDS
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
        <div class="info-card">
            <h4>🤖 AI Assistant</h4>
            <p>
                Intelligent customer support interface
                designed to assist customers.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:

    st.markdown(
        """
        <div class="info-card">
            <h4>🧠 Smart Memory</h4>
            <p>
                Ready for integration with the
                Hindsight memory system.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:

    st.markdown(
        """
        <div class="info-card">
            <h4>💬 Chat Support</h4>
            <p>
                Interactive chat interface for
                customer conversations.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


st.divider()


# ==================================================
# 8. CHAT SECTION
# ==================================================

st.markdown("### 💬 Chat with AI Assistant")

st.write(
    "Start a conversation by typing your question below."
)


# Display previous messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])


# ==================================================
# 9. CHAT INPUT AND DEMO RESPONSE
# ==================================================

user_input = st.chat_input(
    "Type your question here..."
)

if user_input:

    # Save customer message

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Temporary demo response

    response = (
        "Thank you for contacting Smart Customer Support! 😊\n\n"
        "I have received your question. Our AI assistant "
        "is currently being integrated with the backend "
        "and memory system.\n\n"
        "Soon, I will provide personalized answers "
        "based on your previous conversations."
    )

    # Save assistant response

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()


# ==================================================
# 10. PROFESSIONAL WEBSITE FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div class="footer">

        <div class="footer-title">
            🤖 Smart Customer Support Agent
        </div>

        <div class="footer-text">
            AI Powered Customer Experience
        </div>

        <br>

        <div class="footer-text">
            © 2026 Smart Customer Support Agent.
            All Rights Reserved.
        </div>

        <div class="footer-text">
            Frontend Version 1.0
        </div>

    </div>
    """,
    unsafe_allow_html=True
)