import streamlit as st
from utils.session_state import init_session_state
from utils.ui_components import apply_custom_css, render_header, show_loading_spinner
from utils.api_handler import get_gemini_model, handle_api_error

# Set page config
st.set_page_config(page_title="대화하기 👋", page_icon="👋", layout="wide")

# Initialize session state
init_session_state()

# Apply custom CSS
apply_custom_css()

# Sidebar navigation
with st.sidebar:
    st.title("🏡 메뉴")
    if st.button("🏠 메인 화면으로", use_container_width=True):
        st.switch_page("app.py")
    st.divider()
    if st.button("🧹 대화 지우기", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Header
render_header("AI 선생님과 대화하기", "👋")

if not st.session_state.api_connected:
    st.warning("⚠️ 먼저 메인 화면에서 API 키를 설정해주세요.")
    if st.button("메인 화면으로 가기"):
        st.switch_page("app.py")
    st.stop()

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").markdown(message["content"])
    else:
        st.chat_message("assistant").markdown(message["content"])

# React to user input
if prompt := st.chat_input("선생님께 하고 싶은 말을 적어보세요!"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    try:
        model = get_gemini_model(st.session_state.api_key)
        
        # Format history for Gemini (simple list of dicts with 'role' and 'parts')
        history = []
        for msg in st.session_state.messages[:-1]: # Don't include the latest prompt yet
            role = "user" if msg["role"] == "user" else "model"
            history.append({"role": role, "parts": [msg["content"]]})
        
        chat = model.start_chat(history=history)
        
        with show_loading_spinner():
            response = chat.send_message(prompt)
            full_response = response.text
            
        # Display assistant response in chat message container
        st.chat_message("assistant").markdown(full_response)
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": full_response})
        
    except Exception as e:
        error_msg = handle_api_error(e)
        st.error(error_msg)
