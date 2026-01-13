import streamlit as st

def init_session_state():
    """Initialize session state variables for the application."""
    if 'api_key' not in st.session_state:
        st.session_state.api_key = None
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'font_size' not in st.session_state:
        st.session_state.font_size = 20  # Default large font for accessibility
    
    if 'theme_mode' not in st.session_state:
        st.session_state.theme_mode = "Light"

    if 'api_connected' not in st.session_state:
        st.session_state.api_connected = False

def clear_chat_history():
    """Clear the chat history from the session state."""
    st.session_state.messages = []
