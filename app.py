import streamlit as st
import requests

# 🔑 Your NVIDIA API key
API_KEY = st.secrets["API_KEY"]

# API endpoint
URL ="https://integrate.api.nvidia.com/v1/chat/completions"

st.set_page_config(page_title="AI Chat App", layout="wide")

st.title("🤖 My AI Assistant")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call API
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "mistralai/mistral-small-4-119b-2603",
        "messages": st.session_state.messages
    }

    response = requests.post(URL, headers=headers, json=data)
    result = response.json()

    # Extract reply
    reply = result["choices"][0]["message"]["content"]

    # Show assistant response
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)