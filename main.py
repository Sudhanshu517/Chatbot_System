"""
main.py

Streamlit Application for the Smart Chatbot System.
Run using: streamlit run main.py
"""
import streamlit as st
import time
from chatbot import SmartChatbot
from utils import get_time_hhmm

# 1. Page Configuration
st.set_page_config(page_title="Smart AI Chatbot", page_icon="🤖", layout="centered")

# Custom CSS to inject to provide custom chat styling (makes User text align right)
# Streamlit inherently defaults left alignment, this CSS forces the standard chat aesthetic
st.markdown("""
<style>
    .stChatMessage[data-testid="stChatMessage"] {
        background-color: transparent;
    }
    div[data-testid="stChatMessageContent"] {
        border-radius: 10px;
        padding: 10px;
    }
</style>
""", unsafe_allow_html=True)

# 2. Initialize Session State & Chatbot Instance
# Persistent across component reruns
if "bot" not in st.session_state:
    st.session_state.bot = SmartChatbot("AI-Bot")

if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. Main UI Headers
st.title("🤖 Smart AI Chatbot System")
st.markdown("Welcome! I am an intelligent chatbot using scored NLP logic. Send a message to begin.")

# Top Action Bar
col1, col2 = st.columns([4, 1])
with col2:
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.bot.context = {"user_name": None, "last_intent": None}
        st.rerun()

st.divider()

# 4. Display Chat History
# Loop over past history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🤖" if msg["role"] == "assistant" else "👤"):
        st.markdown(f"**[{msg['timestamp']}]** {msg['content']}")

# 5. User Input Action Trigger
if prompt := st.chat_input("Type your message here..."):
    # Output User Message immediately
    user_time = get_time_hhmm()
    st.session_state.messages.append({"role": "user", "content": prompt, "timestamp": user_time})
    
    with st.chat_message("user", avatar="👤"):
        st.markdown(f"**[{user_time}]** {prompt}")

    # Process and Output Bot Response
    with st.chat_message("assistant", avatar="🤖"):
        # Simulated 'typing...' state for UX
        with st.spinner("Bot is typing... ⏳"):
            time.sleep(1.0) 
            response = st.session_state.bot.get_response(prompt)
            bot_time = get_time_hhmm()
            st.markdown(f"**[{bot_time}]** {response}")
            
    # Save bot message to State
    st.session_state.messages.append({"role": "assistant", "content": response, "timestamp": bot_time})
