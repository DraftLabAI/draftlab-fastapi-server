import requests
import streamlit as st

from app.core.config import config

FASTAPI_SERVER_URL = config.FASTAPI_SERVER_URL.rstrip("/")


def build_payload(topic_value, audience_value, tone_value, info_value):
    """Form 데이터를 FastAPI 초안 API에 맞는 payload로 변환."""
    return {
        "topic": topic_value.strip(),
        "target_audience": audience_value.strip(),
        "tone": tone_value.strip(),
        "additional_info": info_value.strip(),
    }


def request_draft(payload: dict):
    """초안 API를 호출하고 응답을 반환."""
    response = requests.post(
        f"{FASTAPI_SERVER_URL}/api/draft",
        json=payload,
        timeout=60,
    )
    response.raise_for_status()
    return response.json()


st.set_page_config(page_title="설정", page_icon="⚙️", layout="centered")

st.title("사전 정보 입력")
st.markdown("---")

# 사전정보 입력 폼
with st.form("setting_form"):
    st.subheader("글쓰기에 필요한 정보를 입력해주세요")

    # 주제/카테고리
    topic = st.text_input(
        "주제 또는 카테고리",
        placeholder="예: 기술 블로그, 여행기, 리뷰 등",
        value="AI가 바꿀 미래 업무 방식",
    )

    # 타겟 독자
    target_audience = st.text_input(
        "타겟 독자",
        placeholder="예: 개발자, 일반인, 학생 등",
        value="IT 업계 현업 개발자",
    )

    # 글의 톤앤매너
    tone_options = ["공식적", "친근함", "전문적", "캐주얼", "격식있음"]
    tone = st.selectbox(
        "글의 톤앤매너",
        tone_options,
        index=tone_options.index("전문적"),
    )

    # 추가 정보
    additional_info = st.text_area(
        "추가 정보 (선택사항)",
        placeholder="글쓰기에 도움이 될 추가 정보를 입력해주세요...",
        height=100,
        value="최신 사례와 생산성 향상 지표를 포함해 주세요",
    )

    submitted = st.form_submit_button("저장", type="primary", use_container_width=True)

    if submitted:
        # 세션 상태에 저장
        st.session_state.topic = topic
        st.session_state.target_audience = target_audience
        st.session_state.tone = tone
        st.session_state.additional_info = additional_info
        st.success("정보가 저장되었습니다!")

st.markdown("---")

# 글쓰기 시작하기 버튼
if st.button("✍️ 글쓰기 시작하기", type="primary", use_container_width=True):
    current_topic = st.session_state.get("topic") or topic
    current_audience = st.session_state.get("target_audience") or target_audience
    current_tone = st.session_state.get("tone") or tone
    current_additional = st.session_state.get("additional_info") or additional_info

    payload = build_payload(
        current_topic, current_audience, current_tone, current_additional
    )

    missing_fields = [
        label
        for label, value in [
            ("주제", payload["topic"]),
            ("타겟 독자", payload["target_audience"]),
            ("톤앤매너", payload["tone"]),
        ]
        if not value
    ]

    if missing_fields:
        st.warning(f"{', '.join(missing_fields)} 정보를 모두 입력해주세요.")
        st.stop()

    with st.spinner("초안 생성중입니다..."):
        try:
            draft_data = request_draft(payload)
        except requests.RequestException as exc:
            st.error(f"초안 생성에 실패했습니다: {exc}")
            st.stop()

    st.session_state.article_title = draft_data.get("title", "")
    st.session_state.article_content = draft_data.get("draft", "")
    st.session_state.messages = [
        {"role": "assistant", "content": draft_data.get("response", "")}
    ]

    st.success("초안 생성이 완료되었습니다. 글쓰기 페이지로 이동합니다.")
    st.switch_page("pages/writing_page.py")
