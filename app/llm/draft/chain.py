from langchain_core.prompts import ChatPromptTemplate

from app.llm.register import model_register
from app.llm.draft.prompt import SYSTEM_PROMPT, USER_PROMPT
from app.llm.draft.format import DraftFormat


def draft_chain():
    """
    프롬프트에 전달할 정보들

    1. 주제 또는 카테고리
    2. 타겟 독자
    3. 글의 톤앤 매너
    4. 추가 요청사항

    아웃풋 형태
    - 응답 메세지
    - 제목
    - 본문
    """
    model = model_register.draft_model
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT.strip()),
            ("user", USER_PROMPT.strip()),
        ]
    )
    chain = prompt | model.with_structured_output(DraftFormat)
    return chain


if __name__ == "__main__":
    import time

    chain = draft_chain()
    start_time = time.time()
    result = chain.invoke(
        {
            "topic": "영화 트라이앵글",
            "target_audience": "영화 팬",
            "tone": "공식적",
            "additional_info": "리뷰를 작성하고 싶어",
        }
    )
    end_time = time.time()
    print(f"time: {end_time - start_time} seconds")
    print(f"response: \n\n{result.response}\n\n")
    print(f"title: \n\n{result.title}\n\n")
    print(f"draft: \n\n{result.draft}")
