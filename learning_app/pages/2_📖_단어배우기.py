import streamlit as st
from utils.session_state import init_session_state
from utils.ui_components import apply_custom_css, render_header, show_loading_spinner, show_success_feedback
from utils.api_handler import get_gemini_model, handle_api_error

# Set page config
st.set_page_config(page_title="단어 배우기 📖", page_icon="📖", layout="wide")

# Initialize session state
init_session_state()

# Apply custom CSS
apply_custom_css()

# Sidebar navigation
with st.sidebar:
    st.title("🏡 메뉴")
    if st.button("🏠 메인 화면으로", use_container_width=True):
        st.switch_page("app.py")

# Header
render_header("재미있는 단어 배우기", "📖")

if not st.session_state.api_connected:
    st.warning("⚠️ 먼저 메인 화면에서 API 키를 설정해주세요.")
    st.stop()

# Topic selection
st.markdown("### 🤔 어떤 단어를 배워볼까요?")
topic = st.selectbox(
    "주제를 골라주세요:",
    ["🍎 음식", "🐘 동물", "🎈 감정", "⛅ 날씨", "🏠 우리 집"],
    help="배우고 싶은 주제를 골라보세요!"
)

if st.button("새로운 단어 알려주세요! ✨", use_container_width=True):
    try:
        model = get_gemini_model(st.session_state.api_key)
        prompt = f"'{topic}' 주제와 관련된 쉽고 재미있는 단어 하나를 골라서 지적장애 학생에게 설명해주세요. 단어 이름, 뜻(아주 쉽게), 그리고 그 단어가 들어간 짧고 친절한 예문을 하나 만들어주세요. 풍부한 이모지를 섞어서 대답해주세요."
        
        with show_loading_spinner("선생님이 책을 찾는 중이에요... 📚"):
            response = model.generate_content(prompt)
            st.markdown("---")
            st.markdown(response.text)
            show_success_feedback("우와! 새로운 단어를 배웠어요!")
            
    except Exception as e:
        st.error(handle_api_error(e))

st.divider()
st.info("💡 팁: 선생님에게 직접 단어를 물어보고 싶다면 '대화하기' 메뉴를 이용해보세요!")
