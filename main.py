import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Configure page
st.set_page_config(
    page_title="Gemini Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Initialize chat history
if "flowmessage" not in st.session_state:
    st.session_state.flowmessage = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ]

st.title("🤖 Gemini Chatbot")


def get_gemini_response(user_query):
    # Store user message
    st.session_state.flowmessage.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    # Build conversation context
    conversation = []

    for msg in st.session_state.flowmessage:
        if msg["role"] != "system":
            conversation.append(
                f"{msg['role']}: {msg['content']}"
            )

    prompt = "\n".join(conversation)

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        answer = response.text

    except Exception as e:
        answer = f"❌ Error: {str(e)}"

    # Store assistant response
    st.session_state.flowmessage.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    return answer


# Display chat history
for msg in st.session_state.flowmessage[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# Chat input at bottom
if prompt := st.chat_input("Type your message..."):

    # Show user message immediately
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = get_gemini_response(prompt)
            st.markdown(response)

    st.rerun()