"""
Mistral AI Bot - Streamlit Web Interface
"""
import streamlit as st
import os
from mistralai import Mistral

# Page configuration
st.set_page_config(
    page_title="Mistral AI Bot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChatMessage {
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 0.5rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Mistral client
@st.cache_resource
def get_mistral_client():
    api_key = os.getenv("MISTRAL_API_KEY", "2Vz3xykiKlknqt3M6A0Ar8VLsS0eJrne")
    return Mistral(api_key=api_key)

client = get_mistral_client()

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    
    model_name = st.selectbox(
        "Select Model",
        ["mistral-large-latest", "mistral-medium-latest", "mistral-small-latest"]
    )
    
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Lower = more deterministic, Higher = more creative"
    )
    
    max_tokens = st.slider(
        "Max Tokens",
        min_value=100,
        max_value=4096,
        value=1000,
        step=100
    )
    
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    st.markdown("### About")
    st.markdown(
        "This is a Mistral AI chatbot powered by the Mistral API. "
        "Start typing to chat!"
    )

# Main chat interface
st.title("🤖 Mistral AI Bot")
st.markdown("*A conversational AI powered by Mistral*")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get bot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Prepare messages for API
                messages_for_api = [
                    {"role": msg["role"], "content": msg["content"]}
                    for msg in st.session_state.messages
                ]
                
                # Call Mistral API
                response = client.chat.complete(
                    model=model_name,
                    messages=messages_for_api,
                    temperature=temperature,
                    max_tokens=max_tokens
                )
                
                # Extract response
                bot_response = response.choices[0].message.content
                
                # Display response
                st.markdown(bot_response)
                
                # Add to history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": bot_response
                })
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Please check your API key and try again.")

# Footer
st.divider()
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 12px; margin-top: 2rem;'>
    Made with ❤️ using Streamlit & Mistral AI
    </div>
    """,
    unsafe_allow_html=True
)
