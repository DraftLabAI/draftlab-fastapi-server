"""
streamlit run streamlit/index.py
"""

import streamlit as st

st.set_page_config(page_title="Writer AI", page_icon="✍️", layout="centered")

st.title("Writer AI")
st.markdown("---")
st.markdown("### AI 기반 글쓰기 도우미에 오신 것을 환영합니다!")

st.markdown(
    """
이 도구를 사용하면 AI의 도움을 받아 더 나은 글을 작성할 수 있습니다.
"""
)

# 시작하기 버튼
if st.button("🚀 시작하기", type="primary", use_container_width=True):
    st.switch_page("pages/setting_page.py")
