import streamlit as st
from utils.session_state import init_session_state
from utils.ui_components import apply_custom_css, render_header
from utils.api_handler import validate_api_key

# Set page config
st.set_page_config(
    page_title="AI 학습 도우미 🎓",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
init_session_state()

# Apply custom CSS
apply_custom_css()

# Sidebar for API Key and Navigation
with st.sidebar:
    st.title("⚙️ 설정")
    
    if not st.session_state.api_connected:
        api_key = st.text_input(
            "Gemini API 키를 입력해주세요:",
            type="password",
            help="API 키는 교육 목적을 위해 안전하게 사용됩니다."
        )
        if st.button("연결하기 🚀"):
            if validate_api_key(api_key):
                st.session_state.api_key = api_key
                st.session_state.api_connected = True
                st.success("✅ 연결 성공! 이제 학습을 시작할 수 있어요.")
                st.rerun()
            else:
                st.error("❌ API 키를 다시 확인해주세요.")
    else:
        st.success("✅ AI 선생님과 연결되어 있어요!")
        if st.button("API 키 초기화 🔄"):
            st.session_state.api_key = None
            st.session_state.api_connected = False
            st.rerun()
    
    st.divider()
    st.markdown("### 📚 학습 고르기")
    if st.button("🏠 처음으로", use_container_width=True):
        st.session_state.current_page = "Home"
        st.rerun()
    
    if st.session_state.api_connected:
        if st.button("👋 대화하기", use_container_width=True):
            st.switch_page("pages/1_👋_대화하기.py")
        if st.button("📖 단어 배우기", use_container_width=True):
            st.switch_page("pages/2_📖_단어배우기.py")
    
    st.divider()
    st.markdown("### 🎨 화면 설정")
    font_slider = st.select_slider(
        "글자 크기",
        options=[18, 20, 24, 28, 32],
        value=st.session_state.font_size
    )
    if font_slider != st.session_state.font_size:
        st.session_state.font_size = font_slider
        st.rerun()

# Main Screen
render_header("AI 학습 도우미", "🎓")

if not st.session_state.api_connected:
    st.info("👈 먼저 왼쪽에서 'API 키'를 입력하고 연결 버튼을 눌러주세요!")
    
    st.markdown("""
    ## 🤗 안녕하세요!
    
    이곳은 여러분이 재미있게 공부할 수 있도록 도와주는 **AI 학습 도우미**예요.
    
    ### 🌈 무엇을 할 수 있나요?
    1. **👋 대화하기**: AI 선생님과 일상적인 대화를 나누며 친해져요.
    2. **📖 단어 배우기**: 알기 쉬운 설명과 그림으로 새로운 단어를 배워요.
    3. **🎨 내 마음대로 설정**: 글자 크기를 조절해서 보기 편하게 만들 수 있어요.
    
    **준비가 되면 왼쪽에서 시작해주세요!**
    """)
    
    # Visual cues for students
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 🔑\n1. 키 입력")
    with col2:
        st.markdown("### 🚀\n2. 연결")
    with col3:
        st.markdown("### 🎓\n3. 공부 시작")
else:
    st.markdown(f"## 😊 반갑습니다, 학습자님!")
    st.markdown("오늘도 선생님과 건강하고 즐겁게 공부해봐요. 무엇을 먼저 해볼까요?")
    
    col1, col2 = st.columns(2)
    with col1:
        st.container(border=True).markdown("### 👋 대화하기\n선생님과 이야기를 나눠요.")
        if st.button("대화 시작하기 💬", use_container_width=True, key="start_chat"):
            st.switch_page("pages/1_👋_대화하기.py")
            
    with col2:
        st.container(border=True).markdown("### 📖 단어 배우기\n재미있는 단어들을 공부해요.")
        if st.button("공부 시작하기 📚", use_container_width=True, key="start_vocab"):
            st.switch_page("pages/2_📖_단어배우기.py")

    st.divider()
    st.image("https://img.freepik.com/free-vector/hand-drawn-school-background_23-2149026402.jpg", use_container_width=True, caption="즐거운 학습 시간! 🎉")
