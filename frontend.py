# app.py
import streamlit as st
import requests
import requests

# Streamlit UI
st.set_page_config(page_title="LangGraph AI Agent UI", layout="wide")
st.title("AI Chatbot Agents")
st.write("Create and Interact with AI Agents")

# Inputs
system_prompt = st.text_area("Define your AI Agent:", height=70, placeholder="Type your system prompt here...")

MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile", "mixtral-8x7b-32768"]
MODEL_NAMES_OPENAI = ["gpt_4o-mini"]

provider = st.radio("Select Model Provider:", ("Groq", "OpenAI"))

if provider == "Groq":
    selected_model = st.selectbox("Select Groq Model:", MODEL_NAMES_GROQ)
else:
    selected_model = st.selectbox("Select OpenAI Model:", MODEL_NAMES_OPENAI)

allow_web_search = st.checkbox("Allow Web Search")

user_query = st.text_area("Enter your query:", height=150, placeholder="Ask Anything!")

API_URL = "http://127.0.0.1:9999/chat"

# Handle Submit
if st.button("Ask Agent!"):
    if user_query.strip():
        # Structured message format
        payload = {
            "model_name": selected_model,
            "model_provider": provider,
            "system_prompt": system_prompt,
            "messages": [{"role": "user", "content": user_query}],
            "allow_search": allow_web_search
        }

        try:
            response = requests.post(API_URL, json=payload)
            response.raise_for_status()
            response_data = response.json()

            if "error" in response_data:
                st.error(response_data["error"])
            else:
                st.subheader("Agent Response")
                st.markdown(f"**Final Response:** {response_data['response']}")
        except Exception as e:
            st.error(f"Error: {e}")
