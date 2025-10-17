import streamlit as st
import requests
import json

# Configuration
st.set_page_config(page_title="Personal Finance Chatbot", layout="centered", page_icon="💬")

# Title and Header
st.title("💬 Personal Finance Chatbot")
st.subheader("Powered by IBM Generative AI – Financial Assistant")

st.markdown("""
Welcome! I'm your AI-powered personal finance assistant. I can help you with:
- 💰 Savings, taxes, and investments
- 📊 Budget summaries
- 📉 Spending insights
- 🧑‍🎓 Tailored advice for students or professionals

Let's get started!
""")

# User Type
user_type = st.radio("Select your demographic:", ['Student', 'Professional'])

# Input area for financial query
user_query = st.text_area("Ask a financial question or request a budget summary:", placeholder="e.g., How can I save more as a student?")

# Sidebar for advanced options
with st.sidebar:
    st.header("Settings")
    temperature = st.slider("Response Creativity (Temperature)", 0.0, 1.0, 0.7)
    max_tokens = st.slider("Max Tokens", 50, 1024, 256)

# Hugging Face API configuration
API_URL = "https://api-inference.huggingface.co/models/ibm/ibm-3.2-2b-instruct"
API_TOKEN = "YOUR_HUGGINGFACE_API_TOKEN"  # Replace with your HF token

headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}

# Function to query the IBM model
def query_ibm_model(prompt):
    payload = {
        "inputs": prompt,
        "parameters": {
            "temperature": temperature,
            "max_new_tokens": max_tokens,
            "return_full_text": False
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code == 200:
        result = response.json()
        return result[0]['generated_text']
    else:
        return f"❌ Error {response.status_code}: Unable to fetch response from model."

# Tone and prompt customization
def generate_prompt(query, user_type):
    tone = "friendly and simple" if user_type == "Student" else "professional and detailed"
    return f"You are a {tone} financial advisor chatbot. The user is a {user_type.lower()}. Respond to the following query:\n\n{query}"

# Submit button
if st.button("💬 Get Advice"):
    if user_query.strip() == "":
        st.warning("Please enter a question to get started.")
    else:
        with st.spinner("Thinking... 💭"):
            prompt = generate_prompt(user_query, user_type)
            answer = query_ibm_model(prompt)
            st.success("Here’s what I found:")
            st.markdown(answer)

# Footer
st.markdown("---")
st.markdown("🤖 Built with IBM AI + Streamlit | [GitHub](https://github.com/your-repo)")

