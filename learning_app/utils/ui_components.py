import streamlit as st

def apply_custom_css():
    """Apply accessibility-focused CSS to the Streamlit app."""
    font_size = st.session_state.get('font_size', 20)
    
    css = f"""
    <style>
        /* Base text size */
        html, body, [class*="st-"] {{
            font-size: {font_size}px !important;
        }}
        
        /* Large headers */
        h1 {{
            font-size: {font_size + 12}px !important;
            color: #1E3A8A;
        }}
        h2 {{
            font-size: {font_size + 8}px !important;
            color: #1E40AF;
        }}
        
        /* Button styling for accessibility */
        .stButton>button {{
            min-height: 50px;
            padding: 10px 20px;
            border-radius: 12px;
            font-weight: bold;
            font-size: {font_size}px !important;
            transition: transform 0.2s;
        }}
        .stButton>button:hover {{
            transform: scale(1.02);
            border-color: #3B82F6;
        }}
        
        /* Friendly chat bubbles styling */
        .chat-message {{
            padding: 1.5rem;
            border-radius: 20px;
            margin-bottom: 1rem;
            display: flex;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }}
        .chat-message.user {{
            background-color: #E0F2FE;
        }}
        .chat-message.bot {{
            background-color: #F0FDF4;
        }}
        
        /* Hide sidebar navigation for simplicity */
        [data-testid="stSidebarNav"] {{
            display: none;
        }}

        /* Progress bar color */
        .stProgress > div > div > div > div {{
            background-color: #4ADE80;
        }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def render_header(title, emoji):
    """Render a consistent header for all pages."""
    col1, col2 = st.columns([1, 10])
    with col1:
        st.markdown(f"# {emoji}")
    with col2:
        st.title(title)

def show_success_feedback(message):
    """Show a friendly success message with an animation-like feel."""
    st.balloons()
    st.success(f"🌟 {message} 🌟")

def show_loading_spinner(text="AI 선생님이 생각하고 있어요... 🤔"):
    """Show a friendly loading spinner."""
    return st.spinner(text)
