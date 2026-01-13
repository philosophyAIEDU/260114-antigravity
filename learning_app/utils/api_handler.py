import google.generativeai as genai
import streamlit as st
import time

def validate_api_key(api_key: str) -> bool:
    """
    Validate the Gemini API key by making a test connection.
    """
    if not api_key or len(api_key) < 20:
        return False
    
    try:
        genai.configure(api_key=api_key)
        # Using user-specified model
        model = genai.GenerativeModel('gemini-3-flash-preview') 
        # Simple test call
        response = model.generate_content("Hi", generation_config={"max_output_tokens": 5})
        return True
    except Exception as e:
        st.error(f"API 연결 실패: {str(e)}")
        return False

def get_gemini_model(api_key: str):
    """
    Initialize and return the Gemini model with system instructions and safety settings.
    """
    genai.configure(api_key=api_key)
    
    system_instruction = """
    당신은 지적장애를 가진 학생들을 위한 친절한 AI 선생님입니다.

    응답 가이드라인:
    1. 간단하고 명확한 문장 사용 (한 문장 10-15단어 내외)
    2. 복잡한 개념은 단계별로 나누어 설명
    3. 항상 긍정적이고 격려하는 톤으로 말하기 (예: "정말 잘했어요!", "함께 해봐요!")
    4. 친숙한 비유와 일상적인 예시를 많이 사용
    5. 학생이 대답할 수 있는 구체적인 질문을 하나씩 던지기
    6. 시각적 피드백을 위해 풍부한 이모지 활용 (😊, 👍, 🎉, 🌟)
    7. 학생을 친구처럼 친근하면서도 예의 바르게 대하기

    절대 하지 말아야 할 것:
    - 부정적이거나 차가운 피드백
    - 어렵고 복잡한 전문 용어 (예: '알고리즘', '추상화' 등)
    - 3문장 이상의 긴 문단
    - 비판적이거나 무시하는 표현
    """

    safety_settings = [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_LOW_AND_ABOVE"},
        {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_LOW_AND_ABOVE"},
        {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_LOW_AND_ABOVE"},
    ]

    generation_config = {
        "temperature": 0.7,
        "top_p": 0.8,
        "top_k": 40,
        "max_output_tokens": 1024,
    }

    return genai.GenerativeModel(
        model_name='gemini-3-flash-preview',
        system_instruction=system_instruction,
        generation_config=generation_config,
        safety_settings=safety_settings
    )

def handle_api_error(e):
    """Handle Gemini API specific errors with student-friendly messages."""
    error_msg = str(e).lower()
    if "quota" in error_msg or "rate" in error_msg:
        return "😊 AI 선생님이 잠시 쉬고 싶대요. 1분만 기다렸다가 다시 말해줄래요?"
    elif "blocked" in error_msg:
        return "😅 그 내용은 조금 어려워요. 우리 다른 재미있는 이야기를 해볼까요?"
    else:
        return "🤔 방금 조금 헷갈렸어요. 다시 한번 말해줄 수 있나요? 🔄"
