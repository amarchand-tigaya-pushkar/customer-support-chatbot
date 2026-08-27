import streamlit as st
import requests

# ---------------------------------------------------------
# Streamlit UI for Rasa Customer Support Chatbot
# ---------------------------------------------------------

RASA_URL = "http://localhost:5005/webhooks/rest/webhook"

st.set_page_config(
    page_title="Customer Support Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #666;
        margin-bottom: 25px;
    }

    .user-msg {
        background: #e8f0fe;
        padding: 12px 16px;
        border-radius: 12px;
        margin: 8px 0;
    }

    .bot-msg {
        background: #f1f3f4;
        padding: 12px 16px;
        border-radius: 12px;
        margin: 8px 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🤖 Customer Support Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Customer Support using Rasa & NLP</div>',
    unsafe_allow_html=True
)

# Store conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(
            f'<div class="user-msg"><b>👤 You:</b> {message["text"]}</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="bot-msg"><b>🤖 Bot:</b> {message["text"]}</div>',
            unsafe_allow_html=True
        )

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "text": user_input
    })

    try:
        # Send message to Rasa REST API
        response = requests.post(
            RASA_URL,
            json={
                "sender": "streamlit_user",
                "message": user_input
            },
            timeout=30
        )

        if response.status_code == 200:
            bot_messages = response.json()

            if bot_messages:
                for bot_message in bot_messages:
                    text = bot_message.get("text")

                    if text:
                        st.session_state.messages.append({
                            "role": "bot",
                            "text": text
                        })

                    # Display image if Rasa sends one
                    image = bot_message.get("image")
                    if image:
                        st.session_state.messages.append({
                            "role": "bot",
                            "text": f"![Bot Image]({image})"
                        })
            else:
                st.session_state.messages.append({
                    "role": "bot",
                    "text": "Sorry, I couldn't understand that."
                })

        else:
            st.session_state.messages.append({
                "role": "bot",
                "text": f"Rasa server returned an error: {response.status_code}"
            })

    except requests.exceptions.ConnectionError:
        st.session_state.messages.append({
            "role": "bot",
            "text": (
                "❌ Rasa server is not running. "
                "Please start Rasa first with: `rasa run --enable-api`"
            )
        })

    except requests.exceptions.Timeout:
        st.session_state.messages.append({
            "role": "bot",
            "text": "⏳ Rasa server took too long to respond."
        })

    except Exception as e:
        st.session_state.messages.append({
            "role": "bot",
            "text": f"❌ Error: {e}"
        })

    st.rerun()
