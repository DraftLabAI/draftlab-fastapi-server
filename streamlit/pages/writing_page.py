import streamlit as st

st.set_page_config(page_title="글쓰기", page_icon="✍️", layout="wide")

# 채팅 히스토리 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []

# 제목 입력
title = st.text_input(
    "제목", placeholder="글의 제목을 입력하세요...", key="article_title"
)

st.markdown("---")

# 2개 컬럼으로 분할: 왼쪽 글쓰기, 오른쪽 챗봇
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📝 글 작성")
    content = st.text_area(
        "내용",
        placeholder="여기에 글을 작성하세요...",
        height=1500,
        key="article_content",
    )

with col2:
    st.subheader("💬 AI 어시스턴트")

    # 채팅 메시지 표시
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    # 채팅 입력
    if prompt := st.chat_input("AI에게 질문하거나 도움을 요청하세요..."):
        # 사용자 메시지 추가
        st.session_state.messages.append({"role": "user", "content": prompt})

        # 사용자 메시지 표시
        with st.chat_message("user"):
            st.markdown(prompt)

        # AI 응답 (현재는 API가 없으므로 더미 응답)
        with st.chat_message("assistant"):
            response = (
                f"'{prompt}'에 대한 응답입니다. (API 연동 후 실제 응답이 표시됩니다.)"
            )
            st.markdown(response)

        # AI 메시지 추가
        st.session_state.messages.append({"role": "assistant", "content": response})

        # 페이지 새로고침하여 메시지 표시
        st.rerun()
