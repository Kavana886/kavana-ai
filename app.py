import streamlit as st
import time

st.set_page_config(
    page_title="Kavana AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #050816, #0b1026, #111827);
    color: white;
}

/* Main container */
.block-container {
    max-width: 950px;
    padding-top: 2rem;
}

/* Title */
.main-title {
    text-align: center;
    font-size: 70px;
    font-weight: 800;
    color: white;
    margin-bottom: 5px;
}

/* Subtitle */
.sub-title {
    text-align: center;
    color: #9ca3af;
    font-size: 22px;
    margin-bottom: 40px;
}

/* User message */
.user-msg {
    background: #1e293b;
    padding: 18px;
    border-radius: 18px;
    margin-bottom: 15px;
    font-size: 18px;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.3);
}

/* AI message */
.ai-msg {
    background: #111827;
    padding: 18px;
    border-radius: 18px;
    margin-bottom: 20px;
    border-left: 5px solid #ff4b4b;
    font-size: 18px;
    box-shadow: 0px 0px 12px rgba(255,75,75,0.2);
}

/* Input box */
.stChatInput textarea {
    font-size: 18px;
}

/* Hide footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🤖 Kavana AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Next Generation AI Assistant</div>',
    unsafe_allow_html=True
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.markdown(
            f'<div class="user-msg">👤 {msg["content"]}</div>',
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f'<div class="ai-msg">🤖 {msg["content"]}</div>',
            unsafe_allow_html=True
        )

user_input = st.chat_input("Ask Kavana AI anything...")

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.spinner("Kavana AI is typing..."):
        time.sleep(1)

    ai_reply = "Sorry"

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

    st.rerun()