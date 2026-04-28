import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="Gemma Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Sidebar
with st.sidebar:
    st.header("Project Overview")
    st.write("**Model:** Gemma 2B")
    st.write("**Hosting:** Ollama (Local)")
    st.write("**Frontend:** Streamlit")

    st.divider()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Main Page
st.title("🤖 Gemma Chatbot")
st.write("Simple chatbot using Ollama + Gemma")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Function to call Ollama
def get_gemma_response(prompt):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "gemma:2b",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(url, json=payload)

        if response.status_code == 200:
            return response.json()["response"]
        else:
            return f"Error: {response.text}"

    except requests.exceptions.ConnectionError:
        return "Connection Error: Ollama server is not running. Please start Ollama and try again."

    except Exception as e:
        return f"Unexpected Error: {str(e)}"

# User input
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Get bot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = get_gemma_response(user_input)
            st.markdown(response)

    # Save bot response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )