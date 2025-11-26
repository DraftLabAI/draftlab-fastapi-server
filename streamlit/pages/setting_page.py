import streamlit as st

st.set_page_config(page_title="설정", page_icon="⚙️", layout="centered")

st.title("사전 정보 입력")
st.markdown("---")

# 사전정보 입력 폼
with st.form("setting_form"):
    st.subheader("글쓰기에 필요한 정보를 입력해주세요")

    # 주제/카테고리
    topic = st.text_input(
        "주제 또는 카테고리", placeholder="예: 기술 블로그, 여행기, 리뷰 등"
    )

    # 타겟 독자
    target_audience = st.text_input(
        "타겟 독자", placeholder="예: 개발자, 일반인, 학생 등"
    )

    # 글의 톤앤매너
    tone = st.selectbox(
        "글의 톤앤매너", ["공식적", "친근함", "전문적", "캐주얼", "격식있음"]
    )

    # 추가 정보
    additional_info = st.text_area(
        "추가 정보 (선택사항)",
        placeholder="글쓰기에 도움이 될 추가 정보를 입력해주세요...",
        height=100,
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
    st.switch_page("pages/writing_page.py")
